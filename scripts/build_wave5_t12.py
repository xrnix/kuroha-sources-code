#!/usr/bin/env python3
import json, os, re, glob, subprocess

EXT_ROOT = "/home/hussain/Projects/kuroha-source/_reference_repos/extensions-source/src"
KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')

# 1. Explicit Tier 1 CMS candidates from Top 500 + EverythingMoe
CANDIDATES = [
    # Tier 1 CMS from Top 500 & EverythingMoe
    {"id": "ky_nicomanga_com_ja", "name": "Nicomanga", "lang": "ja", "base_url": "https://nicomanga.com", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "fm_reader"},
    {"id": "ky_mehentai_live_vi", "name": "MeHentai", "lang": "vi", "base_url": "https://mehentai.live", "nsfw": True, "requires_webview": False, "tier": "tier1_cms", "engine": "madara"},
    {"id": "ky_yaoiflix_fit_tr", "name": "Yaoi Flix", "lang": "tr", "base_url": "https://yaoiflix.fit", "nsfw": True, "requires_webview": False, "tier": "tier1_cms", "engine": "madara"},
    {"id": "ky_comicasura_net_en", "name": "Comic Asura", "lang": "en", "base_url": "https://comicasura.net", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "manga_themesia"},
    {"id": "ky_kumapoi_info_id", "name": "KumaPoi", "lang": "id", "base_url": "https://kumapoi.info", "nsfw": True, "requires_webview": False, "tier": "tier1_cms", "engine": "manga_themesia"},
    {"id": "ky_yurilab_top_id", "name": "Ota Scans", "lang": "id", "base_url": "https://yurilab.top", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "madara"},
    {"id": "ky_m440_in_es", "name": "Mangas.in", "lang": "es", "base_url": "https://m440.in", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "mmrcms"},
    {"id": "ky_manhwaz_cc_en", "name": "ManhwaZ", "lang": "en", "base_url": "https://manhwaz.cc", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "madara"},
    {"id": "ky_rawotaku_com_ja", "name": "RawOtaku", "lang": "ja", "base_url": "https://rawotaku.com", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "manga_themesia"},
    {"id": "ky_jmanga_cloud_ja", "name": "Jmanga", "lang": "ja", "base_url": "https://jmanga.cloud", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "manga_themesia"},
    {"id": "ky_tusachxinhxinh_vi", "name": "TuSachXinhXinh", "lang": "vi", "base_url": "https://tusachxinhxinh12.online", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "madara"},
    {"id": "ky_truyenhentaiz_vi", "name": "TruyenHentaiz", "lang": "vi", "base_url": "https://truyenhentaiz.net", "nsfw": True, "requires_webview": False, "tier": "tier1_cms", "engine": "madara"},
    {"id": "ky_truyentvn_net_vi", "name": "TruyenTVN", "lang": "vi", "base_url": "https://truyentvn.net", "nsfw": False, "requires_webview": False, "tier": "tier1_cms", "engine": "madara"},
    {"id": "emoe_mangadoom_en", "name": "MangaDoom", "lang": "en", "base_url": "https://manga-doom.com", "nsfw": False, "requires_webview": False, "tier": "tier2_declarative", "declarative": {"popular_url": "{base}/popular-manga/{page}", "search_url": "{base}/advanced-search?key={query}", "mode": "html"}},
    {"id": "emoe_freemanhwa_en", "name": "FreeManhwa", "lang": "en", "base_url": "https://freemanhwa.net", "nsfw": True, "requires_webview": False, "tier": "tier2_declarative", "declarative": {"popular_url": "{base}/page/{page}/", "search_url": "{base}/?s={query}", "mode": "html"}},
    {"id": "emoe_likemanga_en", "name": "LikeManga", "lang": "en", "base_url": "https://mgread.io", "nsfw": False, "requires_webview": False, "tier": "tier2_declarative", "declarative": {"popular_url": "{base}/manga/page/{page}/", "search_url": "{base}/?s={query}", "mode": "html"}},
    {"id": "emoe_justmanga_en", "name": "JustManga", "lang": "en", "base_url": "https://justanime.to", "nsfw": False, "requires_webview": False, "tier": "tier2_declarative", "declarative": {"popular_url": "{base}/manga/explore?type=MANGA&page={page}", "search_url": "{base}/manga/explore?q={query}", "mode": "html"}},
    {"id": "emoe_funbe_ko", "name": "Funbe", "lang": "ko", "base_url": "https://014.funbe.org", "nsfw": False, "requires_webview": False, "tier": "tier2_declarative", "declarative": {"popular_url": "{base}/웹툰", "search_url": "{base}/bbs/search.php?stx={query}", "mode": "html"}},
]

# 2. Auto-extract KeiSource Tier 2 declarative configs for remaining Top 500 live brands
t500 = json.load(open("/tmp/top500_true.json"))
already_names = {c["name"].lower() for c in CANDIDATES}

def extract_url_from_kt(kt, fn_names):
    for fn in fn_names:
        m = re.search(rf'fun\s+{fn}\s*\([^)]*\)[^{{=]*[{{=](.{{0,1200}})', kt, re.S)
        if not m:
            continue
        chunk = m.group(1)
        for pat in (r'"(\$baseUrl[^"]*)"', r'"(\$\{baseUrl\}[^"]*)"', r'"(https?://[^"]+)"'):
            mu = re.search(pat, chunk)
            if mu:
                u = mu.group(1).replace("$baseUrl", "{base}").replace("${baseUrl}", "{base}")
                u = re.sub(r'\$\{?page\}?', '{page}', u)
                u = re.sub(r'\$\{?query\}?', '{query}', u)
                if "$" not in u:
                    return u
    return None

for b in t500["missing_live"] + t500["missing_other"]:
    name = b["name"]
    url = (b.get("live_url") or b.get("url") or "").rstrip("/")
    if not url or "127.0.0.1" in url or "..." in url or name.lower() in already_names:
        continue
    gradle = b.get("gradle")
    kt_all = ""
    if gradle and os.path.exists(os.path.dirname(gradle)):
        for kt in glob.glob(os.path.dirname(gradle) + "/src/**/*.kt", recursive=True):
            kt_all += "\n" + open(kt, errors="ignore").read()
    pop = extract_url_from_kt(kt_all, ["popularMangaRequest", "fetchPopularManga", "getPopularManga"])
    srch = extract_url_from_kt(kt_all, ["searchMangaRequest", "fetchSearchManga", "getSearchManga"])
    if not pop:
        pop = "{base}/"
    if not srch:
        srch = "{base}/?s={query}"
    nsfw = any(k in (name + " " + url).lower() for k in ("hentai", "porn", "xxx", "milf", "yaoi", "ero", "18", "lust", "wn01", "niyaniya"))
    CANDIDATES.append({
        "id": f"ky_{slugify(name)}_{b['lang']}",
        "name": name,
        "lang": b["lang"],
        "base_url": url,
        "nsfw": nsfw,
        "requires_webview": False,
        "tier": "tier2_declarative",
        "declarative": {
            "popular_url": pop,
            "search_url": srch,
            "mode": "html"
        }
    })
    already_names.add(name.lower())

print(f"Built {len(CANDIDATES)} Wave 5 Tier 1+2 candidates")
json.dump(CANDIDATES, open("/tmp/w5_t12_raw.json", "w"), indent=2)
key = json.load(open(KEY_PATH))["secret_key_b64"]
subprocess.run([SIGNER, "sign", "--catalog", "/tmp/w5_t12_raw.json", "--secret-key", key, "--out", "/tmp/w5_t12_signed.json"], check=True)
print("Signed /tmp/w5_t12_signed.json")
