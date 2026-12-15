#!/usr/bin/env python3
import json, os, re, subprocess

EXT_ROOT = "/home/hussain/Projects/kuroha-source/_reference_repos/extensions-source/src"
CAT_PATH = "/home/hussain/Projects/kuroha-source/catalog/sources_verified_working.json"
MISSING_PATH = "/tmp/ky_live_missing.json"
KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')

def read_kt_files(ext_dir):
    out = []
    if not ext_dir or not os.path.exists(ext_dir):
        return ""
    for r, _, fs in os.walk(ext_dir):
        for f in sorted(fs):
            if f.endswith(".kt"):
                out.append(open(os.path.join(r, f), errors="ignore").read())
    return "\n".join(out)

def find_ext_dir(pkg):
    parts = pkg.split(".")
    if len(parts) < 6:
        return None, None
    lang, ext = parts[4], parts[5]
    d = os.path.join(EXT_ROOT, lang, ext)
    if os.path.exists(d):
        return d, ext
    for sub in os.listdir(EXT_ROOT):
        cand = os.path.join(EXT_ROOT, sub, ext)
        if os.path.exists(cand):
            return cand, ext
    return None, ext

def extract_fn_body(kt, fn_name):
    m = re.search(rf'(?:override\s+)?(?:suspend\s+)?fun\s+{fn_name}\s*\([^)]*\)[^{{=]*', kt)
    if not m:
        return ""
    start = m.end()
    if start < len(kt) and kt[start] == '=':
        # single expression function up to next blank line or next override/fun
        end = kt.find("\n\n", start)
        return kt[start:end if end != -1 else start + 600]
    if start < len(kt) and kt[start] == '{':
        depth = 0
        for i in range(start, min(len(kt), start + 3500)):
            if kt[i] == '{': depth += 1
            elif kt[i] == '}':
                depth -= 1
                if depth == 0:
                    return kt[start:i+1]
        return kt[start:start+1500]
    return ""

def clean_kt_url(raw):
    u = raw.replace("$baseUrl", "{base}")
    u = re.sub(r'\$\{?page\}?', '{page}', u)
    u = re.sub(r'\$\{?query\}?', '{query}', u)
    u = re.sub(r'\$\{?getPage\(page\)\}?', '0', u)
    if "$" in u:
        return None
    if not u.startswith("{base}") and not u.startswith("http"):
        return None
    return u

def extract_kei_url(body):
    # Direct string in client.get("$baseUrl/...") or GET("$baseUrl/...")
    for pat in (r'(?:client\.get|GET)\(\s*"([^"]+)"', r'val\s+url\s*=\s*"([^"]+)"'):
        m = re.search(pat, body)
        if m:
            u = clean_kt_url(m.group(1))
            if u:
                return u
    # HttpUrl builder: baseUrl.toHttpUrl().newBuilder().addPathSegment("...").addQueryParameter("q", query)
    if "toHttpUrl()" in body and "newBuilder()" in body:
        segs = re.findall(r'addPathSegment\(\s*"([^"$]+)"\s*\)', body)
        segs += [p.strip("/") for p in re.findall(r'addPathSegments\(\s*"([^"$]+)"\s*\)', body)]
        qparams = re.findall(r'addQueryParameter\(\s*"([^"]+)"\s*,\s*([^)]+)\)', body)
        path = "/" + "/".join(s.strip("/") for s in segs if s.strip("/")) if segs else "/"
        qs = []
        for k, v in qparams:
            v = v.strip()
            if v in ("query", "query.trim()"):
                qs.append(f"{k}={{query}}")
            elif v in ("page.toString()", "\"$page\""):
                qs.append(f"{k}={{page}}")
            elif v.startswith('"') and v.endswith('"') and "$" not in v:
                qs.append(f"{k}={v[1:-1]}")
        return "{base}" + path + (("?" + "&".join(qs)) if qs else "")
    return None

def extract_first_select(body):
    for m in re.finditer(r'\.select\(\s*"([^"$]+)"\s*\)', body):
        sel = m.group(1).strip()
        if 2 <= len(sel) <= 140 and not sel.startswith("meta") and sel not in ("a", "img", "script", "p"):
            return sel
    return None

def main():
    cat = json.load(open(CAT_PATH))
    cat_brands = {re.sub(r'\s*\([^)]*\)\s*$', '', s.get('name', '')).strip().lower() for s in cat}
    missing = json.load(open(MISSING_PATH))
    seen_ids = {s["id"] for s in cat}

    kei_entries = []
    for m in missing:
        brand = re.sub(r'\s*\([^)]*\)\s*$', '', m.get('name', '')).strip().lower()
        if brand in cat_brands or m.get("status") != "alive":
            continue
        base_url = (m.get("base_url") or "").rstrip("/")
        if not base_url:
            continue
        ext_dir, ext_slug = find_ext_dir(m.get("pkg", ""))
        kt = read_kt_files(ext_dir)
        if "KeiSource" not in kt or ".asJsoup()" not in kt:
            continue

        lang = m.get("lang", "en") or "en"
        host = re.sub(r'^https?://(www\.)?', '', base_url).split('/')[0]
        src_id = f"ky_{slugify(host)}_{slugify(lang)}"
        if src_id in seen_ids:
            continue
        seen_ids.add(src_id)

        pop_body = extract_fn_body(kt, "getPopularManga")
        srch_body = extract_fn_body(kt, "getSearchManga")
        list_body = extract_fn_body(kt, "parseMangaList") or extract_fn_body(kt, "parsePopularManga") or pop_body
        ch_body = extract_fn_body(kt, "getChapterList")
        pg_body = extract_fn_body(kt, "getPageList")

        pop_url = extract_kei_url(pop_body) or "{base}/"
        srch_url = extract_kei_url(srch_body) or "{base}/?s={query}"
        list_sel = extract_first_select(list_body)
        ch_sel = extract_first_select(ch_body)
        pg_sel = extract_first_select(pg_body)

        # Only include if we extracted at least one real URL or selector beyond defaults
        if pop_url == "{base}/" and not list_sel and not ch_sel and not pg_sel:
            continue

        spec = {
            "popular_url": pop_url,
            "search_url": srch_url,
            "mode": "html",
        }
        if list_sel:
            spec["list_selector"] = list_sel
        if ch_sel:
            spec["chapter_list_selector"] = ch_sel
        if pg_sel:
            spec["page_img_selector"] = pg_sel

        entry = {
            "id": src_id,
            "name": m["name"],
            "lang": lang,
            "base_url": base_url,
            "nsfw": bool(m.get("nsfw", False)),
            "requires_webview": False,
            "tier": "tier2_declarative",
            "declarative": spec,
        }
        kei_entries.append(entry)

    print(f"Extracted {len(kei_entries)} KeiSource+Jsoup HTML configs")
    key = json.load(open(KEY_PATH))["secret_key_b64"]
    chunks = [kei_entries[i:i+42] for i in range(0, len(kei_entries), 42)]
    for idx, ch in enumerate(chunks):
        raw_p = f"/tmp/w2_kei_{idx}_raw.json"
        sig_p = f"/tmp/w2_kei_{idx}_signed.json"
        json.dump(ch, open(raw_p, "w"), indent=2)
        subprocess.run([SIGNER, "sign", "--catalog", raw_p, "--secret-key", key, "--out", sig_p], check=True)
    print(f"Signed {len(chunks)} KeiSource chunks")

if __name__ == "__main__":
    main()
