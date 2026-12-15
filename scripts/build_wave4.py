#!/usr/bin/env python3
import json, os, re, subprocess

EXT_ROOT = "/home/hussain/Projects/kuroha-source/_reference_repos/extensions-source/src"
CAT_PATH = "/home/hussain/Projects/kuroha-source/catalog/sources_verified_working.json"
INDEX_PATH = "/home/hussain/Projects/kuroha-source/catalog/index.json"
KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"
MISSING_PATH = "/tmp/ky_live_missing.json"

MANGATIME_JS = r"""
function toImg(t) {
  if (!t) return null;
  if (t.startsWith("http")) return t;
  return __base_url + (t.startsWith("/") ? t : "/" + t);
}
function trpc(ep, inp) {
  const q = encodeURIComponent(JSON.stringify({"0": {"json": inp}}));
  const j = JSON.parse(__http_get(__base_url + "/api/trpc/" + ep + "?batch=1&input=" + q, __base_url + "/"));
  return j[0].result.data.json;
}
function mapSeries(s) {
  return {
    id: String(s.id || s.slug),
    title: String(s.title || s.name || s.slug),
    url: __base_url + "/series/" + s.slug + "#" + s.id,
    cover_url: toImg(s.coverImage || s.cover || s.thumbnail),
    author: s.author || null,
    description: s.description || s.synopsis || null,
    genres: Array.isArray(s.genres) ? s.genres.map(g => typeof g === "string" ? g : (g.name || "")).filter(Boolean) : [],
    status: s.status || null
  };
}
function popular(page) {
  const r = trpc("search.searchSeries", {page: Math.max(1, page), limit: 20, sortBy: "popularity", sortOrder: "desc"});
  return (r.results || []).map(mapSeries);
}
function search(arg) {
  const r = trpc("search.searchSeries", {page: Math.max(1, arg.page || 1), limit: 20, sortBy: "popularity", sortOrder: "desc", query: arg.query || ""});
  return (r.results || []).map(mapSeries);
}
function parseUrl(url) {
  const [left, frag] = String(url).split("#");
  const slug = left.replace(/\/+$/, "").split("/").pop();
  return {slug, id: frag || ""};
}
function details(url) {
  const {slug} = parseUrl(url);
  const s = trpc("content.getSeriesBySlug", {slug: slug});
  return mapSeries(s);
}
function chapters(url) {
  let {slug, id} = parseUrl(url);
  if (!id) {
    const s = trpc("content.getSeriesBySlug", {slug: slug});
    id = String(s.id);
  }
  const r = trpc("content.getChapters", {seriesId: id, limit: -1});
  return (r.chapters || []).filter(c => !c.isLocked).map(c => ({
    id: String(c.id || c.number),
    name: c.title ? ("Chapter " + c.number + " - " + c.title) : ("Chapter " + c.number),
    url: __base_url + "/series/" + slug + "/chapter/" + c.number,
    number: Number(c.number) || null,
    date_upload: null
  }));
}
function pages(url) {
  const m = String(url).match(/\/series\/([^\/]+)\/chapter\/(\d+)/);
  if (!m) return [];
  const r = trpc("content.getChapterPages", {seriesSlug: m[1], chapterNumber: Number(m[2])});
  return (r.pages || []).map((p, i) => ({
    index: i,
    image_url: toImg(typeof p === "string" ? p : (p.url || p.imageUrl)),
    referer: __base_url + "/",
    headers: {}
  }));
}
"""

YAOIHAVEN_JS = r"""
function parseList(html) {
  const start = html.indexOf("doujinshi: [");
  if (start === -1) return [];
  const end = html.indexOf("pages:", start);
  const chunk = html.slice(start, end === -1 ? start + 40000 : end);
  const out = [];
  const re = /\{[^{}]*slug:\s*['"]([^'"]+)['"][^{}]*\}/g;
  let m;
  while ((m = re.exec(chunk)) !== null) {
    const block = m[0];
    const slug = m[1];
    const tm = block.match(/title:\s*['"]([^'"]+)['"]/);
    const cm = block.match(/coverImage:\s*['"]([^'"]+)['"]/);
    const cov = cm ? (cm[1].startsWith("http") ? cm[1] : (__base_url + cm[1])) : null;
    out.push({
      id: slug,
      title: tm ? tm[1] : slug,
      url: __base_url + "/doujinshi/" + slug + "/",
      cover_url: cov,
      author: null,
      description: null,
      genres: [],
      status: null
    });
  }
  return out;
}
function popular(page) {
  const html = __http_get(__base_url + "/doujinshi/?page=" + Math.max(1, page), __base_url + "/");
  return parseList(html);
}
function search(arg) {
  const q = encodeURIComponent(arg.query || "");
  const html = __http_get(__base_url + "/doujinshi/?page=" + Math.max(1, arg.page || 1) + "&q=" + q, __base_url + "/");
  return parseList(html);
}
function details(url) {
  const html = __http_get(url, __base_url + "/");
  const tm = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || html.match(/<title>([\s\S]*?)<\/title>/i);
  const cm = html.match(/src="(\/media\/doujinshi\/[^"]+)"/i);
  return {
    id: url.replace(/\/+$/, "").split("/").pop(),
    title: tm ? tm[1].replace(/<[^>]+>/g, "").trim() : url,
    url: url,
    cover_url: cm ? (__base_url + cm[1]) : null,
    author: null,
    description: null,
    genres: [],
    status: null
  };
}
function chapters(url) {
  return [{id: url, name: "Doujinshi", url: url, number: 1, date_upload: null}];
}
function pages(url) {
  const html = __http_get(url, __base_url + "/");
  const re = /src="(\/media\/doujinshi\/[^"]+)"/gi;
  const seen = {};
  const out = [];
  let m;
  while ((m = re.exec(html)) !== null) {
    const u = __base_url + m[1];
    if (!seen[u]) {
      seen[u] = true;
      out.push({index: out.length, image_url: u, referer: url, headers: {}});
    }
  }
  return out;
}
"""

SOURCES = [
    {
        "id": "ky_mangatime_org_ar",
        "name": "MangaTime",
        "lang": "ar",
        "base_url": "https://mangatime.org",
        "nsfw": False,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": MANGATIME_JS.strip(),
    },
    {
        "id": "ky_yaoihavenreborn_com_all",
        "name": "Yaoi Haven Reborn",
        "lang": "all",
        "base_url": "https://yaoihavenreborn.com",
        "nsfw": True,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": YAOIHAVEN_JS.strip(),
    },
]

json.dump(SOURCES, open("/tmp/w4_qjs_raw.json", "w"), indent=2)
key = json.load(open(KEY_PATH))["secret_key_b64"]
subprocess.run([SIGNER, "sign", "--catalog", "/tmp/w4_qjs_raw.json", "--secret-key", key, "--out", "/tmp/w4_qjs_signed.json"], check=True)
print("Signed", len(SOURCES), "Wave 4 QuickJS sources")
