#!/usr/bin/env python3
"""Classify all sources in catalog/sources_verified_working.json into
content_rating: 'sfw' | 'mixed' | 'nsfw', and normalize the boolean `nsfw` flag.
"""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse

NSFW_ENGINES = {
    "ahri_gallery",
    "gallery_adults",
    "hentai3",
    "hentai_hand",
    "hentai_run",
    "hotcomics",
    "kemono",
    "manga18",
    "manhwa18_net",
    "my_reading_manga",
    "porn_pics",
    "sex_komix2",
    "simply_hentai",
}

MIXED_ENGINES = {
    "atsumaru",
    "batoto",
    "comix",
    "fm_reader",
    "grouple",
    "manga_ball",
    "manga_box",
    "manga_dex_api",
    "manga_fire",
    "manga_hub",
    "manga_pill",
    "mangatown",
    "mc_cms",
    "mmrcms",
    "niadd",
    "raw_spa",
    "toomics",
    "webcomics",
    "wp_comics",
}

# Unambiguous NSFW substrings (matched case-insensitively against id, name, host)
NSFW_SUBSTRINGS = [
    "porn", "hentai", "xxx", "nsfw", "doujin", "fap", "lewd", "milf",
    "boob", "tits", "slut", "whore", "yaoi", "yiff", "hanime", "rule34",
    "r34", "e621", "nhentai", "hitomi", "tsumino", "fakku", "pururin",
    "luscious", "imhentai", "asmhentai", "manhwa18", "manga18", "comics18",
    "comic18", "toon18", "webtoon18", "raw18", "komik18", "18comic",
    "hiperdex", "kemono", "coomer", "exhentai", "e-hentai", "ehentai",
    "ahrigallery", "myreadingmanga", "8muses", "eightmuses", "incest",
    "smut", "dewasa", "erotic", "erocomic", "eromanga", "erodoujin",
    "sexkomix", "sexcomic", "adultcomic", "adultcomix", "freeadult",
    "onlyfans", "pornhwa", "manhwax", "omegascans", "yaoiflix", "yaoiscan",
    "yaoimanga", "yaoime", "18plus", "plus18", "18+", "r-18", "h-manga",
    "hcomic", "h-comic", "hdoujin", "h-doujin", "ecchi", "rokuhentai",
    "ninehentai", "9hentai", "3hentai", "simplyhentai", "simply-hentai",
    "tmohentai", "chochox", "multporn", "allporn", "cartoonporn", "hdporn",
    "manytoon", "toongod", "manhwaden", "manhwa68", "manhwaclub",
    "webtoonxyz", "nekopoi", "jmcomic", "wnacg", "ehviewer", "picacg",
    "hbrowse", "uncensored", "netorare", "ahegao", "oppai", "paizuri",
    "futanari", "bdsm", "fetish", "savita", "velamma", "kamababa",
    "antarvasna", "sexstory", "komikdewasa", "doujin69", "doujinku",
    "doujinmoon", "doujinshell", "doujinx", "doujinza", "doujindesu",
    "hentaiclap", "hentaienvy", "hentaiera", "hentaidad", "hentaideck",
    "hentaidesi", "hentaifox", "hentainexus", "hentairead", "hentai2read",
    "hentai20", "hentai4free", "hentaizap", "hentairox", "hentaihand",
    "hentaivn", "lxhentai", "sayhentai", "hentaicube", "hentaiz", "hentaivl",
    "brasilhentai", "arhentai", "bryaoi", "cafecomyaoi", "blackparadiseyaoi",
    "apenasmaisumyaoi", "hentai-origines", "hentai-scantrad", "hentaidatia",
    "hentaicomics", "doudoudoujin", "secretscans", "secretclass",
    "adultwebtoon", "nude", "playboy", "penthouse", "hustler", "xcomic",
    "hotcomics", "horny", "erotica", "sexy", "brazzers", "xvideos",
    "chaturbate", "manhwasmut", "hentaiwebtoon", "pornhub", "xnxx",
    "xhamster", "spankbang", "redtube", "youporn", "tube8",
    "honeytoon", "hentara", "ilikecomix", "gedecomix", "hotcabaret",
]

# Word-boundary NSFW tokens (checked on tokenized id/name/host)
NSFW_WORD_RE = re.compile(
    r"(?:^|[^a-z0-9])(sex|adult|adults|ero|18|r18|69|bara|furry|jav|ntr|taboo|cuckold|bondage|babe|babes|cock|dick|pussy|fuck|bitch|boobs|nudes)(?:$|[^a-z0-9])",
    re.I,
)

# Exact hosts that are NSFW even if name doesn't scream it
NSFW_HOSTS = {
    "toonily.com",
    "www.toonily.com",
    "hiperdex.com",
    "hiperdex.net",
    "hiperdex.top",
    "manytoon.com",
    "manytoon.me",
    "manytoon.club",
    "toongod.org",
    "toongod.com",
    "toongod.cc",
    "webtoon.xyz",
    "www.webtoon.xyz",
    "manhwa18.com",
    "manhwa18.net",
    "manhwa18.cc",
    "manhwa18.org",
    "manhwa18.app",
    "manhwaden.com",
    "manhwa68.com",
    "manhwaclub.net",
    "manhwahentai.me",
    "manhwahentai.to",
    "manhwas.men",
    "manhwasmut.com",
    "omegascans.org",
    "manhwax.top",
    "manhwax.com",
    "manhwax.org",
    "manhwaland.pro",
    "manhwaland.mom",
    "manhwaland.in",
    "komikdewasa.id",
    "sektedoujin.cc",
    "doujindesu.tv",
    "doujindesu.xxx",
    "nhentai.net",
    "nhentai.to",
    "nhentai.xxx",
    "nhentai.com",
    "hitomi.la",
    "e-hentai.org",
    "exhentai.org",
    "imhentai.xxx",
    "asmhentai.com",
    "hentaifox.com",
    "hentai2read.com",
    "hentairead.com",
    "hentainexus.com",
    "simply-hentai.com",
    "rokuhentai.com",
    "9hentai.to",
    "3hentai.net",
    "tsumino.com",
    "pururin.to",
    "luscious.net",
    "fakku.net",
    "8muses.com",
    "8muses.xxx",
    "allporncomic.com",
    "allporncomic.io",
    "allporncomics.co",
    "multporn.net",
    "hdporncomics.com",
    "milftoon.xxx",
    "kingcomix.com",
    "vercomicsporno.com",
    "chochox.com",
    "myreadingmanga.info",
    "yaoiflix.nl",
    "yaoiscan.com",
    "hanimeone.me",
    "kemono.su",
    "kemono.party",
    "coomer.su",
    "coomer.party",
    "e621.net",
    "rule34.xxx",
    "gelbooru.com",
    "danbooru.donmai.us",
}

# Known Mixed aggregators / multi-genre platforms (host both SFW and adult/smut/ecchi)
MIXED_KEYWORDS = [
    "mangadex", "batoto", "xbato", "zbato", "mangatoto", "mangapark",
    "mangafire", "comick", "mangabuddy", "mangakakalot", "manganato",
    "manganelo", "natomanga", "nelomanga", "mangasee", "mangalife",
    "weebcentral", "mangaowl", "mangahere", "mangafox", "fanfox",
    "mangareader", "mangatown", "mangahub", "vymanga", "vyvymanga",
    "kunmanga", "harimanga", "toonily.net", "manhwaclan", "manhwatop",
    "manhuaus", "manhuaplus", "zinmanga", "coffeemanga", "aquamanga",
    "kissmanga", "kaliscan", "likemanga", "1stkissmanga", "s2manga",
    "mangatx", "mangaclash", "mangagreat", "mangakik", "mangabob",
    "readm", "readmng", "readmanga", "mangalib", "remanga", "desu.me",
    "senkuro", "mangapoisk", "mangachan", "mintmanga", "selfmanga",
    "tmofans", "zonatmo", "lectortmo", "inmanga", "tumangaonline",
    "mangadogs", "mangago", "mangakomi", "manhuafast", "manhuahot",
    "manhuascan", "manhwabtt", "manhwafreak", "manhwalike", "manhwamanhua",
    "manhwaread", "manhwaus", "manhwaz", "lilymanga", "dynasty-scans",
    "dynastyscans", "komikcast", "komiku", "komikindo", "komikstation",
    "kiryuu", "westmanga", "shinigami", "bacakomik", "mgkomik",
    "nettruyen", "truyenqq", "blogtruyen", "cmanga", "nhattruyen",
    "baotangtruyen", "toptruyen", "rawkuma", "klmanga", "klz9",
    "rawdevart", "weloma", "welovemanga", "nicomanga", "lovehug",
    "lhscan", "senmanga", "manga1000", "manga1001", "jmanga",
    "mangagun", "mangazuki", "mangaraw", "manga-raw", "newtoki",
    "manatoki", "booktoki", "mangasail", "mangapanda", "mangahost",
    "mangalivre", "unionmangas", "lermanga", "slimeread", "mangaonline",
    "mangayabu", "mangaschan", "scan-vf", "japscan", "lelscan",
    "sushiscan", "anime-sama", "mangascantrad", "mangakawaii",
    "mangas-origines", "bentomanga", "mangaworld", "mangadenizi",
    "serimanga", "manga-tr", "lekmanga", "azoramoon", "azoramanga",
    "gmanga", "mangaswat", "olympusbiblioteca", "mangakatana",
    "mangafreak", "mangabat", "mangairo", "mangajar", "mangaread",
    "mangarock", "mangasushi", "mangatigre", "mangastic", "manhuabox",
    "manhuadb", "manhuaes", "manhuagold", "manhuagui", "manhuapro",
    "manhuarock", "manhwa365", "manhwabuddy", "manhwacrazy", "manhwafox",
    "manhwafull", "manhwahub", "manhwaindo", "manhwalist", "manhwanew",
    "manhwaonline", "manhwaplus", "manhwaraw", "manhwascan", "manhwaworld",
    "toomics", "lezhin", "toptoon", "bomtoon", "tappytoon", "pocketcomics",
    "bilibilicomics", "copymanga", "colamanga", "baozimh", "dm5", "dmzj",
    "manhuaren", "kanman", "mkzhan", "gufengmh", "mangapill", "niadd",
    "mangaball", "mangamillion", "comix.to", "atsumaru", "bato.to",
    "mto.to", "dto.to", "fto.to", "wto.to", "dokiraw",
]

# Official SFW publishers that must stay SFW even if something looks ambiguous
FORCE_SFW_ENGINES = {
    "manga_plus",
    "manga_plus_creators",
    "webtoons",
    "tapas",
    "toonsutra",
    "league_of_legends",
    "db_multiverse",
    "giga_viewer",
    "comici_viewer",
    "comico_moe",
    "toon_space",
    "asura_scans",
    "tcb_scans",
    "guya",
}


def classify(src: dict) -> str:
    engine = (src.get("engine") or "").strip().lower()
    sid = (src.get("id") or "").strip().lower()
    name = (src.get("name") or "").strip().lower()
    base_url = (src.get("base_url") or "").strip().lower()
    host = (urlparse(base_url).hostname or "").lower()
    if host.startswith("www."):
        host_no_www = host[4:]
    else:
        host_no_www = host

    # 1. Explicit SFW official publishers
    if engine in FORCE_SFW_ENGINES:
        return "sfw"

    # 2. Dedicated NSFW engines
    if engine in NSFW_ENGINES:
        return "nsfw"

    # 3. Exact NSFW hosts
    if host in NSFW_HOSTS or host_no_www in NSFW_HOSTS:
        return "nsfw"

    # 4. NSFW substrings & word-boundary patterns
    combined = f"{sid} {name} {host_no_www}"
    for kw in NSFW_SUBSTRINGS:
        if kw in combined:
            return "nsfw"
    if NSFW_WORD_RE.search(combined):
        return "nsfw"

    # 5. Known Mixed engines or Mixed aggregators
    if engine in MIXED_ENGINES:
        return "mixed"
    for kw in MIXED_KEYWORDS:
        if kw in host_no_www or kw in sid or kw in name:
            return "mixed"

    # 6. Respect existing nsfw=True flag for anything not already matched as mixed/sfw
    if src.get("nsfw") is True:
        return "nsfw"

    return "sfw"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--catalog",
        default="/home/hussain/Projects/kuroha-source/catalog/sources_verified_working.json",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    path = Path(args.catalog)
    data = json.loads(path.read_text(encoding="utf-8"))

    counts = {"sfw": 0, "mixed": 0, "nsfw": 0}
    newly_nsfw = []
    newly_mixed = []
    was_nsfw_now_mixed = []

    for src in data:
        rating = classify(src)
        counts[rating] += 1
        old_nsfw = bool(src.get("nsfw"))
        if rating == "nsfw" and not old_nsfw:
            newly_nsfw.append((src.get("id"), src.get("name"), src.get("base_url"), src.get("engine")))
        elif rating == "mixed":
            if old_nsfw:
                was_nsfw_now_mixed.append((src.get("id"), src.get("name"), src.get("base_url")))
            else:
                newly_mixed.append((src.get("id"), src.get("name"), src.get("base_url")))

        if not args.dry_run:
            src["content_rating"] = rating
            src["nsfw"] = (rating == "nsfw")

    print(f"Total sources: {len(data)}")
    print(f"Classification counts: {counts}")
    print(f"Newly marked NSFW (previously nsfw=False): {len(newly_nsfw)}")
    for row in newly_nsfw[:25]:
        print("  +NSFW:", row)
    print(f"Moved from nsfw=True -> mixed: {len(was_nsfw_now_mixed)}")
    for row in was_nsfw_now_mixed[:15]:
        print("  ~MIXED:", row)
    print(f"Marked mixed (previously nsfw=False): {len(newly_mixed)}")
    for row in newly_mixed[:15]:
        print("  +MIXED:", row)

    if not args.dry_run:
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote updated catalog to {path}")


if __name__ == "__main__":
    main()
