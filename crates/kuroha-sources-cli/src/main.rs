use clap::{Parser, Subcommand};
use futures::stream::{self, StreamExt};
use kuroha_sources::crypto::{generate_keypair, sign_index, verify_and_decode_index};
use kuroha_sources::error::FailureCategory;
use kuroha_sources::http::HttpClient;
use kuroha_sources::model::{IndexPayload, ParserTier, SignedIndex, SourceConfig};
use kuroha_sources::{ConfiguredSource, MangaSource, SourceRegistry};
use serde::{Deserialize, Serialize};
use std::collections::HashMap;
use std::path::PathBuf;
use std::sync::Arc;
use std::time::Instant;

#[derive(Parser)]
#[command(name = "kuroha-sources-cli", about = "Kuroha pure-Rust parser verification & repo harness")]
struct Cli {
    #[command(subcommand)]
    command: Commands,
}

#[derive(Subcommand)]
enum Commands {
    /// Generate an Ed25519 keypair for signing source indexes
    Keygen {
        #[arg(long, default_value = "catalog/repo.key.json")]
        out: PathBuf,
    },
    /// Sign a JSON array of SourceConfig into an Ed25519 SignedIndex
    Sign {
        #[arg(long)]
        catalog: PathBuf,
        #[arg(long)]
        secret_key: String,
        #[arg(long, default_value = "catalog/index.json")]
        out: PathBuf,
    },
    /// Verify an Ed25519 SignedIndex
    VerifyIndex {
        #[arg(long)]
        index: PathBuf,
        #[arg(long)]
        public_key: String,
    },
    /// Run concurrent end-to-end live verification against a catalog or signed index
    Verify {
        #[arg(long)]
        catalog: Option<PathBuf>,
        #[arg(long)]
        index: Option<PathBuf>,
        #[arg(long)]
        public_key: Option<String>,
        #[arg(long, default_value_t = 24)]
        concurrency: usize,
        #[arg(long, default_value_t = 20)]
        timeout_secs: u64,
        #[arg(long)]
        limit: Option<usize>,
        #[arg(long)]
        out: Option<PathBuf>,
        /// Optional path to pure-Rust cfsolve `challenge` binary for CF clearance
        #[arg(long)]
        cfsolve_bin: Option<PathBuf>,
        /// Optional path to cfsolve browser profile JSON
        #[arg(long)]
        cfsolve_profile: Option<PathBuf>,
    },
    /// Deterministic health-check: detect 301/302 domain migrations, CF blocks, and dead domains
    HealthCheck {
        #[arg(long)]
        catalog: PathBuf,
        #[arg(long, default_value_t = 32)]
        concurrency: usize,
        #[arg(long, default_value_t = 12)]
        timeout_secs: u64,
        #[arg(long)]
        out: Option<PathBuf>,
        #[arg(long)]
        apply_migrations_out: Option<PathBuf>,
    },
    /// Self-heal selector_mismatch sources by probing live HTML and patching engine/selectors
    SelfHeal {
        #[arg(long)]
        catalog: PathBuf,
        #[arg(long)]
        report: PathBuf,
        #[arg(long, default_value_t = 24)]
        concurrency: usize,
        #[arg(long, default_value_t = 15)]
        timeout_secs: u64,
        #[arg(long)]
        out_catalog: PathBuf,
        #[arg(long)]
        out_report: Option<PathBuf>,
    },
    /// Print catalog statistics by tier, engine, and language
    Stats {
        #[arg(long)]
        catalog: PathBuf,
    },
}

#[derive(Serialize, Deserialize)]
struct KeypairFile {
    secret_key_b64: String,
    public_key_b64: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
struct SourceVerifyResult {
    id: String,
    name: String,
    lang: String,
    base_url: String,
    tier: ParserTier,
    engine: Option<String>,
    ok: bool,
    step_reached: String,
    failure_category: Option<FailureCategory>,
    error: Option<String>,
    manga_count: usize,
    chapter_count: usize,
    page_count: usize,
    image_format: Option<String>,
    image_bytes: usize,
    elapsed_ms: u128,
}

#[derive(Debug, Serialize, Deserialize)]
struct VerifySummaryReport {
    total_tested: usize,
    passed: usize,
    failed: usize,
    pass_rate_pct: f64,
    elapsed_total_ms: u128,
    by_tier: HashMap<String, TierStats>,
    failures_by_category: HashMap<String, usize>,
    results: Vec<SourceVerifyResult>,
}

#[derive(Debug, Default, Serialize, Deserialize)]
struct TierStats {
    total: usize,
    passed: usize,
    failed: usize,
}

#[derive(Debug, Serialize, Deserialize)]
struct HealthProbeResult {
    id: String,
    base_url: String,
    final_url: Option<String>,
    status: Option<u16>,
    migrated: bool,
    cloudflare: bool,
    dead: bool,
    error: Option<String>,
}

fn load_sources(
    catalog: Option<PathBuf>,
    index: Option<PathBuf>,
    public_key: Option<String>,
) -> Result<Vec<SourceConfig>, String> {
    if let Some(idx_path) = index {
        let pk = public_key.ok_or("--public-key is required when using --index")?;
        let raw = std::fs::read_to_string(&idx_path).map_err(|e| e.to_string())?;
        let signed: SignedIndex = serde_json::from_str(&raw).map_err(|e| e.to_string())?;
        let payload = verify_and_decode_index(&signed, &pk).map_err(|e| e.to_string())?;
        return Ok(payload.sources);
    }
    let cat_path = catalog.ok_or("either --catalog or --index must be provided")?;
    let raw = std::fs::read_to_string(&cat_path).map_err(|e| e.to_string())?;
    serde_json::from_str(&raw).map_err(|e| e.to_string())
}

async fn verify_one(src: ConfiguredSource) -> SourceVerifyResult {
    let start = Instant::now();
    let cfg = src.config().clone();
    let engine = cfg.engine.map(|e| format!("{e:?}"));

    let mut res = SourceVerifyResult {
        id: cfg.id.clone(),
        name: cfg.name.clone(),
        lang: cfg.lang.clone(),
        base_url: cfg.base_url.clone(),
        tier: cfg.tier(),
        engine,
        ok: false,
        step_reached: "init".into(),
        failure_category: None,
        error: None,
        manga_count: 0,
        chapter_count: 0,
        page_count: 0,
        image_format: None,
        image_bytes: 0,
        elapsed_ms: 0,
    };

    // Step 1: popular(1)
    let mangas = match src.popular(1).await {
        Ok(m) if !m.is_empty() => m,
        Ok(_) => {
            res.step_reached = "popular".into();
            res.failure_category = Some(FailureCategory::SelectorMismatch);
            res.error = Some("popular(1) returned 0 items".into());
            res.elapsed_ms = start.elapsed().as_millis();
            return res;
        }
        Err(e) => {
            res.step_reached = "popular".into();
            res.failure_category = Some(e.category());
            res.error = Some(e.to_string());
            res.elapsed_ms = start.elapsed().as_millis();
            return res;
        }
    };
    res.manga_count = mangas.len();

    // Step 2: details + chapters on manga[0..5]
    let mut chosen_chapters = None;
    let mut last_err = None;
    for candidate in mangas.iter().take(5) {
        let _ = src.details(&candidate.url).await;
        match src.chapters(&candidate.url).await {
            Ok(chs) if !chs.is_empty() => {
                chosen_chapters = Some(chs);
                break;
            }
            Ok(_) => {
                last_err = Some((
                    FailureCategory::SelectorMismatch,
                    "chapters() returned 0 items".to_string(),
                ));
            }
            Err(e) => {
                last_err = Some((e.category(), e.to_string()));
            }
        }
    }
    let chs = match chosen_chapters {
        Some(c) => c,
        None => {
            let (cat, msg) = last_err.unwrap_or((
                FailureCategory::SelectorMismatch,
                "no chapters found".into(),
            ));
            res.step_reached = "chapters".into();
            res.failure_category = Some(cat);
            res.error = Some(msg);
            res.elapsed_ms = start.elapsed().as_millis();
            return res;
        }
    };
    res.chapter_count = chs.len();

    // Step 3: pages (prefer chs[1] if available to avoid newest-chapter paywall, fallback to chs[0])
    let target_ch = if chs.len() > 1 { &chs[1] } else { &chs[0] };
    let pages = match src.pages(&target_ch.url).await {
        Ok(p) if !p.is_empty() => p,
        Ok(_) => {
            res.step_reached = "pages".into();
            res.failure_category = Some(FailureCategory::SelectorMismatch);
            res.error = Some("pages() returned 0 images".into());
            res.elapsed_ms = start.elapsed().as_millis();
            return res;
        }
        Err(e) => {
            res.step_reached = "pages".into();
            res.failure_category = Some(e.category());
            res.error = Some(e.to_string());
            res.elapsed_ms = start.elapsed().as_millis();
            return res;
        }
    };
    res.page_count = pages.len();

    // Step 4: fetch_image(page[0]) with magic bytes validation
    match src.fetch_image(&pages[0]).await {
        Ok(img) => {
            res.ok = true;
            res.step_reached = "fetch_image".into();
            res.image_format = Some(format!("{:?}", img.format));
            res.image_bytes = img.bytes.len();
        }
        Err(e) => {
            res.step_reached = "fetch_image".into();
            res.failure_category = Some(e.category());
            res.error = Some(e.to_string());
        }
    }

    res.elapsed_ms = start.elapsed().as_millis();
    res
}

#[tokio::main]
async fn main() {
    tracing_subscriber::fmt()
        .with_env_filter(tracing_subscriber::EnvFilter::from_default_env())
        .init();

    let cli = Cli::parse();
    match cli.command {
        Commands::Keygen { out } => {
            let (sk, pk) = generate_keypair();
            let kp = KeypairFile {
                secret_key_b64: sk,
                public_key_b64: pk.clone(),
            };
            if let Some(p) = out.parent() {
                let _ = std::fs::create_dir_all(p);
            }
            std::fs::write(&out, serde_json::to_string_pretty(&kp).unwrap()).unwrap();
            println!("Generated Ed25519 keypair -> {}", out.display());
            println!("Public key: {pk}");
        }
        Commands::Sign {
            catalog,
            secret_key,
            out,
        } => {
            let raw = std::fs::read_to_string(&catalog).expect("read catalog");
            let sources: Vec<SourceConfig> = serde_json::from_str(&raw).expect("parse catalog");
            let payload = IndexPayload {
                version: 1,
                generated_at: "2026-12-05T00:00:00Z".into(),
                sources,
            };
            let signed = sign_index(&payload, &secret_key).expect("sign index");
            if let Some(p) = out.parent() {
                let _ = std::fs::create_dir_all(p);
            }
            std::fs::write(&out, serde_json::to_string_pretty(&signed).unwrap()).unwrap();
            println!(
                "Signed {} sources -> {}",
                payload.sources.len(),
                out.display()
            );
        }
        Commands::VerifyIndex { index, public_key } => {
            let raw = std::fs::read_to_string(&index).expect("read index");
            let signed: SignedIndex = serde_json::from_str(&raw).expect("parse index");
            let payload = verify_and_decode_index(&signed, &public_key)
                .expect("Ed25519 signature verification failed");
            println!(
                "VALID Ed25519 signature! version={}, sources={}",
                payload.version,
                payload.sources.len()
            );
        }
        Commands::Verify {
            catalog,
            index,
            public_key,
            concurrency,
            timeout_secs,
            limit,
            out,
            cfsolve_bin,
            cfsolve_profile,
        } => {
            let mut sources = load_sources(catalog, index, public_key).expect("load sources");
            if let Some(n) = limit {
                sources.truncate(n);
            }
            let total = sources.len();
            println!("Verifying {total} sources (concurrency={concurrency}, timeout={timeout_secs}s)...");
            let registry = SourceRegistry::from_configs_unverified(sources, timeout_secs)
                .expect("init registry");
            let instances = registry.instantiate_all();

            let profile_ua = cfsolve_profile.as_ref().and_then(|p| {
                let raw = std::fs::read_to_string(p).ok()?;
                let v: serde_json::Value = serde_json::from_str(&raw).ok()?;
                v.pointer("/transport/headers/User-Agent")
                    .or_else(|| v.get("user_agent"))
                    .or_else(|| v.get("userAgent"))
                    .and_then(|u| u.as_str())
                    .map(|s| s.to_string())
            });

            let start = Instant::now();
            let mut results: Vec<SourceVerifyResult> = stream::iter(instances)
                .map(|src| tokio::spawn(verify_one(src)))
                .buffer_unordered(concurrency)
                .filter_map(|r| async { r.ok() })
                .collect()
                .await;

            // If cfsolve is configured, solve CloudflareBlocked sources in pure Rust & retry!
            if let (Some(bin), Some(prof)) = (cfsolve_bin, cfsolve_profile) {
                let cf_ids: std::collections::HashSet<String> = results
                    .iter()
                    .filter(|r| !r.ok && r.failure_category == Some(FailureCategory::CloudflareBlocked))
                    .map(|r| r.id.clone())
                    .collect();
                if !cf_ids.is_empty() {
                    println!("Running pure-Rust cfsolve on {} cloudflare_blocked sources...", cf_ids.len());
                    let cf_sources: Vec<ConfiguredSource> = registry
                        .instantiate_all()
                        .into_iter()
                        .filter(|s| cf_ids.contains(&s.config().id))
                        .collect();
                    let ua = profile_ua.unwrap_or_default();
                    let mut grouped: HashMap<String, Vec<ConfiguredSource>> = HashMap::new();
                    for src in cf_sources {
                        let host = url::Url::parse(&src.config().base_url)
                            .ok()
                            .and_then(|u| u.host_str().map(|h| h.to_ascii_lowercase()))
                            .unwrap_or_else(|| src.config().base_url.clone());
                        grouped.entry(host).or_default().push(src);
                    }
                    let groups: Vec<Vec<ConfiguredSource>> = grouped.into_values().collect();
                    println!("cfsolve: {} sources across {} hosts", groups.iter().map(|g| g.len()).sum::<usize>(), groups.len());
                    let clearances: Vec<(String, Option<(String, String)>)> = stream::iter(groups.iter().map(|group| {
                        let bin = bin.clone();
                        let prof = prof.clone();
                        let ua = ua.clone();
                        let base_url = group[0].config().base_url.clone();
                        let host = url::Url::parse(&base_url).ok().and_then(|u| u.host_str().map(|h| h.to_ascii_lowercase())).unwrap_or_default();
                        tokio::spawn(async move {
                            let tmp_dir = std::env::temp_dir().join(format!("cfsolve_{}_{}", std::process::id(), base_url.replace(|c: char| !c.is_ascii_alphanumeric(), "_")));
                            let _ = std::fs::remove_dir_all(&tmp_dir);
                            let out = tokio::time::timeout(
                                std::time::Duration::from_secs(90),
                                tokio::process::Command::new(&bin)
                                    .arg("--page")
                                    .arg(&base_url)
                                    .arg(&tmp_dir)
                                    .arg("--solve")
                                    .arg("--fingerprint")
                                    .arg(&prof)
                                    .output(),
                            )
                            .await
                            .ok()
                            .and_then(|r| r.ok());
                            let _ = std::fs::remove_dir_all(&tmp_dir);
                            let _ = ua;
                            let solved = out.and_then(|o| {
                                let stdout = String::from_utf8_lossy(&o.stdout);
                                let cookie = stdout.lines().find(|l| l.starts_with("cf_clearance="))?.trim().to_string();
                                let cleared = stdout
                                    .lines()
                                    .find_map(|l| l.strip_prefix("Cleared the challenge: "))
                                    .and_then(|rest| rest.split_whitespace().next())
                                    .unwrap_or(&base_url)
                                    .to_string();
                                Some((cookie, cleared))
                            });
                            (host, solved)
                        })
                    }))
                    .buffer_unordered(4)
                    .filter_map(|r| async { r.ok() })
                    .collect()
                    .await;
                    let clearance_map: HashMap<String, (String, String)> = clearances
                        .into_iter()
                        .filter_map(|(host, c)| c.map(|v| (host, v)))
                        .collect();
                    let mut retry_sources = Vec::new();
                    for group in groups {
                        for src in group {
                            let host = url::Url::parse(&src.config().base_url)
                                .ok()
                                .and_then(|u| u.host_str().map(|h| h.to_ascii_lowercase()))
                                .unwrap_or_default();
                            if let Some((cookie, cleared)) = clearance_map.get(&host) {
                                src.http_client().set_domain_clearance(&src.config().base_url, cookie.clone(), ua.clone());
                                src.http_client().set_domain_clearance(cleared, cookie.clone(), ua.clone());
                            }
                            retry_sources.push(src);
                        }
                    }
                    let retried: Vec<SourceVerifyResult> = stream::iter(retry_sources)
                        .map(|src| tokio::spawn(async move { verify_one(src).await }))
                        .buffer_unordered(6)
                        .filter_map(|r| async { r.ok() })
                        .collect()
                        .await;
                    let recovered_cf = retried.iter().filter(|r| r.ok).count();
                    println!("cfsolve recovered {recovered_cf}/{} CF-blocked sources!", retried.len());
                    let retry_map: HashMap<String, SourceVerifyResult> =
                        retried.into_iter().map(|r| (r.id.clone(), r)).collect();
                    for r in &mut results {
                        if let Some(updated) = retry_map.get(&r.id) {
                            *r = updated.clone();
                        }
                    }
                }
            }

            let elapsed_total_ms = start.elapsed().as_millis();
            let passed = results.iter().filter(|r| r.ok).count();
            let failed = total.saturating_sub(passed);
            let pass_rate_pct = if total == 0 {
                0.0
            } else {
                (passed as f64 / total as f64) * 100.0
            };

            let mut by_tier: HashMap<String, TierStats> = HashMap::new();
            let mut failures_by_category: HashMap<String, usize> = HashMap::new();
            for r in &results {
                let tier_key = format!("{:?}", r.tier);
                let entry = by_tier.entry(tier_key).or_default();
                entry.total += 1;
                if r.ok {
                    entry.passed += 1;
                } else {
                    entry.failed += 1;
                    if let Some(cat) = r.failure_category {
                        *failures_by_category.entry(cat.to_string()).or_insert(0) += 1;
                    }
                }
            }

            println!(
                "\n=== VERIFY COMPLETE: {passed}/{total} passed ({pass_rate_pct:.1}%) in {elapsed_total_ms}ms ==="
            );
            for (tier, st) in &by_tier {
                println!("  {tier}: {}/{} passed", st.passed, st.total);
            }
            if !failures_by_category.is_empty() {
                println!("  Failure breakdown:");
                for (cat, cnt) in &failures_by_category {
                    println!("    {cat}: {cnt}");
                }
            }

            let report = VerifySummaryReport {
                total_tested: total,
                passed,
                failed,
                pass_rate_pct,
                elapsed_total_ms,
                by_tier,
                failures_by_category,
                results,
            };
            if let Some(out_path) = out {
                if let Some(p) = out_path.parent() {
                    let _ = std::fs::create_dir_all(p);
                }
                std::fs::write(&out_path, serde_json::to_string_pretty(&report).unwrap()).unwrap();
                println!("Wrote report -> {}", out_path.display());
            }
        }
        Commands::HealthCheck {
            catalog,
            concurrency,
            timeout_secs,
            out,
            apply_migrations_out,
        } => {
            let mut sources = load_sources(Some(catalog), None, None).expect("load catalog");
            let http = Arc::new(HttpClient::new(timeout_secs).expect("http client"));
            println!("Running health-check on {} sources...", sources.len());

            let probes: Vec<HealthProbeResult> = stream::iter(sources.clone())
                .map(|cfg| {
                    let http = Arc::clone(&http);
                    tokio::spawn(async move {
                        match http.probe_url(&cfg.base_url, &cfg.headers).await {
                            Ok((final_url, status, cf)) => {
                                let orig_host = url::Url::parse(&cfg.base_url)
                                    .ok()
                                    .and_then(|u| u.host_str().map(|s| s.to_string()));
                                let final_host = url::Url::parse(&final_url)
                                    .ok()
                                    .and_then(|u| u.host_str().map(|s| s.to_string()));
                                let migrated = orig_host.is_some()
                                    && final_host.is_some()
                                    && orig_host != final_host
                                    && status < 400;
                                let dead = status == 404 || status == 410;
                                HealthProbeResult {
                                    id: cfg.id,
                                    base_url: cfg.base_url,
                                    final_url: Some(final_url),
                                    status: Some(status),
                                    migrated,
                                    cloudflare: cf,
                                    dead,
                                    error: None,
                                }
                            }
                            Err(e) => {
                                let cat = e.category();
                                HealthProbeResult {
                                    id: cfg.id,
                                    base_url: cfg.base_url,
                                    final_url: None,
                                    status: None,
                                    migrated: false,
                                    cloudflare: cat == FailureCategory::CloudflareBlocked,
                                    dead: cat == FailureCategory::DeadDomain,
                                    error: Some(e.to_string()),
                                }
                            }
                        }
                    })
                })
                .buffer_unordered(concurrency)
                .filter_map(|r| async { r.ok() })
                .collect()
                .await;

            let migrated_cnt = probes.iter().filter(|p| p.migrated).count();
            let cf_cnt = probes.iter().filter(|p| p.cloudflare).count();
            let dead_cnt = probes.iter().filter(|p| p.dead).count();
            println!(
                "Health-check: total={}, migrated={migrated_cnt}, cloudflare={cf_cnt}, dead={dead_cnt}",
                probes.len()
            );

            if let Some(mig_out) = apply_migrations_out {
                let mut map: HashMap<String, String> = HashMap::new();
                for p in &probes {
                    if p.migrated {
                        if let Some(fu) = &p.final_url {
                            if let Ok(u) = url::Url::parse(fu) {
                                let new_base = format!(
                                    "{}://{}",
                                    u.scheme(),
                                    u.host_str().unwrap_or_default()
                                );
                                map.insert(p.id.clone(), new_base);
                            }
                        }
                    }
                }
                for s in &mut sources {
                    if let Some(new_base) = map.get(&s.id) {
                        s.base_url = new_base.clone();
                    }
                }
                std::fs::write(&mig_out, serde_json::to_string_pretty(&sources).unwrap()).unwrap();
                println!("Applied {} migrations -> {}", map.len(), mig_out.display());
            }

            if let Some(out_path) = out {
                if let Some(p) = out_path.parent() {
                    let _ = std::fs::create_dir_all(p);
                }
                std::fs::write(&out_path, serde_json::to_string_pretty(&probes).unwrap()).unwrap();
            }
        }
        Commands::SelfHeal {
            catalog,
            report,
            concurrency,
            timeout_secs,
            out_catalog,
            out_report,
        } => {
            let mut sources = load_sources(Some(catalog), None, None).expect("load catalog");
            let rep_raw = std::fs::read_to_string(&report).expect("read report");
            let rep: VerifySummaryReport = serde_json::from_str(&rep_raw).expect("parse report");
            let mismatch_ids: std::collections::HashSet<String> = rep
                .results
                .iter()
                .filter(|r| !r.ok && r.failure_category == Some(FailureCategory::SelectorMismatch))
                .map(|r| r.id.clone())
                .collect();
            println!("Self-healing {} selector_mismatch sources...", mismatch_ids.len());

            let http = Arc::new(HttpClient::new(timeout_secs).expect("http client"));
            let targets: Vec<SourceConfig> = sources
                .iter()
                .filter(|s| mismatch_ids.contains(&s.id))
                .cloned()
                .collect();

            let healed: Vec<(String, Option<kuroha_sources::model::CmsEngine>, Option<String>, Option<String>)> =
                stream::iter(targets)
                    .map(|cfg| {
                        let http = Arc::clone(&http);
                        tokio::spawn(async move {
                            let html = http
                                .get_text(&cfg.base_url, &cfg.headers, Some(&cfg.base_url))
                                .await
                                .ok()?;
                            let lower = html.to_ascii_lowercase();
                            let mut new_engine = None;
                            let mut new_pop_url = None;
                            let mut new_pop_item = None;

                            if lower.contains("ts_reader") || lower.contains("class=\"bsx\"") {
                                new_engine = Some(kuroha_sources::model::CmsEngine::MangaThemesia);
                                new_pop_url = Some("{base_url}/".to_string());
                            } else if lower.contains("wp-manga") || lower.contains("page-item-detail") {
                                new_engine = Some(kuroha_sources::model::CmsEngine::Madara);
                                new_pop_url = Some("{base_url}/".to_string());
                            } else if lower.contains("reading-content") || lower.contains("manga__item") {
                                new_pop_url = Some("{base_url}/".to_string());
                                new_pop_item = Some("div.manga__item, div.page-item-detail, article".to_string());
                            } else if lower.contains("/series/") {
                                new_pop_url = Some("{base_url}/".to_string());
                                new_pop_item = Some("a[href*='/series/']".to_string());
                            }
                            Some((cfg.id, new_engine, new_pop_url, new_pop_item))
                        })
                    })
                    .buffer_unordered(concurrency)
                    .filter_map(|r| async { r.ok().flatten() })
                    .collect()
                    .await;

            let mut patch_map = HashMap::new();
            for (id, eng, pop_url, pop_item) in healed {
                if eng.is_some() || pop_url.is_some() || pop_item.is_some() {
                    patch_map.insert(id, (eng, pop_url, pop_item));
                }
            }
            for s in &mut sources {
                if let Some((eng, pop_url, pop_item)) = patch_map.get(&s.id) {
                    if let Some(e) = eng {
                        s.engine = Some(*e);
                    }
                    if let Some(u) = pop_url {
                        s.selectors.popular_url = Some(u.clone());
                    }
                    if let Some(it) = pop_item {
                        s.selectors.popular_item = Some(it.clone());
                    }
                }
            }
            std::fs::write(&out_catalog, serde_json::to_string_pretty(&sources).unwrap()).unwrap();
            println!(
                "Patched {} sources -> {}",
                patch_map.len(),
                out_catalog.display()
            );

            // Re-verify only the patched subset to measure self-heal recovery
            let patched_sources: Vec<SourceConfig> = sources
                .into_iter()
                .filter(|s| patch_map.contains_key(&s.id))
                .collect();
            let reg = SourceRegistry::from_configs_unverified(patched_sources, timeout_secs)
                .expect("registry");
            let re_results: Vec<SourceVerifyResult> = stream::iter(reg.instantiate_all())
                .map(|src| tokio::spawn(verify_one(src)))
                .buffer_unordered(concurrency)
                .filter_map(|r| async { r.ok() })
                .collect()
                .await;
            let recovered = re_results.iter().filter(|r| r.ok).count();
            println!(
                "Self-heal verification: {recovered}/{} patched sources recovered!",
                re_results.len()
            );
            if let Some(or) = out_report {
                let summary = serde_json::json!({
                    "patched_count": re_results.len(),
                    "recovered_count": recovered,
                    "recovery_rate_pct": if re_results.is_empty() { 0.0 } else { (recovered as f64 / re_results.len() as f64) * 100.0 },
                    "results": re_results
                });
                std::fs::write(&or, serde_json::to_string_pretty(&summary).unwrap()).unwrap();
            }
        }
        Commands::Stats { catalog } => {
            let sources = load_sources(Some(catalog), None, None).expect("load catalog");
            let mut by_tier: HashMap<String, usize> = HashMap::new();
            let mut by_engine: HashMap<String, usize> = HashMap::new();
            let mut by_lang: HashMap<String, usize> = HashMap::new();
            for s in &sources {
                *by_tier.entry(format!("{:?}", s.tier())).or_insert(0) += 1;
                if let Some(e) = s.engine {
                    *by_engine.entry(format!("{e:?}")).or_insert(0) += 1;
                }
                *by_lang.entry(s.lang.clone()).or_insert(0) += 1;
            }
            println!("Total sources: {}", sources.len());
            println!("By tier: {by_tier:?}");
            println!("By engine: {by_engine:?}");
            println!("Top languages: {by_lang:?}");
        }
    }
}
