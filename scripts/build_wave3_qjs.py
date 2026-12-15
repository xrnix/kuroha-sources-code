#!/usr/bin/env python3
import json, subprocess

KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"

COMICLAND_JS = r"""
const API = "https://api.comicland.org/api";
const HDR = JSON.stringify({"Origin": "https://comicland.org", "Referer": "https://comicland.org/"});
function mapManga(m) {
  return {
    id: String(m.slug || m.id),
    title: String(m.title || m.slug || ""),
    url: __base_url + "/comic/" + m.slug,
    cover_url: m.cover_url || null,
    author: (m.authors && m.authors.length) ? m.authors.join(", ") : null,
    description: m.description || null,
    genres: Array.isArray(m.genres) ? m.genres.map(g => typeof g === "string" ? g : (g.name || "")) : [],
    status: null
  };
}
function popular(page) {
  const offset = (Math.max(1, page) - 1) * 20;
  const j = JSON.parse(__http_get_headers(API + "/comics/popular?offset=" + offset + "&limit=20", HDR, __base_url + "/"));
  return ((j.data && j.data.list) || []).map(mapManga);
}
function search(arg) {
  const offset = (Math.max(1, arg.page || 1) - 1) * 20;
  const q = encodeURIComponent(arg.query || "");
  const j = JSON.parse(__http_get_headers(API + "/comic/search?q=" + q + "&offset=" + offset + "&limit=20", HDR, __base_url + "/"));
  return ((j.data && (j.data.items || j.data.list)) || []).map(mapManga);
}
function slugFrom(url) {
  const parts = String(url).replace(/\/+$/, "").split("/");
  return parts[parts.length - 1];
}
function details(url) {
  const slug = slugFrom(url);
  const j = JSON.parse(__http_get_headers(API + "/comic/detail?slug=" + encodeURIComponent(slug), HDR, __base_url + "/"));
  return mapManga(j.data || {slug: slug, title: slug});
}
function chapters(url) {
  const slug = slugFrom(url);
  const j = JSON.parse(__http_get_headers(API + "/comic/detail?slug=" + encodeURIComponent(slug), HDR, __base_url + "/"));
  const chs = (j.data && j.data.chapters) || [];
  return chs.map(c => ({
    id: slug + ":" + c.chapter_index,
    name: c.title || ("Chapter " + c.chapter_index),
    url: __base_url + "/comic/" + slug + "/chapter/" + c.chapter_index,
    number: Number(c.chapter_index) || null,
    date_upload: null
  }));
}
function pages(url) {
  const m = String(url).match(/\/comic\/([^\/]+)\/chapter\/([^\/\?]+)/);
  if (!m) return [];
  const j = JSON.parse(__http_get_headers(API + "/chapter/pages_by_index?slug=" + encodeURIComponent(m[1]) + "&index=" + encodeURIComponent(m[2]), HDR, __base_url + "/"));
  const arr = (j.data && j.data.pages) || [];
  return arr.map((u, i) => ({index: i, image_url: u, referer: __base_url + "/", headers: {}}));
}
"""

OLYMPUS_JS = r"""
function mapManga(m) {
  return {
    id: String(m.slug || m.id),
    title: String(m.name || m.slug || ""),
    url: __base_url + "/series/comic-" + m.slug,
    cover_url: m.cover || null,
    author: null,
    description: m.summary || null,
    genres: Array.isArray(m.genres) ? m.genres.map(g => g.name || "").filter(Boolean) : [],
    status: (m.status && m.status.name) ? m.status.name : null
  };
}
function popular(page) {
  const j = JSON.parse(__http_get(__base_url + "/api/rankings?page=" + Math.max(1, page) + "&period=total_ranking", __base_url + "/"));
  return (j.data || []).map(mapManga);
}
function search(arg) {
  const q = encodeURIComponent(arg.query || "");
  const p = Math.max(1, arg.page || 1);
  const j = JSON.parse(__http_get(__base_url + "/api/series?page=" + p + "&type=comic&name=" + q, __base_url + "/"));
  const arr = (j.data && j.data.series && j.data.series.data) || (j.data && j.data.data) || [];
  return arr.map(mapManga);
}
function slugFrom(url) {
  const s = String(url).replace(/\/+$/, "").split("/").pop() || "";
  return s.replace(/^comic-/, "");
}
function details(url) {
  const slug = slugFrom(url);
  const j = JSON.parse(__http_get(__base_url + "/api/series/" + encodeURIComponent(slug) + "?type=comic", __base_url + "/"));
  return mapManga(j.data || {slug: slug, name: slug});
}
function chapters(url) {
  const slug = slugFrom(url);
  const j = JSON.parse(__http_get(__base_url + "/api/series/" + encodeURIComponent(slug) + "/chapters?page=1&direction=desc&type=comic", __base_url + "/"));
  return (j.data || []).map(c => ({
    id: String(c.id),
    name: "Capítulo " + c.name,
    url: __base_url + "/capitulo/" + c.id + "/comic-" + slug,
    number: parseFloat(c.name) || null,
    date_upload: null
  }));
}
function pages(url) {
  const html = __http_get(url, __base_url + "/");
  const re = /https:\/\/[^"'<>\s]+\/comics\/\d+\/\d+\/[^"'<>\s]+\.(?:webp|jpg|jpeg|png)/gi;
  const seen = {};
  const out = [];
  let m;
  while ((m = re.exec(html)) !== null) {
    if (!seen[m[0]]) {
      seen[m[0]] = true;
      out.push({index: out.length, image_url: m[0], referer: __base_url + "/", headers: {}});
    }
  }
  return out;
}
"""

D9COMICS_JS = r"""
function fetchAll() {
  const j = JSON.parse(__http_get(__base_url + "/api/comics", __base_url + "/"));
  return (j.comics || []).map(c => ({
    id: String(c.id || c.seoSlug),
    title: String(c.title || c.id),
    url: __base_url + (c.url.startsWith("/") ? c.url : "/" + c.url),
    cover_url: c.cover ? (__base_url + (c.cover.startsWith("/") ? c.cover : "/" + c.cover)) : null,
    author: Array.isArray(c.authors) ? c.authors.join(", ") : null,
    description: c.description || null,
    genres: [],
    status: null
  }));
}
function popular(page) {
  const all = fetchAll();
  const start = (Math.max(1, page) - 1) * 20;
  return all.slice(start, start + 20);
}
function search(arg) {
  const q = String(arg.query || "").toLowerCase().trim();
  const all = fetchAll();
  const hit = q ? all.filter(m => m.title.toLowerCase().indexOf(q) !== -1) : all;
  return hit.length ? hit : all.slice(0, 10);
}
function details(url) {
  const all = fetchAll();
  const hit = all.find(m => m.url === url);
  if (hit) return hit;
  return {id: url, title: url.split("/").pop(), url: url, cover_url: null, author: null, description: null, genres: [], status: null};
}
function chapters(url) {
  return [{id: url, name: "Chapter 1", url: url, number: 1, date_upload: null}];
}
function pages(url) {
  const html = __http_get(url, __base_url + "/");
  const m = html.match(/"pages"\s*:\s*(\[[^\]]+\])/);
  if (!m) return [];
  const arr = JSON.parse(m[1]);
  return arr.map((p, i) => ({
    index: i,
    image_url: p.startsWith("http") ? p : (__base_url + (p.startsWith("/") ? p : "/" + p)),
    referer: url,
    headers: {}
  }));
}
"""

E621_JS = r"""
const HDR = JSON.stringify({"User-Agent": "Kuroha/0.8 (Manga Reader)"});
function poolCover(pool) {
  const pid = (pool.post_ids && pool.post_ids.length) ? pool.post_ids[0] : null;
  if (!pid) return null;
  try {
    const p = JSON.parse(__http_get_headers(__base_url + "/posts/" + pid + ".json", HDR, __base_url + "/"));
    const post = p.post || p;
    return (post.preview && post.preview.url) || (post.sample && post.sample.url) || (post.file && post.file.url) || (post.files && post.files.original && post.files.original.url) || null;
  } catch (e) { return null; }
}
function mapPool(p, withCover) {
  return {
    id: String(p.id),
    title: String(p.name || ("Pool " + p.id)).replace(/_/g, " "),
    url: __base_url + "/pools/" + p.id,
    cover_url: withCover ? poolCover(p) : null,
    author: null,
    description: p.description || null,
    genres: [],
    status: null
  };
}
function popular(page) {
  const arr = JSON.parse(__http_get_headers(__base_url + "/pools.json?search[order]=post_count&limit=15&page=" + Math.max(1, page), HDR, __base_url + "/"));
  return arr.slice(0, 12).map((p, i) => mapPool(p, i < 3));
}
function search(arg) {
  const q = encodeURIComponent("*" + (arg.query || "") + "*");
  const arr = JSON.parse(__http_get_headers(__base_url + "/pools.json?search[name_matches]=" + q + "&limit=15&page=" + Math.max(1, arg.page || 1), HDR, __base_url + "/"));
  return arr.slice(0, 12).map((p, i) => mapPool(p, i < 2));
}
function details(url) {
  const id = String(url).replace(/\/+$/, "").split("/").pop();
  const p = JSON.parse(__http_get_headers(__base_url + "/pools/" + id + ".json", HDR, __base_url + "/"));
  return mapPool(p, true);
}
function chapters(url) {
  return [{id: url, name: "Pool", url: url, number: 1, date_upload: null}];
}
function pages(url) {
  const id = String(url).replace(/\/+$/, "").split("/").pop();
  const raw = JSON.parse(__http_get_headers(__base_url + "/posts.json?tags=pool:" + id + "&limit=100", HDR, __base_url + "/"));
  const posts = Array.isArray(raw) ? raw : (raw.posts || []);
  const out = [];
  for (let i = 0; i < posts.length; i++) {
    const p = posts[i];
    const u = (p.files && p.files.original && p.files.original.url) || (p.file && p.file.url) || (p.sample && p.sample.url);
    if (u && !/\.(webm|mp4|swf)$/i.test(u)) {
      out.push({index: out.length, image_url: u, referer: __base_url + "/", headers: {}});
    }
  }
  return out;
}
"""

NINEHENTAI_JS = r"""
const HDR = JSON.stringify({"Origin": "https://9hentai.so", "Referer": "https://9hentai.so/"});
function postBook(text, page) {
  const body = JSON.stringify({
    search: {
      text: text || "",
      page: Math.max(0, (page || 1) - 1),
      sort: 1,
      pages: {range: [0, 2000]},
      tag: {text: "", type: 1, tags: [], items: {included: [], excluded: []}}
    }
  });
  const j = JSON.parse(__http_post(__base_url + "/api/getBook", body, HDR, __base_url + "/"));
  return (j.results || []).map(b => {
    const srv = String(b.image_server || "").replace(/\/+$/, "");
    return {
      id: String(b.id),
      title: String(b.title || ("Book " + b.id)),
      url: __base_url + "/g/" + b.id + "/",
      cover_url: srv ? (srv + "/cover.jpg") : null,
      author: null,
      description: null,
      genres: Array.isArray(b.tags) ? b.tags.map(t => t.name || "").filter(Boolean) : [],
      status: null
    };
  });
}
function popular(page) { return postBook("", page); }
function search(arg) { return postBook(arg.query || "", arg.page || 1); }
function getById(url) {
  const m = String(url).match(/\/g\/(\d+)/);
  const id = m ? Number(m[1]) : 0;
  const j = JSON.parse(__http_post(__base_url + "/api/getBookByID", JSON.stringify({id: id}), HDR, __base_url + "/"));
  return j.results || {};
}
function details(url) {
  const b = getById(url);
  const srv = String(b.image_server || "").replace(/\/+$/, "");
  return {
    id: String(b.id || url),
    title: String(b.title || url),
    url: url,
    cover_url: srv ? (srv + "/cover.jpg") : null,
    author: null,
    description: null,
    genres: Array.isArray(b.tags) ? b.tags.map(t => t.name || "").filter(Boolean) : [],
    status: null
  };
}
function chapters(url) {
  return [{id: url, name: "Chapter 1", url: url, number: 1, date_upload: null}];
}
function pages(url) {
  const b = getById(url);
  const srv = String(b.image_server || "").replace(/\/+$/, "");
  const total = Number(b.total_page || 0);
  const out = [];
  for (let i = 1; i <= total; i++) {
    out.push({index: i - 1, image_url: srv + "/" + i + ".jpg", referer: __base_url + "/", headers: {}});
  }
  return out;
}
"""

MANGAMELON_JS = r"""
const API = "https://api.mangamelon.com";
function api(path, payload) {
  const form = JSON.stringify({data: JSON.stringify(payload), sessionid: ""});
  return JSON.parse(__http_post_form(API + "/" + path, form, null, __base_url + "/"));
}
function mapManga(m) {
  return {
    id: String(m.id),
    title: String(m.title || m.id),
    url: __base_url + "/manga/" + m.id,
    cover_url: m.cover || null,
    author: Array.isArray(m.authors) ? m.authors.join(", ") : null,
    description: m.desc || null,
    genres: Array.isArray(m.genres) ? m.genres : [],
    status: m.complete ? "Completed" : "Ongoing"
  };
}
function popular(page) {
  const skip = (Math.max(1, page) - 1) * 20;
  const j = api("api/manga/list", {sort: "popular", limit: 20, skip: skip});
  return (j.list || []).map(mapManga);
}
function search(arg) {
  const skip = (Math.max(1, arg.page || 1) - 1) * 20;
  const j = api("api/manga/list", {sort: "popular", text: arg.query || "", limit: 20, skip: skip});
  return (j.list || []).map(mapManga);
}
function idFrom(url) {
  return String(url).replace(/\/+$/, "").split("/").pop();
}
function details(url) {
  const j = api("api/manga/get", {target: idFrom(url)});
  return mapManga(j.manga || {id: idFrom(url), title: idFrom(url)});
}
function chapters(url) {
  const mid = idFrom(url);
  const j = api("api/chapter/list", {target: mid, limit: 200, skip: 0});
  return (j.chapters || []).map(c => ({
    id: String(c.id),
    name: String(c.title || ("Chapter " + c.seq)),
    url: __base_url + "/chapter/" + mid + "/" + c.id,
    number: c.seq ? Number(c.seq) / 100.0 : null,
    date_upload: null
  }));
}
function pages(url) {
  const cid = idFrom(url);
  const j = api("api/chapter/get", {target: cid});
  const pgs = (j.chapter && j.chapter.pages) || [];
  return pgs.map((p, i) => ({index: i, image_url: p.url, referer: __base_url + "/", headers: {}}));
}
"""

SOURCES = [
    {
        "id": "ky_comicland_org_en",
        "name": "ComicLand",
        "lang": "en",
        "base_url": "https://comicland.org",
        "nsfw": True,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": COMICLAND_JS.strip(),
    },
    {
        "id": "ky_olympusxyz_com_es",
        "name": "Olympus Scanlation",
        "lang": "es",
        "base_url": "https://olympusxyz.com",
        "nsfw": False,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": OLYMPUS_JS.strip(),
    },
    {
        "id": "ky_d9comics_com_en",
        "name": "D9 Comics",
        "lang": "en",
        "base_url": "https://d9comics.com",
        "nsfw": False,
        "requires_webview": False,
        "headers": {"Referer": "https://d9comics.com/"},
        "tier": "tier3_quick_js",
        "script": D9COMICS_JS.strip(),
    },
    {
        "id": "ky_e621_net_all",
        "name": "e621",
        "lang": "all",
        "base_url": "https://e621.net",
        "nsfw": True,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": E621_JS.strip(),
    },
    {
        "id": "ky_9hentai_so_en",
        "name": "NineHentai",
        "lang": "en",
        "base_url": "https://9hentai.so",
        "nsfw": True,
        "requires_webview": False,
        "headers": {"Referer": "https://9hentai.so/"},
        "tier": "tier3_quick_js",
        "script": NINEHENTAI_JS.strip(),
    },
    {
        "id": "ky_mangamelon_com_en",
        "name": "MangaMelon",
        "lang": "en",
        "base_url": "https://mangamelon.com",
        "nsfw": False,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": MANGAMELON_JS.strip(),
    },
]

json.dump(SOURCES, open("/tmp/w3_qjs_raw.json", "w"), indent=2)
key = json.load(open(KEY_PATH))["secret_key_b64"]
subprocess.run([SIGNER, "sign", "--catalog", "/tmp/w3_qjs_raw.json", "--secret-key", key, "--out", "/tmp/w3_qjs_signed.json"], check=True)
print("Signed", len(SOURCES), "Tier 3 QuickJS sources")
