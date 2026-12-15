#!/usr/bin/env python3
"""
Harvest source icons from Keiyoushi (_reference_repos/extensions-source) first,
then fall back to fetching website apple-touch-icon / favicon for remaining brands.
Outputs deduplicated PNG icons to <out_icons_dir>/<domain>.png and updates
icon_url in sources_verified_working.json to point at xrnix/kuroha-sources.
"""

import io
import json
import os
import re
import shutil
import ssl
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

CATALOG_PATH = Path("/home/hussain/Projects/kuroha-source/catalog/sources_verified_working.json")
KEIYOUSHI_SRC = Path("/home/hussain/Projects/kuroha-source/_reference_repos/extensions-source/src")
OUT_ICONS_DIR = Path("/home/hussain/Projects/kuroha-source/catalog/icons")
GITHUB_ICON_BASE = "https://raw.githubusercontent.com/xrnix/kuroha-sources/main/icons"

DPI_PRIORITY = [
    "mipmap-xxxhdpi",
    "mipmap-xxhdpi",
    "mipmap-xhdpi",
    "mipmap-hdpi",
    "mipmap-mdpi",
    "drawable-xxxhdpi",
    "drawable-xxhdpi",
    "drawable-xhdpi",
    "drawable",
]

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"


def norm_host(url: str) -> str:
    try:
        h = urllib.parse.urlsplit(url.strip()).hostname or ""
    except Exception:
        h = ""
    h = h.lower().strip(".")
    if h.startswith("www."):
        h = h[4:]
    return h


def norm_name(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def find_best_icon(ext_dir: Path) -> Path | None:
    res_dir = ext_dir / "res"
    if not res_dir.is_dir():
        return None
    for dpi in DPI_PRIORITY:
        p = res_dir / dpi / "ic_launcher.png"
        if p.is_file():
            return p
    for p in res_dir.rglob("ic_launcher.png"):
        return p
    return None


def index_keiyoushi():
    by_host: dict[str, Path] = {}
    by_name: dict[str, Path] = {}
    by_slug: dict[str, Path] = {}

    if not KEIYOUSHI_SRC.is_dir():
        return by_host, by_name, by_slug

    for lang_dir in KEIYOUSHI_SRC.iterdir():
        if not lang_dir.is_dir():
            continue
        for ext_dir in lang_dir.iterdir():
            if not ext_dir.is_dir():
                continue
            icon = find_best_icon(ext_dir)
            if not icon:
                continue

            by_slug.setdefault(ext_dir.name.lower(), icon)

            for gf in (ext_dir / "build.gradle.kts", ext_dir / "build.gradle"):
                if gf.is_file():
                    txt = gf.read_text("utf-8", "replace")
                    for m in re.finditer(r'baseUrl\s*=\s*"([^"]+)"', txt):
                        h = norm_host(m.group(1))
                        if h:
                            by_host.setdefault(h, icon)
                    for m in re.finditer(r'(?:name|extName)\s*=\s*"([^"]+)"', txt):
                        nn = norm_name(m.group(1))
                        if nn:
                            by_name.setdefault(nn, icon)

            for kt in ext_dir.rglob("*.kt"):
                txt = kt.read_text("utf-8", "replace")
                for m in re.finditer(r'https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', txt):
                    h = norm_host(m.group(0))
                    if h and not any(bad in h for bad in ("github.com", "google.com", "w3.org", "android.com", "apache.org", "example.com")):
                        by_host.setdefault(h, icon)

    return by_host, by_name, by_slug


def fetch_bytes(url: str, timeout: int = 8) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as r:
            if r.status >= 400:
                return None
            return r.read(512 * 1024)
    except Exception:
        return None


def to_png_bytes(raw: bytes) -> bytes | None:
    if not raw or len(raw) < 32:
        return None
    low = raw[:256].lstrip().lower()
    if low.startswith(b"<!doctype") or low.startswith(b"<html") or low.startswith(b"<svg"):
        return None
    if HAS_PIL:
        try:
            im = Image.open(io.BytesIO(raw))
            if im.width < 16 or im.height < 16:
                return None
            im = im.convert("RGBA")
            if max(im.width, im.height) > 192:
                im.thumbnail((192, 192), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, format="PNG", optimize=True)
            return buf.getvalue()
        except Exception:
            return None
    # Fallback without Pillow: only accept real PNG
    if raw[:8] == b"\x89PNG\r\n\x1a\n":
        return raw
    return None


def harvest_website_icon(base_url: str) -> bytes | None:
    html_bytes = fetch_bytes(base_url, timeout=8)
    candidates: list[str] = []
    if html_bytes:
        html = html_bytes[:100_000].decode("utf-8", "replace")
        for m in re.finditer(r"<link\b[^>]*>", html, re.I):
            tag = m.group(0)
            rel_m = re.search(r'rel\s*=\s*["\']([^"\']+)["\']', tag, re.I)
            href_m = re.search(r'href\s*=\s*["\']([^"\']+)["\']', tag, re.I)
            if not rel_m or not href_m:
                continue
            rel = rel_m.group(1).lower()
            href = href_m.group(1).strip()
            if not href or href.startswith("data:"):
                continue
            if "apple-touch-icon" in rel:
                candidates.insert(0, urllib.parse.urljoin(base_url, href))
            elif "icon" in rel:
                candidates.append(urllib.parse.urljoin(base_url, href))

    candidates.append(urllib.parse.urljoin(base_url, "/apple-touch-icon.png"))
    candidates.append(urllib.parse.urljoin(base_url, "/favicon.ico"))

    seen = set()
    for c in candidates:
        if c in seen:
            continue
        seen.add(c)
        raw = fetch_bytes(c, timeout=6)
        if raw:
            png = to_png_bytes(raw)
            if png:
                return png
    return None


def main():
    print(f"Pillow available: {HAS_PIL}")
    with open(CATALOG_PATH) as f:
        catalog = json.load(f)

    by_host, by_name, by_slug = index_keiyoushi()
    print(f"Keiyoushi index: {len(by_host)} hosts, {len(by_name)} names, {len(by_slug)} slugs")

    OUT_ICONS_DIR.mkdir(parents=True, exist_ok=True)

    # Group by primary host so multi-lang variants share one icon file
    host_to_entries: dict[str, list[dict]] = {}
    for s in catalog:
        h = norm_host(s.get("base_url", "")) or norm_name(s.get("name", "")) or s["id"]
        host_to_entries.setdefault(h, []).append(s)

    print(f"Unique brand hosts in catalog: {len(host_to_entries)} (total entries: {len(catalog)})")

    keiyoushi_hits = 0
    missing_hosts: list[tuple[str, str]] = []

    for h, entries in host_to_entries.items():
        out_file = OUT_ICONS_DIR / f"{h}.png"
        if out_file.is_file() and out_file.stat().st_size > 0:
            keiyoushi_hits += 1
            continue

        matched_icon: Path | None = by_host.get(h)
        if not matched_icon:
            for e in entries:
                nn = norm_name(e.get("name", ""))
                if nn in by_name:
                    matched_icon = by_name[nn]
                    break
                if nn in by_slug:
                    matched_icon = by_slug[nn]
                    break

        if matched_icon:
            shutil.copyfile(matched_icon, out_file)
            keiyoushi_hits += 1
        else:
            missing_hosts.append((h, entries[0].get("base_url", "")))

    print(f"Keiyoushi / cached matches: {keiyoushi_hits}/{len(host_to_entries)}")
    print(f"Fetching website icons for {len(missing_hosts)} remaining hosts...")

    web_hits = 0
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(harvest_website_icon, url): h for h, url in missing_hosts if url}
        for fut in as_completed(futs):
            h = futs[fut]
            png = fut.result()
            if png:
                (OUT_ICONS_DIR / f"{h}.png").write_bytes(png)
                web_hits += 1

    print(f"Website icon hits: {web_hits}/{len(missing_hosts)}")

    # Update icon_url in catalog
    assigned = 0
    for h, entries in host_to_entries.items():
        if (OUT_ICONS_DIR / f"{h}.png").is_file():
            url = f"{GITHUB_ICON_BASE}/{h}.png"
            for e in entries:
                e["icon_url"] = url
                assigned += 1

    with open(CATALOG_PATH, "w") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)

    print(f"Assigned icon_url to {assigned}/{len(catalog)} entries ({keiyoushi_hits + web_hits}/{len(host_to_entries)} brands)")


if __name__ == "__main__":
    main()
