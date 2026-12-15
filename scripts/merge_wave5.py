#!/usr/bin/env python3
import json, re, subprocess

CAT_PATH = "/home/hussain/Projects/kuroha-source/catalog/sources_verified_working.json"
INDEX_PATH = "/home/hussain/Projects/kuroha-source/catalog/index.json"
KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')

def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())

def dom_of(u):
    return re.sub(r'^https?://(www\.)?', '', (u or '').lower()).split('/')[0]

cat = json.load(open(CAT_PATH))
existing_ids = {s["id"] for s in cat}
existing_norms = {norm(s.get("name")) for s in cat}
existing_doms = {dom_of(s.get("base_url")) for s in cat if s.get("base_url")}

# 1. Add the 5 freshly 9/9-verified Wave 5 standalone sources
t12_raw = {s["id"]: s for s in json.load(open("/tmp/w5_t12_raw.json"))}
t12_rep = json.load(open("/tmp/w5_t12_report.json"))
qjs_raw = json.load(open("/tmp/w5_qjs_raw.json"))

added_standalone = []
for rep in t12_rep:
    if rep.get("ok"):
        s = t12_raw[rep["id"]]
        if s["id"] not in existing_ids and norm(s["name"]) not in existing_norms:
            cat.append(s)
            existing_ids.add(s["id"])
            existing_norms.add(norm(s["name"]))
            existing_doms.add(dom_of(s["base_url"]))
            added_standalone.append(s["name"])

for s in qjs_raw:
    if s["id"] not in existing_ids and norm(s["name"]) not in existing_norms:
        cat.append(s)
        existing_ids.add(s["id"])
        existing_norms.add(norm(s["name"]))
        existing_doms.add(dom_of(s["base_url"]))
        added_standalone.append(s["name"])

# 2. Add remaining LIVE Top-500 Keiyoushi + EverythingMoe sites as requires_webview: true
probe = json.load(open("/tmp/missing_probe_results.json"))

# Known aliases already in catalog (do NOT duplicate!)
ALIAS_COVERED = {
    "lehzin", "lezhin", "likemanga", "yaoiflix", "mangalek", "mangalink",
    "bakamanhua", "lxmanga", "baozimanhua", "twmanga",
    # Retail ebook stores (not free manga readers)
    "rakutenkobo", "jpbookstore",
    # Local self-hosted server
    "komga",
}

added_wv_top500 = []
added_wv_emoe = []
for r in probe:
    kind = r.get("probe_kind")
    if kind in ("dead", "http_err", "local_or_empty"):
        continue
    name = r["name"].strip()
    url = (r.get("probe_info") if str(r.get("probe_info","")).startswith("http") else r.get("url","")).rstrip("/")
    if not url or "127.0.0.1" in url:
        continue
    n = norm(name)
    d = dom_of(url)
    if n in ALIAS_COVERED or n in existing_norms or (d and d in existing_doms):
        continue
    lang = r.get("lang") or "en"
    nsfw = any(k in (name + " " + url).lower() for k in ("hentai", "porn", "xxx", "milf", "yaoi", "ero", "18", "lust", "wn01", "niyaniya", "hipercool", "lerhentais", "toon18", "dehentai", "a15c"))
    prefix = "emoe" if r["src"].startswith("emoe_") else "ky"
    sid = f"{prefix}_{slugify(name)}_{lang}"
    if sid in existing_ids:
        sid = f"{sid}_wv"
    entry = {
        "id": sid,
        "name": name,
        "lang": lang,
        "base_url": url,
        "nsfw": nsfw,
        "requires_webview": True,
        "tier": "tier2_declarative",
        "declarative": {
            "popular_url": "{base}/",
            "search_url": "{base}/?s={query}",
            "mode": "html"
        }
    }
    cat.append(entry)
    existing_ids.add(sid)
    existing_norms.add(n)
    if d:
        existing_doms.add(d)
    if r["src"].startswith("emoe_"):
        added_wv_emoe.append(name)
    else:
        added_wv_top500.append(name)

# Save & Sign
json.dump(cat, open(CAT_PATH, "w"), indent=2)
key = json.load(open(KEY_PATH))["secret_key_b64"]
subprocess.run([SIGNER, "sign", "--catalog", CAT_PATH, "--secret-key", key, "--out", INDEX_PATH], check=True)

# Compute strict brand totals
brands = {}
for s in cat:
    k = s["name"].strip().lower()
    if k not in brands or (brands[k].get("requires_webview") and not s.get("requires_webview")):
        brands[k] = s
wv_brands = sum(1 for b in brands.values() if b.get("requires_webview"))
standalone_brands = len(brands) - wv_brands

print(f"Added standalone 9/9 verified ({len(added_standalone)}): {added_standalone}")
print(f"Added Top-500 live WebView-gated ({len(added_wv_top500)}): {added_wv_top500[:15]}...")
print(f"Added EverythingMoe live WebView-gated ({len(added_wv_emoe)}): {added_wv_emoe}")
print(f"\n=== FINAL SIGNED CATALOG STATS ===")
print(f"Total entries: {len(cat)}")
print(f"Unique brands (strict 1-brand=1-source): {len(brands)} ({standalone_brands} standalone + {wv_brands} requires_webview)")
