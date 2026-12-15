#!/usr/bin/env python3
import json, os, re, subprocess

CAT_PATH = "/home/hussain/Projects/kuroha-source/catalog/sources_verified_working.json"
INDEX_PATH = "/home/hussain/Projects/kuroha-source/catalog/index.json"
KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"
MISSING_PATH = "/tmp/ky_live_missing.json"

def norm_brand(name):
    return re.sub(r'\s*\([^)]*\)\s*$', '', name or '').strip().lower()

def main():
    cat = json.load(open(CAT_PATH))
    existing_ids = {s["id"] for s in cat}
    existing_brands = {norm_brand(s.get("name", "")) for s in cat}
    before_entries = len(cat)
    before_brands = len(existing_brands)

    # Load all raw Wave 2 configs by id
    raw_by_id = {}
    for fn in sorted(os.listdir("/tmp")):
        if (fn.startswith("w2_t1_") or fn.startswith("w2_t2_") or fn.startswith("w2_kei_")) and fn.endswith("_raw.json"):
            for s in json.load(open(f"/tmp/{fn}")):
                raw_by_id[s["id"]] = s

    # Collect all passing IDs from Wave 2 reports (preferring kei / t1 configs)
    pass_sources = []
    report_files = [
        "/tmp/w2_t1_0_report.json",
        "/tmp/w2_kei_0_report.json",
        "/tmp/w2_kei_1_report.json",
        "/tmp/w2_kei_2_report.json",
        "/tmp/w2_t2_3_report.json",
        "/tmp/w2_t2_5_report.json",
    ]
    added_pass = 0
    for rf in report_files:
        if not os.path.exists(rf):
            continue
        raw_p = rf.replace("_report.json", "_raw.json")
        local_raw = {s["id"]: s for s in json.load(open(raw_p))} if os.path.exists(raw_p) else raw_by_id
        for r in json.load(open(rf)):
            if not r.get("ok"):
                continue
            sid = r["id"]
            cfg = local_raw.get(sid) or raw_by_id.get(sid)
            if not cfg:
                continue
            b = norm_brand(cfg.get("name", ""))
            if sid in existing_ids or b in existing_brands:
                continue
            existing_ids.add(sid)
            existing_brands.add(b)
            cat.append(cfg)
            added_pass += 1

    # Merge 139 live CF-gated brands (requires_webview: true)
    added_cf = 0
    if os.path.exists("/tmp/w2_cf_raw.json"):
        for cfg in json.load(open("/tmp/w2_cf_raw.json")):
            sid = cfg["id"]
            b = norm_brand(cfg.get("name", ""))
            if sid in existing_ids or b in existing_brands:
                continue
            cfg["requires_webview"] = True
            existing_ids.add(sid)
            existing_brands.add(b)
            cat.append(cfg)
            added_cf += 1

    # Write updated raw catalog and re-sign index.json
    json.dump(cat, open(CAT_PATH, "w"), indent=2)
    key = json.load(open(KEY_PATH))["secret_key_b64"]
    subprocess.run([SIGNER, "sign", "--catalog", CAT_PATH, "--secret-key", key, "--out", INDEX_PATH], check=True)

    # Recompute exact live Keiyoushi parity
    missing = json.load(open(MISSING_PATH))
    still_alive = 0
    still_cf = 0
    for m in missing:
        b = norm_brand(m.get("name", ""))
        if b in existing_brands:
            continue
        st = m.get("status", "")
        if st == "alive":
            still_alive += 1
        elif st.startswith("cf_"):
            still_cf += 1

    # Total live Keiyoushi brands = 1591
    covered_ky = 1591 - still_alive - still_cf
    wv_total = sum(1 for s in cat if s.get("requires_webview"))
    wv_brands = len({norm_brand(s.get("name", "")) for s in cat if s.get("requires_webview")})
    standalone_brands = len(existing_brands) - wv_brands

    print(f"Merged +{added_pass} verified 9-point passing brands and +{added_cf} live CF requires_webview brands")
    print(f"Catalog entries: {before_entries} -> {len(cat)}")
    print(f"Unique brands:   {before_brands} -> {len(existing_brands)} ({standalone_brands} standalone + {wv_brands} requires_webview)")
    print(f"Keiyoushi live brand parity: {covered_ky}/1591 ({covered_ky*100.0/1591:.1f}%)")
    print(f"Remaining live Keiyoushi brands: {still_alive} non-CF (mostly JSON/GraphQL APIs) + {still_cf} CF")

if __name__ == "__main__":
    main()
