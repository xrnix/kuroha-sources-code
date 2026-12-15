#!/usr/bin/env python3
"""Extract Tier 2 Declarative configs from manga-downloader plainhtml.go and Keiyoushi CSS standalones."""

import glob
import json
import os
import re
from urllib.parse import urlparse

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(BASE, "_reference_repos")
CLEAN_PATH = os.path.join(BASE, "catalog", "sources_clean.json")
OUT_PATH = os.path.join(BASE, "catalog", "sources_expanded.json")

BAD_DOMAINS = {"example.com", "localhost", "127.0.0.1", "0.0.0.0"}

def norm_host(url: str) -> str:
    s = url.strip().lower()
    if "://" not in s:
        s = "https://" + s
    h = urlparse(s).netloc.split(":")[0]
    return h[4:] if h.startswith("www.") else h

def make_id(prefix: str, host: str, lang: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", f"{prefix}_{host}_{lang}").strip("_")[:64]

def clean_sel(s: str) -> str:
    return s.strip().strip('"`\'')

def extract_plainhtml():
    path = os.path.join(REF, "manga-downloader", "grabber", "plainhtml.go")
    if not os.path.exists(path):
        return []
    txt = open(path, errors="ignore").read()
    # Extract commented domain + SiteSelector struct
    pattern = re.compile(
        r"//\s*([a-z0-9.-]+\.[a-z]{2,})[^\n]*\n(?:\s*//[^\n]*\n)*\s*\{\s*([^}]+)\}",
        re.M,
    )
    out = []
    for m in pattern.finditer(txt):
        domain = m.group(1).strip().lower()
        body = m.group(2)
        if domain in BAD_DOMAINS:
            continue
        m_title = re.search(r'Title:\s*(`[^`]+`|"[^"]+")', body)
        m_rows = re.search(r'Rows:\s*(`[^`]+`|"[^"]+")', body)
        m_img = re.search(r'Image:\s*(`[^`]+`|"[^"]+")', body)
        m_series = re.search(r'SeriesLink:\s*(`[^`]+`|"[^"]+")', body)
        if not (m_rows and m_img):
            continue
        base_url = f"https://{domain}"
        rows = clean_sel(m_rows.group(1))
        img = clean_sel(m_img.group(1))
        title_sel = clean_sel(m_title.group(1)) if m_title else "h1"
        list_sel = clean_sel(m_series.group(1)) if m_series else "a[href*='/manga/'], a[href*='/series/'], a[href*='/comic/'], a[href*='/title/'], article a"
        out.append({
            "id": make_id("mdl", norm_host(domain), "all"),
            "name": domain,
            "lang": "all",
            "base_url": base_url,
            "nsfw": False,
            "declarative": {
                "mode": "html",
                "popular_url": "{base_url}/",
                "search_url": "{base_url}/?s={query}",
                "list_selector": list_sel,
                "title_selector": "h3, h2, span, a",
                "link_selector": "a",
                "details_title_selector": title_sel,
                "chapter_list_selector": rows,
                "chapter_link_selector": "a",
                "page_img_selector": img,
            },
            "origin_repo": "manga-downloader",
        })
    return out

def extract_keiyoushi_standalones():
    src_dir = os.path.join(REF, "extensions-source", "src")
    out = []
    for g in sorted(glob.glob(os.path.join(src_dir, "*", "*", "build.gradle.kts"))):
        d = os.path.dirname(g)
        gtxt = open(g, errors="ignore").read()
        kts = glob.glob(os.path.join(d, "src", "**", "*.kt"), recursive=True)
        txt = "".join(open(f, errors="ignore").read() + "\n" for f in kts)
        if "eu.kanade.tachiyomi.multisrc." in txt:
            continue
        m_url = re.search(r'baseUrl\s*=\s*"(https?://[^"]+)"', gtxt)
        if not m_url:
            continue
        base_url = m_url.group(1).strip().rstrip("/")
        host = norm_host(base_url)
        if not host or "." not in host or host in BAD_DOMAINS:
            continue
        # Only extract CSS-based extensions
        selects = re.findall(r'\.select(?:First)?\(\s*"([^"]+)"\s*\)', txt)
        if len(selects) < 2:
            continue
        parts = d.split(os.sep)
        lang = parts[-2]
        m_name = re.search(r'name\s*=\s*"([^"]+)"', gtxt)
        name = m_name.group(1).strip() if m_name else host
        nsfw = "ContentWarning.NSFW" in gtxt or "isNsfw = true" in gtxt

        # Heuristic: find listing, chapter, and image selectors from the .kt select() calls
        list_sels = [s for s in selects if any(k in s.lower() for k in ["manga", "series", "item", "card", "grid", "list", "post", "article", "comic", "book", "thumb"])]
        ch_sels = [s for s in selects if any(k in s.lower() for k in ["chapter", "chap", "episode", "ep", "cap"])]
        img_sels = [s for s in selects if "img" in s.lower() or "page" in s.lower() or "reader" in s.lower()]

        list_sel = ", ".join(dict.fromkeys(list_sels[:3])) if list_sels else "article, div.item, a[href*='/manga/'], a[href*='/series/']"
        ch_sel = ", ".join(dict.fromkeys(ch_sels[:3])) if ch_sels else "ul.chapters li, a[href*='chapter']"
        img_sel = ", ".join(dict.fromkeys(img_sels[:3])) if img_sels else "main img, div.reader img, article img"

        # Find first path literal in Fetch/get/popular
        m_path = re.search(r'(?:get|popular)[^"\n]*"(/[^"?\s]+)', txt)
        pop_path = m_path.group(1) if m_path else "/"

        out.append({
            "id": make_id("kys", host, lang),
            "name": name,
            "lang": lang,
            "base_url": base_url,
            "nsfw": nsfw,
            "declarative": {
                "mode": "html",
                "popular_url": f"{{base_url}}{pop_path}",
                "search_url": "{base_url}/?s={query}",
                "list_selector": list_sel,
                "title_selector": "h3, h2, h4, .title, span, a",
                "link_selector": "a",
                "details_title_selector": "h1, h2",
                "chapter_list_selector": ch_sel,
                "chapter_link_selector": "a",
                "page_img_selector": img_sel,
            },
            "origin_repo": "keiyoushi-standalone",
        })
    return out

def main():
    existing = json.load(open(CLEAN_PATH))
    by_host = {norm_host(s["base_url"]): s for s in existing}
    mdl = extract_plainhtml()
    kys = extract_keiyoushi_standalones()
    added_mdl = 0
    added_kys = 0
    for s in mdl:
        h = norm_host(s["base_url"])
        if h not in by_host:
            by_host[h] = s
            added_mdl += 1
    for s in kys:
        h = norm_host(s["base_url"])
        if h not in by_host:
            by_host[h] = s
            added_kys += 1

    merged = list(by_host.values())
    seen_ids = set()
    for s in merged:
        bid = s["id"]
        idx = 2
        while s["id"] in seen_ids:
            s["id"] = f"{bid}_{idx}"
            idx += 1
        seen_ids.add(s["id"])

    with open(OUT_PATH, "w") as f:
        json.dump(merged, f, indent=2)
    print(f"Existing clean={len(existing)}, added plainhtml={added_mdl}, added keiyoushi_standalone={added_kys} -> total={len(merged)} in {OUT_PATH}")

if __name__ == "__main__":
    main()
