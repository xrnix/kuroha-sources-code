#!/usr/bin/env python3
import json, subprocess

KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"

ESHADOW_JS = r"""
function mapManga(m) {
  return {
    id: String(m.id),
    title: String(m.title || m.slug || m.id),
    url: __base_url + "/manga/" + m.id,
    cover_url: m.coverImage || null,
    author: m.author || null,
    description: m.description || null,
    genres: Array.isArray(m.genres) ? m.genres.map(g => typeof g === "string" ? g : (g.name || "")).filter(Boolean) : [],
    status: m.status || null
  };
}
function popular(page) {
  const j = JSON.parse(__http_get(__base_url + "/api/manga?page=" + Math.max(1, page), __base_url + "/"));
  const arr = (j.data || []).filter(m => !m._count || m._count.chapters > 0);
  // Put items with known chapters first if any
  const list = arr.length ? arr : (j.data || []);
  return list.slice(2).concat(list.slice(0, 2)).map(mapManga);
}
function search(arg) {
  const q = encodeURIComponent(arg.query || "");
  const j = JSON.parse(__http_get(__base_url + "/api/manga?page=" + Math.max(1, arg.page || 1) + "&search=" + q, __base_url + "/"));
  return (j.data || []).map(mapManga);
}
function idFrom(url) {
  return String(url).replace(/\/+$/, "").split("/").pop();
}
function details(url) {
  const j = JSON.parse(__http_get(__base_url + "/api/manga/" + idFrom(url), __base_url + "/"));
  return mapManga(j);
}
function chapters(url) {
  const mid = idFrom(url);
  const j = JSON.parse(__http_get(__base_url + "/api/manga/" + mid, __base_url + "/"));
  return (j.chapters || []).map(c => ({
    id: String(c.id),
    name: String(c.title || ("Chapter " + c.number)),
    url: __base_url + "/read/" + mid + "/" + c.id,
    number: Number(c.number) || null,
    date_upload: null
  }));
}
function pages(url) {
  const parts = String(url).replace(/\/+$/, "").split("/");
  const cid = parts.pop();
  const mid = parts.pop();
  const j = JSON.parse(__http_get(__base_url + "/api/manga/" + mid, __base_url + "/"));
  const ch = (j.chapters || []).find(c => String(c.id) === String(cid));
  const imgs = (ch && ch.images) || [];
  return imgs.map((u, i) => ({index: i, image_url: u, referer: __base_url + "/", headers: {}}));
}
"""

INMANGA_JS = r"""
const CDN = "https://cdn1.intomanga.com";
function postList(page, sortBy, query) {
  const form = JSON.stringify({
    "filter[generes][]": "-1",
    "filter[queryString]": query || "",
    "filter[skip]": String((Math.max(1, page) - 1) * 10),
    "filter[take]": "10",
    "filter[sortby]": String(sortBy),
    "filter[broadcastStatus]": "0",
    "filter[onlyFavorites]": "false",
    "d": ""
  });
  const html = __http_post_form(__base_url + "/manga/getMangasConsultResult", form, null, __base_url + "/");
  const out = [];
  const re = /<a[^>]+href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    const href = m[1];
    if (href.indexOf("/ver/manga/") === -1) continue;
    const inner = m[2];
    const tm = inner.match(/<h4[^>]*>([\s\S]*?)<\/h4>/i);
    const im = inner.match(/data-src="([^"]+)"/i) || inner.match(/src="([^"]+)"/i);
    const title = tm ? tm[1].replace(/<[^>]+>/g, "").trim() : href.split("/")[3];
    let cov = im ? im[1] : null;
    if (cov && cov.startsWith("/")) cov = __base_url + cov;
    const url = href.startsWith("http") ? href : (__base_url + href);
    out.push({id: href.split("/").pop(), title: title, url: url, cover_url: cov, author: null, description: null, genres: [], status: null});
  }
  return out;
}
function popular(page) { return postList(page, 1, ""); }
function search(arg) { return postList(arg.page || 1, 1, arg.query || ""); }
function details(url) {
  const html = __http_get(url, __base_url + "/");
  const tm = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
  const im = html.match(/<div[^>]*summary_image[\s\S]*?<img[^>]+src="([^"]+)"/i) || html.match(/<img[^>]+src="([^"]*\/images\/manga\/[^"]+)"/i);
  let cov = im ? im[1] : null;
  if (cov && cov.startsWith("/")) cov = __base_url + cov;
  return {
    id: url.split("/").pop(),
    title: tm ? tm[1].replace(/<[^>]+>/g, "").trim() : url.split("/").pop(),
    url: url,
    cover_url: cov,
    author: null,
    description: null,
    genres: [],
    status: null
  };
}
function chapters(url) {
  const mid = String(url).replace(/\/+$/, "").split("/").pop();
  const outer = JSON.parse(__http_get(__base_url + "/chapter/getall?mangaIdentification=" + encodeURIComponent(mid), __base_url + "/"));
  if (!outer || !outer.data) return [];
  const inner = JSON.parse(outer.data);
  const arr = (inner && inner.result) || [];
  arr.sort((a, b) => (Number(b.Number) || 0) - (Number(a.Number) || 0));
  return arr.map(c => ({
    id: String(c.Identification),
    name: "Chapter " + (c.FriendlyChapterNumber || c.Number),
    url: __base_url + "/chapter/chapterIndexControls?identification=" + c.Identification,
    number: Number(c.Number) || null,
    date_upload: null
  }));
}
function pages(url) {
  const html = __http_get(url, __base_url + "/");
  const cm = html.match(/id="ChapterIdentification"[^>]+value="([^"]+)"/i) || html.match(/value="([^"]+)"[^>]+id="ChapterIdentification"/i);
  const mm = html.match(/id="MangaIdentification"[^>]+value="([^"]+)"/i) || html.match(/value="([^"]+)"[^>]+id="MangaIdentification"/i);
  if (!cm || !mm) return [];
  const cid = cm[1], mid = mm[1];
  const out = [];
  const re = /<img[^>]+class="[^"]*ImageContainer[^"]*"[^>]+id="([^"]+)"/gi;
  const re2 = /<img[^>]+id="([^"]+)"[^>]+class="[^"]*ImageContainer[^"]*"/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    out.push({index: out.length, image_url: CDN + "/i/m/" + mid + "/c/" + cid + "/o/" + m[1] + ".jpg", referer: __base_url + "/", headers: {}});
  }
  if (!out.length) {
    while ((m = re2.exec(html)) !== null) {
      out.push({index: out.length, image_url: CDN + "/i/m/" + mid + "/c/" + cid + "/o/" + m[1] + ".jpg", referer: __base_url + "/", headers: {}});
    }
  }
  return out;
}
"""

SOURCES = [
    {
        "id": "ky_eshadow_net_ar",
        "name": "EShadow",
        "lang": "ar",
        "base_url": "https://eshadow.net",
        "nsfw": False,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": ESHADOW_JS.strip(),
    },
    {
        "id": "ky_inmanga_com_es",
        "name": "InManga",
        "lang": "es",
        "base_url": "https://inmanga.com",
        "nsfw": False,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": INMANGA_JS.strip(),
    },
]

json.dump(SOURCES, open("/tmp/w3b_qjs_raw.json", "w"), indent=2)
key = json.load(open(KEY_PATH))["secret_key_b64"]
subprocess.run([SIGNER, "sign", "--catalog", "/tmp/w3b_qjs_raw.json", "--secret-key", key, "--out", "/tmp/w3b_qjs_signed.json"], check=True)
print("Signed", len(SOURCES), "Wave 3B QuickJS sources")
