#!/usr/bin/env python3
import json, os, re, subprocess

EXT_ROOT = "/home/hussain/Projects/kuroha-source/_reference_repos/extensions-source/src"
CAT_PATH = "/home/hussain/Projects/kuroha-source/catalog/sources_verified_working.json"
MISSING_PATH = "/tmp/ky_live_missing.json"
KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"

THEME_TO_ENGINE = {
    "madara": "madara",
    "mangathemesia": "manga_themesia",
    "mangadex": "manga_dex_api",
    "heancms": "hean_cms",
    "wpcomics": "wp_comics",
    "foolslide": "fool_slide",
    "guya": "guya",
    "zeistmanga": "zeist_manga",
    "keyoapp": "keyoapp",
    "mmrcms": "mmrcms",
    "mangabox": "manga_box",
    "fmreader": "fm_reader",
    "pizzareader": "pizza_reader",
    "liliana": "liliana",
    "zmanga": "z_manga",
    "onemanga": "one_manga",
    "iken": "iken",
    "manga18": "manga18",
    "galleryadults": "gallery_adults",
    "madtheme": "madtheme",
    "hotcomics": "hotcomics",
    "animebootstrap": "anime_bootstrap",
    "scan": "scan",
    "natsu": "natsu",
    "batoto": "batoto",
    "gattsu": "gattsu",
    "mangaworld": "manga_world",
    "comiciviewer": "comici_viewer",
    "gigaviewer": "giga_viewer",
    "mangahub": "manga_hub",
    "mccms": "mc_cms",
    "grouple": "grouple",
    "sinmh": "sin_mh",
    "mangacatalog": "manga_catalog",
    "masonry": "masonry",
    "duckscans": "duck_scans",
    "kemono": "kemono",
    "zinmangaart": "zin_manga_art",
    "mangareader": "manga_themesia",
}

STANDALONE_TO_ENGINE = {
    "yaoime": "yaoime",
    "plumics": "plumics",
    "cinblue": "cin_blue",
    "ninehentai": "nine_hentai",
    "mangaball": "manga_ball",
    "mangadot": "manga_dot",
    "mangalotus": "manga_lotus",
    "mangamillion": "manga_million",
    "hentairun": "hentai_run",
    "comicfury": "comic_fury",
    "hentai3": "hentai3",
    "hentaihand": "hentai_hand",
    "globalcomix": "global_comix",
    "namicomi": "nami_comi",
    "mangaplus": "manga_plus",
    "mangafire": "manga_fire",
    "xcomic": "xcomic",
    "toonspace": "toon_space",
    "pornpics": "porn_pics",
    "swarm": "swarm",
    "sexkomix2": "sex_komix2",
    "webcomics": "webcomics",
    "fsicomics": "fsi_comics",
    "niadd": "niadd",
    "myreadingmanga": "my_reading_manga",
    "webtoons": "webtoons",
    "toomics": "toomics",
    "ahrigallery": "ahri_gallery",
    "simplyhentai": "simply_hentai",
    "comicomoe": "comico_moe",
    "toonsutra": "toonsutra",
    "asurascans": "asura_scans",
    "manhwa18net": "manhwa18_net",
    "mangapluscreators": "manga_plus_creators",
    "rawspa": "raw_spa",
    "atsumaru": "atsumaru",
    "rokuhentai": "roku_hentai",
    "solomanga": "solo_manga",
    "dbmultiverse": "db_multiverse",
    "mangapill": "manga_pill",
    "tcbscans": "tcb_scans",
    "mangatown": "mangatown",
    "tapas": "tapas",
}

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')

def read_kt_files(ext_dir):
    out = []
    if not ext_dir or not os.path.exists(ext_dir):
        return ""
    for r, _, fs in os.walk(ext_dir):
        for f in fs:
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

def extract_str_fn(kt, fn_name):
    m = re.search(rf'fun\s+{fn_name}\s*\([^)]*\)\s*(?::\s*String\s*)?=\s*"([^"]+)"', kt)
    if m:
        return m.group(1)
    m = re.search(rf'fun\s+{fn_name}\s*\([^)]*\)[^{{]*\{{\s*return\s+"([^"]+)"', kt)
    if m:
        return m.group(1)
    return None

def extract_url_fn(kt, fn_name):
    m = re.search(rf'fun\s+{fn_name}\s*\([^)]*\)[^{{=]*(?:=|\{{)[^{{}}]*?GET\(\s*"([^"]+)"', kt, re.S)
    if not m:
        return None
    u = m.group(1)
    if "$baseUrl" not in u:
        return None
    u = u.replace("$baseUrl", "{base}")
    u = re.sub(r'\$\{?page\}?', '{page}', u)
    u = re.sub(r'\$\{?query\}?', '{query}', u)
    if "$" in u:
        return None
    return u

def build_entry(m, requires_webview=False):
    name = m["name"]
    lang = m.get("lang", "en") or "en"
    base_url = (m.get("base_url") or m.get("url") or m.get("baseUrl") or "").rstrip("/")
    if not base_url:
        return None
    pkg = m.get("pkg", "")
    nsfw = bool(m.get("nsfw", False))
    ext_dir, ext_slug = find_ext_dir(pkg)
    bg_txt = ""
    if ext_dir:
        bg = os.path.join(ext_dir, "build.gradle.kts")
        if os.path.exists(bg):
            bg_txt = open(bg, errors="ignore").read()
    kt = read_kt_files(ext_dir)

    host = re.sub(r'^https?://(www\.)?', '', base_url).split('/')[0]
    src_id = f"ky_{slugify(host)}_{slugify(lang)}"

    theme = None
    tm = re.search(r'(?:themePkg|theme)\s*=\s*"([^"]+)"', bg_txt)
    if tm:
        theme = tm.group(1).lower()
    else:
        im = re.search(r'import\s+eu\.kanade\.tachiyomi\.multisrc\.([a-zA-Z0-9_]+)\.', kt)
        if im:
            theme = im.group(1).lower()

    engine = None
    if theme and theme in THEME_TO_ENGINE:
        engine = THEME_TO_ENGINE[theme]
    elif ext_slug and ext_slug.lower() in STANDALONE_TO_ENGINE:
        engine = STANDALONE_TO_ENGINE[ext_slug.lower()]

    if engine:
        selectors = {}
        if engine == "madara":
            ms = re.search(r'mangaSubString\s*=\s*"([^"]+)"', kt)
            if ms:
                sub = ms.group(1).strip("/")
                selectors["popular_url"] = f"{{base}}/{sub}/page/{{page}}/?m_orderby=views"
            if re.search(r'useNewChapterEndpoint\s*=\s*true', kt):
                selectors["use_new_chapter_endpoint"] = True
        elif engine == "manga_themesia":
            md = re.search(r'mangaUrlDirectory\s*=\s*"([^"]+)"', kt)
            if md:
                sub = md.group(1).strip("/")
                selectors["popular_url"] = f"{{base}}/{sub}/?page={{page}}&order=popular"
        p_sel = extract_str_fn(kt, "popularMangaSelector")
        if p_sel and len(p_sel) < 120 and "$" not in p_sel:
            selectors["popular_item"] = p_sel
        c_sel = extract_str_fn(kt, "chapterListSelector")
        if c_sel and len(c_sel) < 120 and "$" not in c_sel:
            selectors["chapter_item"] = c_sel

        entry = {
            "id": src_id,
            "name": name,
            "lang": lang,
            "base_url": base_url,
            "nsfw": nsfw,
            "requires_webview": requires_webview,
            "tier": "tier1_cms",
            "engine": engine,
        }
        if selectors:
            entry["selectors"] = selectors
        return entry

    pop_url = extract_url_fn(kt, "popularMangaRequest") or "{base}/"
    search_url = extract_url_fn(kt, "searchMangaRequest") or "{base}/?s={query}"
    list_sel = extract_str_fn(kt, "popularMangaSelector")
    ch_sel = extract_str_fn(kt, "chapterListSelector")
    pg_sel = None
    pm = re.search(r'fun\s+pageListParse[^{]*\{(.*?)\n\s*\}', kt, re.S)
    if pm:
        sm = re.search(r'\.select\(\s*"([^"]+)"\s*\)', pm.group(1))
        if sm and "$" not in sm.group(1) and len(sm.group(1)) < 120:
            pg_sel = sm.group(1)

    spec = {
        "popular_url": pop_url,
        "search_url": search_url,
        "mode": "html",
    }
    if list_sel and "$" not in list_sel and len(list_sel) < 140:
        spec["list_selector"] = list_sel
    if ch_sel and "$" not in ch_sel and len(ch_sel) < 140:
        spec["chapter_list_selector"] = ch_sel
    if pg_sel:
        spec["page_img_selector"] = pg_sel

    return {
        "id": src_id,
        "name": name,
        "lang": lang,
        "base_url": base_url,
        "nsfw": nsfw,
        "requires_webview": requires_webview,
        "tier": "tier2_declarative",
        "declarative": spec,
    }

def main():
    cat = json.load(open(CAT_PATH))
    cat_brands = {re.sub(r'\s*\([^)]*\)\s*$', '', s.get('name', '')).strip().lower() for s in cat}
    missing = json.load(open(MISSING_PATH))

    alive_entries = []
    cf_entries = []
    seen_ids = {s["id"] for s in cat}

    for m in missing:
        brand = re.sub(r'\s*\([^)]*\)\s*$', '', m.get('name', '')).strip().lower()
        if brand in cat_brands:
            continue
        st = m.get("status", "")
        if st == "alive":
            e = build_entry(m, requires_webview=False)
            if e and e["id"] not in seen_ids:
                seen_ids.add(e["id"])
                alive_entries.append(e)
        elif st.startswith("cf_"):
            e = build_entry(m, requires_webview=True)
            if e and e["id"] not in seen_ids:
                seen_ids.add(e["id"])
                cf_entries.append(e)

    t1_alive = [e for e in alive_entries if e["tier"] == "tier1_cms"]
    t2_alive = [e for e in alive_entries if e["tier"] == "tier2_declarative"]
    print(f"Wave 2 built: {len(t1_alive)} Tier1 alive, {len(t2_alive)} Tier2 alive, {len(cf_entries)} CF requires_webview")

    key = json.load(open(KEY_PATH))["secret_key_b64"]

    def save_and_sign(prefix, items, chunk_size=45):
        chunks = [items[i:i+chunk_size] for i in range(0, len(items), chunk_size)]
        for idx, ch in enumerate(chunks):
            raw_p = f"/tmp/{prefix}_{idx}_raw.json"
            sig_p = f"/tmp/{prefix}_{idx}_signed.json"
            json.dump(ch, open(raw_p, "w"), indent=2)
            subprocess.run([SIGNER, "sign", "--catalog", raw_p, "--secret-key", key, "--out", sig_p], check=True)
        return len(chunks)

    n1 = save_and_sign("w2_t1", t1_alive, 45)
    n2 = save_and_sign("w2_t2", t2_alive, 45)
    json.dump(cf_entries, open("/tmp/w2_cf_raw.json", "w"), indent=2)
    print(f"Signed {n1} Tier1 chunk(s) and {n2} Tier2 chunk(s); saved /tmp/w2_cf_raw.json")

if __name__ == "__main__":
    main()
