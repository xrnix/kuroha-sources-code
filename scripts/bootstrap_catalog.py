#!/usr/bin/env python3
"""Bootstrap kuroha-sources JSON catalog from cloned reference repositories."""

import json
import os
import re
import glob
from collections import Counter
from urllib.parse import urlparse

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(BASE, "_reference_repos")
OUT_PATH = os.path.join(BASE, "catalog", "sources.json")

KOTATSU_ENGINE_MAP = {
    "madara": "madara",
    "mangareader": "manga_themesia",
    "zeistmanga": "zeist_manga",
    "heancms": "hean_cms",
    "heancmsalt": "hean_cms",
    "iken": "iken",
    "wpcomics": "wp_comics",
    "foolslide": "fool_slide",
    "guya": "guya",
    "keyoapp": "keyoapp",
    "mmrcms": "mmrcms",
    "mangabox": "manga_box",
    "fmreader": "fm_reader",
    "pizzareader": "pizza_reader",
    "liliana": "liliana",
    "zmanga": "z_manga",
    "onemanga": "one_manga",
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
}

KEIYOUSHI_ENGINE_MAP = {
    "madara": "madara",
    "mangathemesia": "manga_themesia",
    "zeistmanga": "zeist_manga",
    "heancms": "hean_cms",
    "iken": "iken",
    "wpcomics": "wp_comics",
    "foolslide": "fool_slide",
    "guya": "guya",
    "keyoapp": "keyoapp",
    "mmrcms": "mmrcms",
    "mangabox": "manga_box",
    "fmreader": "fm_reader",
    "pizzareader": "pizza_reader",
    "liliana": "liliana",
    "zmanga": "z_manga",
    "manga18": "manga18",
    "galleryadults": "gallery_adults",
    "yiimadara": "madara",
    "zinmangaart": "madara",
    "yiimanga": "madara",
    "initmanga": "madara",
    "uzaymanga": "manga_themesia",
    "vinetheme": "manga_themesia",
    "crunchyscanst": "madara",
    "solomanga": "madara",
    "mangareader": "manga_themesia",
    "natsuid": "manga_themesia",
    "komikindo": "manga_themesia",
    "manhwaindo": "manga_themesia",
    "manhwaz": "madara",
    "renascans": "manga_themesia",
    "scanreader": "mmrcms",
    "comiciviewer": "comici_viewer",
    "gigaviewer": "giga_viewer",
    "mangahub": "manga_hub",
    "mccms": "mc_cms",
    "grouple": "grouple",
    "sinmh": "sin_mh",
    "mangacatalog": "manga_catalog",
}

BAD_DOMAINS = {"example.com", "localhost", "127.0.0.1", "0.0.0.0"}

def norm_host(url_or_domain: str) -> str:
    s = url_or_domain.strip().lower()
    if "://" not in s:
        s = "https://" + s
    p = urlparse(s)
    host = p.netloc.split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    return host

def make_id(prefix: str, host: str, lang: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "_", f"{prefix}_{host}_{lang}").strip("_")
    return clean[:64]

def extract_kotatsu():
    sources = []
    site_dir = os.path.join(REF, "kotatsu-parsers-redo", "src", "main", "kotlin", "org", "koitharu", "kotatsu", "parsers", "site")
    for sub, engine in KOTATSU_ENGINE_MAP.items():
        pattern = os.path.join(site_dir, sub, "**", "*.kt")
        for path in sorted(glob.glob(pattern, recursive=True)):
            if path.endswith("Parser.kt"):
                continue
            txt = open(path, errors="ignore").read()
            m_ann = re.search(r'@MangaSourceParser\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*"([^"]*)"', txt)
            if not m_ann:
                continue
            src_name = m_ann.group(2)
            lang = m_ann.group(3) or "all"
            domain = None
            m_dom = re.search(r'ConfigKey\.Domain\(\s*"([^"]+)"', txt)
            if m_dom:
                domain = m_dom.group(1).strip()
            else:
                m_ctor = re.search(r'MangaParserSource\.[A-Z0-9_]+\s*,\s*"([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})"', txt)
                if m_ctor:
                    domain = m_ctor.group(1).strip()
            if not domain or "." not in domain or norm_host(domain) in BAD_DOMAINS:
                continue
            nsfw = "ContentType.HENTAI" in txt
            selectors = {}
            if "useNewChapterEndpoint = true" in txt:
                selectors["use_new_chapter_endpoint"] = True
            base_url = domain if domain.startswith("http") else f"https://{domain}"
            sources.append({
                "id": make_id("kt", norm_host(domain), lang),
                "name": src_name,
                "lang": lang,
                "base_url": base_url.rstrip("/"),
                "nsfw": nsfw,
                "engine": engine,
                "selectors": selectors,
                "origin_repo": "kotatsu-parsers-redo",
            })
    return sources

def extract_keiyoushi():
    sources = []
    src_dir = os.path.join(REF, "extensions-source", "src")
    for gradle in sorted(glob.glob(os.path.join(src_dir, "*", "*", "build.gradle.kts"))):
        ext_dir = os.path.dirname(gradle)
        g_txt = open(gradle, errors="ignore").read()

        # Find multisrc import in any .kt file inside ext_dir
        engine = None
        kt_files = glob.glob(os.path.join(ext_dir, "src", "**", "*.kt"), recursive=True)
        kt_all = ""
        for kf in kt_files:
            kt_all += open(kf, errors="ignore").read() + "\n"
        m_imp = re.search(r"eu\.kanade\.tachiyomi\.multisrc\.([a-z0-9_]+)\.", kt_all)
        if m_imp:
            engine = KEIYOUSHI_ENGINE_MAP.get(m_imp.group(1).lower())
        if not engine:
            # Also check old themePkg syntax just in case
            m_theme = re.search(r"themePkg\s*=\s*['\"]([^'\"]+)['\"]", g_txt)
            if m_theme:
                engine = KEIYOUSHI_ENGINE_MAP.get(m_theme.group(1).strip().lower())
        if not engine:
            continue

        m_name = re.search(r'name\s*=\s*"([^"]+)"', g_txt)
        m_url = re.search(r'baseUrl\s*=\s*"(https?://[^"]+)"', g_txt)
        if not m_url:
            continue
        base_url = m_url.group(1).strip().rstrip("/")
        host = norm_host(base_url)
        if not host or "." not in host or host in BAD_DOMAINS:
            continue
        parts = ext_dir.split(os.sep)
        lang = parts[-2]
        name = m_name.group(1).strip() if m_name else host
        nsfw = "ContentWarning.NSFW" in g_txt or "isNsfw = true" in g_txt
        selectors = {}
        if "useNewChapterEndpoint = true" in kt_all:
            selectors["use_new_chapter_endpoint"] = True
        sources.append({
            "id": make_id("ky", host, lang),
            "name": name,
            "lang": lang,
            "base_url": base_url,
            "nsfw": nsfw,
            "engine": engine,
            "selectors": selectors,
            "origin_repo": "keiyoushi",
        })
    return sources

def extract_aidoku():
    sources = []
    src_dir = os.path.join(REF, "aidoku-sources", "sources")
    for sjson in sorted(glob.glob(os.path.join(src_dir, "*", "res", "source.json"))):
        d = os.path.dirname(os.path.dirname(sjson))
        try:
            meta = json.load(open(sjson))
        except Exception:
            continue
        info = meta.get("info", {})
        urls = info.get("urls") or ([info["url"]] if info.get("url") else [])
        if not urls:
            continue
        base_url = urls[0].strip().rstrip("/")
        host = norm_host(base_url)
        if not host or "." not in host or host in BAD_DOMAINS:
            continue
        rs_all = ""
        for rf in glob.glob(os.path.join(d, "src", "**", "*.rs"), recursive=True):
            rs_all += open(rf, errors="ignore").read() + "\n"
        engine = None
        for key, eng in [
            ("madara", "madara"),
            ("mangathemesia", "manga_themesia"),
            ("wpcomics", "wp_comics"),
            ("heancms", "hean_cms"),
            ("liliana", "liliana"),
            ("zmanga", "z_manga"),
            ("mmrcms", "mmrcms"),
            ("foolslide", "fool_slide"),
        ]:
            if key in rs_all.lower():
                engine = eng
                break
        if not engine:
            continue
        langs = info.get("languages") or ([info["lang"]] if info.get("lang") else ["en"])
        lang = langs[0]
        sources.append({
            "id": make_id("ai", host, lang),
            "name": info.get("name", host),
            "lang": lang,
            "base_url": base_url,
            "nsfw": info.get("contentRating", 0) >= 2,
            "engine": engine,
            "selectors": {},
            "origin_repo": "aidoku-sources",
        })
    return sources

def extract_nyora_data_driven():
    sources = []
    cat_path = os.path.join(REF, "nyora-data-driven", "catalogue.json")
    if not os.path.exists(cat_path):
        return sources
    cat = json.load(open(cat_path))
    eng_map = {**KOTATSU_ENGINE_MAP, "mangadex": "manga_dex_api", "heancmsalt": "hean_cms"}
    for item in cat.get("sources", []):
        eng_raw = (item.get("engine") or "").lower()
        engine = eng_map.get(eng_raw)
        if not engine:
            continue
        domain = (item.get("domain") or "").strip()
        if not domain or "." not in domain or norm_host(domain) in BAD_DOMAINS:
            continue
        base_url = domain if domain.startswith("http") else f"https://{domain}"
        cfg = item.get("config") or {}
        selectors = {}
        if cfg.get("listUrl"):
            lu = "/" + cfg["listUrl"].strip("/")
            if engine == "madara":
                selectors["popular_url"] = f"{{base_url}}{lu}/page/{{page}}/?m_orderby=views"
            elif engine == "manga_themesia":
                selectors["popular_url"] = f"{{base_url}}{lu}/?page={{page}}&order=popular"
            else:
                selectors["popular_url"] = f"{{base_url}}{lu}/?page={{page}}"
        sel_cfg = cfg.get("selectors") or {}
        if sel_cfg.get("chapters"):
            selectors["chapter_item"] = sel_cfg["chapters"]
        if sel_cfg.get("chapterLink"):
            selectors["chapter_link"] = sel_cfg["chapterLink"]
        if sel_cfg.get("pages") or sel_cfg.get("images"):
            selectors["page_img"] = sel_cfg.get("pages") or sel_cfg.get("images")
        if cfg.get("withoutAjax") is False:
            selectors["use_new_chapter_endpoint"] = True

        lang = item.get("lang") or "all"
        sources.append({
            "id": make_id("ny", norm_host(domain), lang),
            "name": item.get("name") or domain,
            "lang": lang,
            "base_url": base_url.rstrip("/"),
            "nsfw": bool(item.get("nsfw")),
            "engine": engine,
            "selectors": selectors,
            "origin_repo": "nyora-data-driven",
        })
    return sources

def main():
    ny = extract_nyora_data_driven()
    kt = extract_kotatsu()
    ky = extract_keiyoushi()
    ai = extract_aidoku()
    print(f"Extracted raw: Nyora={len(ny)}, Kotatsu-Redo={len(kt)}, Keiyoushi={len(ky)}, Aidoku={len(ai)}")

    # Merge & deduplicate by normalized host (preferring Nyora config overrides -> Keiyoushi -> Kotatsu-Redo -> Aidoku)
    by_host = {}
    for s in ny + ky + kt + ai:
        h = norm_host(s["base_url"])
        if h not in by_host:
            by_host[h] = s

    by_host["mangadex.org"] = {
        "id": "mangadex_en",
        "name": "MangaDex",
        "lang": "en",
        "base_url": "https://mangadex.org",
        "nsfw": False,
        "engine": "manga_dex_api",
        "selectors": {},
        "origin_repo": "kuroha",
    }

    merged = list(by_host.values())
    seen_ids = set()
    for s in merged:
        base_id = s["id"]
        idx = 2
        while s["id"] in seen_ids:
            s["id"] = f"{base_id}_{idx}"
            idx += 1
        seen_ids.add(s["id"])

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w") as f:
        json.dump(merged, f, indent=2)

    eng_counts = Counter(s["engine"] for s in merged)
    print(f"Merged unique hosts: {len(merged)} -> {OUT_PATH}")
    print("Top engines:", eng_counts.most_common())

if __name__ == "__main__":
    main()
