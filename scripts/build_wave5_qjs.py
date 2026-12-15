#!/usr/bin/env python3
import json, subprocess

KEY_PATH = "/home/hussain/Projects/kuroha-source/catalog/repo.key.json"
SIGNER = "/home/hussain/Projects/kuroha-source/target/release/kuroha-sources-cli"

WNACG_JS = r"""
function parseList(html) {
  const out = [];
  const seen = {};
  const re = /<div class="pic_box[^"]*"[\s\S]*?<a[^>]+href="(\/photos-index-aid-(\d+)\.html)"[^>]*title="([^"]*)"[\s\S]*?<img[^>]+src="([^"]+)"/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    const id = m[2];
    if (seen[id]) continue;
    seen[id] = true;
    let img = m[4];
    if (img.startsWith("//")) img = "https:" + img;
    else if (img.startsWith("/")) img = __base_url + img;
    out.push({
      id: id,
      title: m[3].replace(/<[^>]+>/g, "").trim(),
      url: __base_url + m[1],
      cover_url: img,
      author: null,
      description: null,
      genres: [],
      status: null
    });
  }
  return out;
}
function popular(page) {
  const p = Math.max(1, page || 1);
  return parseList(__http_get(__base_url + "/albums-index-page-" + p + ".html", __base_url + "/"));
}
function search(arg) {
  const q = encodeURIComponent(arg.query || "");
  const p = Math.max(1, arg.page || 1);
  return parseList(__http_get(__base_url + "/search/index.php?q=" + q + "&m=&syn=yes&f=_all&s=create_time_DESC&p=" + p, __base_url + "/"));
}
function details(url) {
  const html = __http_get(url, __base_url + "/");
  const tm = html.match(/<h2[^>]*>([\s\S]*?)<\/h2>/i);
  const cm = html.match(/class="asTBcell uwthumb"[\s\S]*?<img[^>]+src="([^"]+)"/i);
  let cov = cm ? cm[1] : null;
  if (cov && cov.startsWith("//")) cov = "https:" + cov;
  else if (cov && cov.startsWith("/")) cov = __base_url + cov;
  const dm = html.match(/<p[^>]*>([\s\S]*?)<\/p>/i);
  const idm = url.match(/aid-(\d+)/);
  return {
    id: idm ? idm[1] : url,
    title: tm ? tm[1].replace(/<[^>]+>/g, "").trim() : url,
    url: url,
    cover_url: cov,
    author: null,
    description: dm ? dm[1].replace(/<[^>]+>/g, "").trim() : null,
    genres: [],
    status: "Completed"
  };
}
function chapters(url) {
  const idm = url.match(/aid-(\d+)/);
  const id = idm ? idm[1] : url;
  return [{id: id, name: "Gallery", url: __base_url + "/photos-gallery-aid-" + id + ".html", number: 1, date_upload: null}];
}
function pages(url) {
  const txt = __http_get(url, __base_url + "/");
  const out = [];
  const re = /"(\/\/[^"\\]+\.(?:webp|jpg|jpeg|png)[^"\\]*)"/gi;
  let m;
  while ((m = re.exec(txt)) !== null) {
    const u = "https:" + m[1].replace(/\\\//g, "/");
    if (u.indexOf("shoucang") !== -1) continue;
    out.push({index: out.length, image_url: u, referer: __base_url + "/", headers: {}});
  }
  return out;
}
"""

SOURCES = [
    {
        "id": "ky_wnacg_zh",
        "name": "WNACG",
        "lang": "zh",
        "base_url": "https://www.wn01.cfd",
        "nsfw": True,
        "requires_webview": False,
        "tier": "tier3_quick_js",
        "script": WNACG_JS.strip(),
    },
]

json.dump(SOURCES, open("/tmp/w5_qjs_raw.json", "w"), indent=2)
key = json.load(open(KEY_PATH))["secret_key_b64"]
subprocess.run([SIGNER, "sign", "--catalog", "/tmp/w5_qjs_raw.json", "--secret-key", key, "--out", "/tmp/w5_qjs_signed.json"], check=True)
print("Signed Wave 5 QJS")
