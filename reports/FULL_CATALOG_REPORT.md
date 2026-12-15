# Kuroha Source — Full Verified Catalog Report

## 1. Executive Summary
- **Repository:** `/home/hussain/Projects/kuroha-source` (Pure Rust + Embedded QuickJS `rquickjs` + `rquest` `Emulation::Chrome131`, zero JVM/Kotlin/Electron)
- **Signed Catalog:** `catalog/index.json` (`VALID Ed25519 signature! version=1, sources=2404`)
- **Cargo Test Status:** `cargo test --quiet` -> `1 passed; 0 failed`
- **Brand-Level Coverage (1 extension = 1 source):**
  - **Keiyoushi Sources Covered:** **1,426 / 1,724 (82.7%)**
  - **Live Public Sources Covered (excl. 55 dead & 9 local/self-hosted):** **1,426 / 1,660 (85.9%)**
  - **Top-500 Popular Manga/Manhwa/Webtoon Sources:** **446 / 500 (89.2%)**
- **Distinct Verified Domains:** **1608**
- **Distinct Brand Names in Catalog:** **1661**
- **Total Verified Config Entries:** **2404**

## 2. Breakdown by Parser Tier
| Tier | Config Count | Share |
| :--- | ---: | ---: |
| `Tier1Cms` | 1418 | 59.0% |
| `Tier2Declarative` | 499 | 20.8% |
| `Tier3QuickJs` | 487 | 20.3% |

## 3. Breakdown by Engine (Top 30)
| Engine | Config Count |
| :--- | ---: |
| `Declarative` | 499 |
| `QuickJS` | 487 |
| `madara` | 369 |
| `manga_themesia` | 191 |
| `manga_million` | 108 |
| `gallery_adults` | 59 |
| `manga_dex_api` | 58 |
| `hentai_hand` | 53 |
| `zeist_manga` | 47 |
| `global_comix` | 37 |
| `db_multiverse` | 32 |
| `comici_viewer` | 29 |
| `hentai3` | 28 |
| `manga_ball` | 28 |
| `nami_comi` | 27 |
| `wp_comics` | 20 |
| `giga_viewer` | 19 |
| `league_of_legends` | 16 |
| `one_manga` | 16 |
| `comico_moe` | 14 |
| `keyoapp` | 13 |
| `comic_fury` | 13 |
| `my_reading_manga` | 13 |
| `toon_space` | 13 |
| `toonsutra` | 12 |
| `manga_hub` | 11 |
| `simply_hentai` | 10 |
| `pizza_reader` | 9 |
| `manga_plus` | 9 |
| `manga_catalog` | 9 |

## 4. Breakdown by Language (Top 25)
| Language | Config Count |
| :--- | ---: |
| `en` | 581 |
| `es` | 175 |
| `ja` | 172 |
| `id` | 134 |
| `all` | 118 |
| `tr` | 115 |
| `fr` | 112 |
| `pt` | 98 |
| `pt-BR` | 97 |
| `vi` | 94 |
| `ar` | 87 |
| `th` | 77 |
| `zh` | 48 |
| `ru` | 46 |
| `it` | 37 |
| `de` | 34 |
| `ko` | 34 |
| `uk` | 17 |
| `pl` | 13 |
| `cs` | 11 |
| `bg` | 10 |
| `hu` | 10 |
| `hi` | 10 |
| `el` | 9 |
| `zh-Hant` | 9 |

## 5. Uncovered Keiyoushi Sources (298 / 1,724)
| Status | Count | Reason |
| :--- | ---: | :--- |
| Live HTTP `200` (custom parser needed) | 207 | Online and unblocked, but require per-site Tier 3 QuickJS scripts for custom APIs/GraphQL/SPA layouts. |
| Dead / unreachable | 55 | Offline or broken upstream (`37` timeouts/DNS failures, `13` `404`, `2` `525`, `1` `502`, `1` `521`, `1` `500`). |
| DRM / descrambling / WebView-only | 18 | Require image decryption, tile descrambling, or `runWebView` JS interception (e.g., `MangaGo` `pages()`, `AllManga`, `Manga UP!`, `INKR`, `Lunar Manga`, `AchyManga`). |
| Local / self-hosted / customizable | 9 | Not public sites (`Komga`, `Jellyfin`, `LANraragi`, `Network Share`, `Mango`, `FoolSlide Customizable`, `Bakkin Self-hosted`, etc.). |
| Cloudflare / `403`-blocked | 9 | Return HTTP `403`/`103` and require Cloudflare/Turnstile clearance. |

## 6. Complete Catalog Inventory (2404 Verified Entries Across 1661 Brand Names)
| # | Brand / Name | Languages | Tier / Engine | Sample Base URL | Config ID(s) |
| ---: | :--- | :--- | :--- | :--- | :--- |
| 1 | 108Read | th | `manga_themesia` | https://www.108read.com | `ky_108read_com_th` |
| 2 | 1668Manga | th | `manga_themesia` | https://1668manga.com | `mh_1668manga_com_th` |
| 3 | 177Manhua | zh | `QuickJS` | https://www.177pica.com | `mh_yiqiqimanhua_zh` |
| 4 | 18 Porn Comic | en | `manga18` | https://18porncomic.com | `mh_18porncomic_com_en` |
| 5 | 18漫画 | zh | `Declarative` | https://18mh.org | `ky_18mh_org_zh` |
| 6 | 1Manga.co | en | `manga_hub` | https://1manga.co | `mh_1manga_co_en` |
| 7 | 3Asq | ar | `madara` | https://3asq.org | `ny_3asq_org_ar` |
| 8 | 3Hentai | all, ar, bg, ceb, cs (+23) | `hentai3` | https://3hentai.net | `mh_3hentai_net_all` (+27) |
| 9 | 3XYaoi | pt | `madara` | https://3xyaoi.com | `ny_3xyaoi_com_pt` |
| 10 | 4KHD | all | `QuickJS` | https://www.4khd.com | `mh_fourkhd_all` |
| 11 | 4PornComic | en | `QuickJS` | https://4porncomic.com | `ky_4porncomic_com_en` |
| 12 | 8Muses (unoriginal) | en | `QuickJS` | https://8muses.xxx | `mh_eightmusesxxx_en` |
| 13 | 90漫画网 | zh | `sin_mh` | https://www.90mh.cc | `ky_90mh_cc_zh` |
| 14 | Aarlas | id | `zeist_manga` | https://www.arlas.online | `ky_arlas_online_id` |
| 15 | Acervo Hentai | pt | `madara` | https://acervohentai.com | `mh_acervohentai_com_pt` |
| 16 | AComics | ru | `QuickJS` | https://acomics.ru | `ky_acomics_ru` |
| 17 | Aedex | es | `Declarative` | https://aedexnox.com | `ky_aedex_es` |
| 18 | AeroToon | tr | `QuickJS` | https://aerotoon.vercel.app | `ky_aerotoon_vercel_app_tr` |
| 19 | AesirScans | tr | `zeist_manga` | https://www.aesirscans.site | `ky_aesirscans_site_tr` |
| 20 | Aethon Webcomics | en | `Declarative` | https://aethonwebcomics.com | `ky_aethonwebcomics_com_en` |
| 21 | Afrodit Scans | tr | `Declarative` | https://afroditscans.com | `mh_afroditscans_com_tr` |
| 22 | AfterToon | tr | `QuickJS` | https://aftertoon.com | `ky_aftertoon_com_tr` |
| 23 | Ailura Scans | tr | `duck_scans` | https://ailurascans.com | `ky_ailurascans_com_tr` |
| 24 | Airibox | all | `QuickJS` | https://airibox.top | `mh_airibox_top_all` |
| 25 | AKAYA | es | `Declarative` | https://akaya.io | `mh_akaya_io_es` |
| 26 | Akaza Scans | en | `manga_themesia` | https://akazascans.org | `mh_akazascans_org_en` |
| 27 | Akuma | en | `Declarative` | https://akuma.moe | `ky_akuma_moe_en` |
| 28 | Alkhariqun | ar | `QuickJS` | https://skrolls.alkhariqun.com | `ky_skrolls_alkhariqun_com_ar` |
| 29 | AllHentai | ru | `grouple` | https://20.allhen.online | `ky_20_allhen_online_ru` |
| 30 | AllPornComic | en | `madara` | https://allporncomic.com | `mh_allporncomic_com_en` |
| 31 | AllPornComic.io | en | `madara` | https://allporncomic.io | `mh_allporncomic_io_en` |
| 32 | AllPornComics.co | all | `madara` | https://allporncomics.co | `mh_allporncomics_co_all` |
| 33 | AloneScanlator | pt | `madara` | https://alonescanlator.com.br | `ny_alonescanlator_com_br_pt` |
| 34 | Alpha Manga | en | `Declarative` | https://www.alpha-manga.com | `ky_alpha_manga_com_en` |
| 35 | Alphapolis | ja | `Declarative` | https://www.alphapolis.co.jp | `ky_alphapolis_co_jp_ja` |
| 36 | AlterkaiScans | id | `manga_themesia` | https://alterkaiscans.my.id | `ny_alterkaiscans_my_id_id` |
| 37 | Amanga Planet | tr | `manga_themesia` | https://www.amangaplanet.com.tr | `mh_amangaplanet_com_tr_tr` |
| 38 | Ameba Manga | ja | `Declarative` | https://dokusho-ojikan.jp | `ky_dokusho_ojikan_jp_ja` |
| 39 | Amuy | pt, pt-BR | `madara` | https://apenasmaisumyaoi.com | `ky_apenasmaisumyaoi_com_pt` (+1) |
| 40 | Anikiga | tr | `madara` | https://anikiga.com | `mh_anikiga_com_tr` |
| 41 | AnimeSama | fr | `Declarative` | https://anime-sama.to | `ky_anime_sama_to_fr` |
| 42 | AnimeShinigami | it | `madara` | https://www.animeshinigami.com | `ky_animeshinigami_com_it` |
| 43 | AnimeXNovel | pt | `zeist_manga` | https://www.animexnovel.com | `ny_www_animexnovel_com_pt` |
| 44 | Aniverse | fr | `Declarative` | https://aniverse.fr | `ky_aniverse_fr_fr` |
| 45 | Anyone Manga | ar | `madara` | https://anyonemanga.com | `mh_anyonemanga_com_ar` |
| 46 | AnzManga | es | `mmrcms` | https://www.anzmanga25.com | `mh_anzmanga25_com_es` |
| 47 | AnzMangasHd | es | `mmrcms` | https://www.anzmangashd.com | `kt_anzmangashd_com_es` |
| 48 | AP Comics | en | `QuickJS` | https://apcomics.org | `mh_apcomics_org_en` |
| 49 | Apenas Uma Fã | pt, pt-BR | `zeist_manga` | https://apenasuma-fa.blogspot.com | `ky_apenasuma_fa_blogspot_com_pt` (+1) |
| 50 | Apenasmaisum Yaoi | pt | `madara` | https://apenasmaisumyaoi.com | `ny_apenasmaisumyaoi_com_pt` |
| 51 | APKOMIK | id | `manga_themesia` | https://01.apkomik.com | `mh_01_apkomik_com_id` |
| 52 | ApollComics | es | `QuickJS` | https://apollcomics.es | `mh_apollcomics_es_es` |
| 53 | Aqua Manga | en | `madara` | https://aquamanga.io | `mh_aquamanga_io_en` |
| 54 | Arab Toons | ar | `QuickJS` | https://arabtoons.net | `mh_arabtoons_ar` |
| 55 | ArabManhwa | ar | `QuickJS` | https://arabmanhwa.com | `mh_arabmanhwa_com_ar` |
| 56 | Arabs Hentai | ar | `madara` | https://arabshentai.com | `ny_arabshentai_com_ar` |
| 57 | Arabtaku | ar | `manga_themesia` | https://arabtaku.com | `mh_arabtaku_com_ar` |
| 58 | AralosBD | fr | `QuickJS` | https://aralosbd.fr | `mh_aralosbd_fr_fr` |
| 59 | ArAreaScans | ar | `manga_themesia` | https://ar.kenmanga.com | `ny_ar_kenmanga_com_ar` (+1) |
| 60 | ArazNovel | tr | `QuickJS, madara` | https://araznovel.com | `mh_araznovel_tr` (+1) |
| 61 | ArbxComix | ar | `madara` | https://arbxcomix.com | `mh_arbxcomix_com_ar` |
| 62 | Arc-Relight | en | `Declarative` | https://arc-relight.com | `mh_arc_relight_com_en` |
| 63 | Arcura Fansub | tr | `manga_themesia` | https://arcurafansub.com | `mh_arcurafansub_com_tr` |
| 64 | ArcuraFansub | tr | `manga_themesia` | https://arcurafansub.com | `ny_arcurafansub_com_tr` |
| 65 | Area Komik | id | `QuickJS` | https://areakomik.com | `mh_areakomik_com_id` |
| 66 | Arena Scans | en | `manga_themesia` | https://arenascan.com | `mh_arenascan_com_en` |
| 67 | Arenascans | en | `manga_themesia` | https://arenascan.com | `ny_arenascan_com_en` |
| 68 | Argos Comics | pt | `Declarative` | https://aniargos.com | `ky_argos_comics_pt` |
| 69 | Argos Scan | pt-BR | `Declarative` | https://argoscomics.online | `ky_argoscomics_online_pt_br` |
| 70 | AriaToon | ar | `QuickJS` | https://ariatoon.com | `mh_ariatoon_ar` |
| 71 | Ariverse | vi | `Declarative` | https://arigl.xyz | `ky_arigl_xyz_vi` |
| 72 | Arknights Comics | en | `QuickJS` | https://arknights.global | `mh_arknightscomics_global_en` |
| 73 | Art Lapsa | en | `keyoapp` | https://artlapsa.com | `mh_artlapsa_com_en` |
| 74 | Arthur Scan | pt-BR | `madara` | https://arthurscan.xyz | `mh_arthurscan_xyz_pt_` |
| 75 | ArthurScan | pt | `madara` | https://arthurscan.xyz | `ny_arthurscan_xyz_pt` |
| 76 | Arven Scans | en | `Declarative` | https://arventoons.com | `mh_arventoons_com_en` |
| 77 | AryaScans | en | `madara` | https://aryascans.com | `ny_aryascans_com_en` |
| 78 | Asacomi | ja | `comici_viewer` | https://asacomi.jp | `mh_asacomi_jp_ja` |
| 79 | Asia Lotus | es | `manga_themesia` | https://asialotuss.com | `mh_asialotuss_com_es` |
| 80 | AsiaLotuss | es | `manga_themesia` | https://asialotuss.com | `ny_asialotuss_com_es` |
| 81 | AsmHentai | all, en, ja, zh | `gallery_adults` | https://asmhentai.com | `mh_asmhentai_com_all` (+3) |
| 82 | Asmodeus Scans | en | `keyoapp` | https://asmotoon.com | `mh_asmotoon_com_en` |
| 83 | Assorted Scans | en | `QuickJS` | https://assortedscans.com | `mh_assortedscans_com_en` |
| 84 | Aster Scans | en | `manga_themesia` | https://asterscans.com | `mh_asterscans_com_en` |
| 85 | Astral Scans | id | `QuickJS` | https://astralscans.site | `mh_astralscans_site_id` |
| 86 | AstralManga | fr | `Declarative` | https://astral-manga.fr | `mh_astral_manga_fr_fr` |
| 87 | AstraManga | ru | `QuickJS` | https://astramanga.org | `mh_astramanga_ru` |
| 88 | Astratoons | pt-BR | `Declarative` | https://new.astratoons.com | `ky_new_astratoons_com_pt_br` |
| 89 | Asura Scans | en | `asura_scans` | https://asurascans.com | `mh_asurascans_com_en` |
| 90 | Asuratoons (unoriginal) | en | `Declarative` | https://www.asuratoons.info | `mh_asuratoons_info_en` |
| 91 | AthenaManga | tr | `manga_themesia` | https://athenamanga.com | `ny_athenamanga_com_tr` |
| 92 | Athrea Scans | en | `manga_themesia` | https://athreascans.com | `mh_athreascans_com_en` |
| 93 | Atsumaru | en | `atsumaru` | https://atsu.moe | `mh_atsu_moe_en` |
| 94 | Azora | ar | `iken` | https://azorafly.com | `mh_azorafly_com_ar` |
| 95 | Babes Rater | en | `Declarative` | https://babesrater.com | `ky_babesrater_com_en` |
| 96 | BacaKomik | id | `manga_themesia` | https://bacakomik.my | `ny_bacakomik_my_id` |
| 97 | BacaKomik.pics | id | `QuickJS` | https://bacakomik.pics | `mh_bacakomikpics_id` |
| 98 | Bacami | id | `QuickJS` | https://v1.bacami.site | `mh_v1_bacami_site_id` |
| 99 | Baetoon | en | `QuickJS` | https://baetoon.com | `mh_baetoon_en` |
| 100 | Bakai | pt | `QuickJS` | https://bakai.org | `mh_bakai_pt` |
| 101 | Bakaloli | en | `Declarative` | https://bakaloli.eu | `ky_bakaloli_eu_en` |
| 102 | Banchan Scan | fr | `Declarative` | https://banchanscan.fr | `ky_banchanscan_fr_fr` |
| 103 | BaoBua | all | `QuickJS` | https://baobua.net | `mh_baobua_net_all` |
| 104 | Baozinho | pt-BR | `QuickJS` | https://baozinho.com | `mh_baozinho_com_pt_` |
| 105 | Bara Manga Online | all | `QuickJS` | https://baramangaonline.com | `ky_baramangaonline_com_all` |
| 106 | BarManga | es | `madara` | https://archiviumbar.com | `mh_archiviumbar_com_es` |
| 107 | BatCave | en | `Declarative` | https://batcave.biz | `ky_batcave_biz_en` |
| 108 | Bbato | en | `QuickJS` | https://bato1.co.uk | `mh_bato1_co_uk_en` |
| 109 | BDplus | fr | `QuickJS` | https://bdplus.cc | `mh_bdplus_fr` |
| 110 | Bega Translation | es | `madara` | https://begatranslation.com | `mh_begatranslation_com_es` |
| 111 | BegaTranslation | es | `madara` | https://begatranslation.com | `ny_begatranslation_com_es` |
| 112 | BenDezOmniHero | pt | `QuickJS` | https://bendezomnihero.blogspot.com | `mh_bendezomnihero_pt` |
| 113 | BerserkScan | fr | `one_manga` | https://berserkscan.com | `ny_berserkscan_com_fr` |
| 114 | Beyond The Ataraxia | it | `madara` | https://www.beyondtheataraxia.com | `kt_beyondtheataraxia_com_it` |
| 115 | BH3 | zh | `QuickJS` | https://comic.bh3.com | `mh_comic_bh3_com_zh` |
| 116 | Bibibi Comic | ja | `comici_viewer` | https://bibibi-comic.com | `mh_bibibi_comic_com_ja` |
| 117 | Big Comics | ja | `comici_viewer` | https://bigcomics.jp | `mh_bigcomics_jp_ja` |
| 118 | BigSolo | fr | `Declarative` | https://bigsolo.org | `ky_bigsolo_org_fr` |
| 119 | BiliManga | zh | `Declarative` | https://www.bilimanga.net | `kys_bilimanga_net_zh` |
| 120 | Black Paradise | pt-BR | `madara` | https://blackparadiseyaoi.com | `mh_blackparadiseyaoi_com_pt_` |
| 121 | Blackout Comics | pt-BR | `Declarative` | https://blackoutcomics.com | `ky_blackoutcomics_com_pt_br` |
| 122 | Blitz Toons | pt-BR | `Declarative` | https://blitztoons.com | `ky_blitztoons_com_pt_br` |
| 123 | BLKomik | id | `wp_comics` | https://blkomik.net | `mh_blkomik_net_id` |
| 124 | Bloom Scans | es | `manga_themesia` | https://bloomscans.com | `mh_bloomscans_com_es` |
| 125 | Blossom Scans | fr | `Declarative` | https://blossom-scans.com | `ky_blossom_scans_com_fr` |
| 126 | BlueLockScan | fr | `one_manga` | https://bluelockscan.com | `ny_bluelockscan_com_fr` |
| 127 | BocchiManga | th | `QuickJS` | https://bocchi-manga.blogspot.com | `mh_bocchimanga_th` |
| 128 | BokugenTranslation | es | `manga_themesia` | https://bokugents.com | `mh_bokugents_com_es` |
| 129 | Bokugents | es | `madara` | https://bokugents.com | `ny_bokugents_com_es` |
| 130 | Booklista Studio | ja | `comici_viewer` | https://studio.booklista.co.jp | `mh_studio_booklista_co_jp_ja` |
| 131 | BookLive | ja | `QuickJS` | https://booklive.jp | `mh_booklive_ja` |
| 132 | BookWalker | en | `QuickJS` | https://bookwalker.com | `mh_bookwalker_en` |
| 133 | BookWalker Japan | ja | `Declarative` | https://bookwalker.jp | `ky_bookwalker_jp_ja` |
| 134 | BookWalker Taiwan | zh-Hant | `Declarative` | https://www.bookwalker.com.tw | `ky_bookwalker_com_tw_zh_hant` |
| 135 | Borat Scans | en | `madara` | https://boratscans.com | `mh_boratscans_com_en` |
| 136 | Boruto Explorer | pt | `QuickJS` | https://leitor.borutoexplorer.com.br | `mh_leitor_borutoexplorer_com_br_pt` |
| 137 | BR Yaoi | pt, pt-BR | `QuickJS` | https://bryaoi.com | `kys_bryaoi_com_pt` (+1) |
| 138 | BrainRotComics | en | `madara` | https://brainrotcomics.com | `mh_brainrotcomics_com_en` |
| 139 | Brasil Hentai | pt | `QuickJS` | https://brasilhentai.com | `mh_brasilhentai_pt` |
| 140 | Broccoli Soup | en | `QuickJS` | https://politeandgood.com | `mh_broccolisoup_en` |
| 141 | BRScans | pt-BR | `Declarative` | https://brscans.vercel.app | `mh_brscans_vercel_app_pt_` |
| 142 | Bully Manga | th | `QuickJS` | https://bully-manga.com | `mh_bullymanga_th` |
| 143 | Buon Dua | all | `QuickJS` | https://buondua.com | `mh_buondua_all` |
| 144 | Buttsmithy | en | `Declarative` | https://incase.buttsmithy.com | `mh_incase_buttsmithy_com_en` |
| 145 | Bymichi Scan | es | `manga_themesia` | https://bymichiby.com | `mh_bymichiby_com_es` |
| 146 | Bymichiby | es | `manga_themesia` | https://bymichiby.com | `ny_bymichiby_com_es` |
| 147 | C'moA | ja | `Declarative` | https://www.cmoa.jp | `ky_cmoa_jp_ja` |
| 148 | CafecomYaoi | pt | `madara` | https://cafecomyaoi.com.br | `ny_cafecomyaoi_com_br_pt` |
| 149 | Café com Yaoi | pt | `QuickJS` | https://cafecomyaoi.com.br | `mh_cafecomyaoi_com_br_pt` |
| 150 | CapibaraTraductor | es | `Declarative` | https://capibaratraductor.com | `ky_capibaratraductor_com_es` |
| 151 | Capitoons | pt-BR | `QuickJS` | https://capitoons.com | `mh_capitoons_com_pt_` |
| 152 | Cartoon18 | zh | `Declarative` | https://www.cartoon18.com | `ky_cartoon18_com_zh` |
| 153 | CartoonPorn | en | `madara` | https://cartoonporn.to | `mh_cartoonporn_en` |
| 154 | Cat300 | th | `madara` | https://cat-300.com | `mh_cat_300_com_th` |
| 155 | Catharsis World | es | `Declarative` | https://newcatharsis.dig-it.info | `ky_newcatharsis_dig_it_info_es` |
| 156 | Catoons | es | `QuickJS` | https://cattoons.org | `mh_catmanhwas_es` |
| 157 | CBHentai | vi | `madara` | https://hentaicube.xyz | `ny_hentaicube_xyz_vi` |
| 158 | CCC追漫台 | zh-Hant | `Declarative` | https://www.creative-comic.tw | `ky_creative_comic_tw_zh_hant` |
| 159 | Celestial Moon | es | `QuickJS` | https://lecturacelestialmoon.site | `ky_celestial_moon_es` |
| 160 | Cerberus Series | es | `manga_themesia` | https://legionscans.com/wp | `mh_legionscans_com_es` |
| 161 | CerberusSeries | es | `manga_themesia` | https://legionscans.com | `ny_legionscans_com_es` |
| 162 | CGBUM | id | `QuickJS` | https://cgbum.com | `mh_cgbum_com_id` |
| 163 | ChainsawManScan | fr | `one_manga` | https://chainsawman-scan.com | `ny_chainsawman_scan_com_fr` |
| 164 | Champion Cross | ja | `comici_viewer` | https://championcross.jp | `mh_championcross_jp_ja` |
| 165 | ChaosTrad | fr | `Declarative` | https://chaostrad.fr | `ky_chaostrad_fr_fr` |
| 166 | Chikari | en | `QuickJS` | https://chikari.moe | `mh_chikari_moe_en` |
| 167 | ChoChoX | es | `Declarative` | https://chochox.com | `ky_chochox_com_es` |
| 168 | Ciao Plus | ja | `QuickJS` | https://ciao.shogakukan.co.jp | `mh_ciaoplus_ja` |
| 169 | Cin.blue | en | `cin_blue` | https://cin.blue | `ky_cin_blue_en` |
| 170 | ClanManhwa | en | `zin_manga_art` | https://www.clanmanhwa.com | `mh_clanmanhwa_com_en` |
| 171 | Clown Corps | en | `QuickJS` | https://clowncorps.net | `mh_clowncorps_en` |
| 172 | CManhua | zh | `Declarative` | https://cmanhua.com | `ky_cmanhua_com_zh` |
| 173 | Cocomic | en | `madara` | https://cocomic.co | `mh_cocomic_co_en` |
| 174 | Code Arc Mangas | es | `Declarative` | https://mangas.codearctraducciones.com | `ky_code_arc_mangas_es` |
| 175 | Coffee Manga (Unoriginal) | en | `QuickJS` | https://coffeemanga.net | `mh_coffeemanga_net_en` |
| 176 | Collected Curios | en | `QuickJS` | https://www.collectedcurios.com | `mh_collectedcurios_com_en` |
| 177 | Colorcito Scan | es | `QuickJS` | https://coloresito.site | `mh_colorcitoscan_es` |
| 178 | Com-X | ru | `Declarative` | https://ru.com-x.life | `ky_ru_com_x_life_ru` |
| 179 | Comic Action | ja | `giga_viewer` | https://comic-action.com | `mh_comic_action_com_ja` |
| 180 | Comic Asura | en | `manga_themesia` | https://comicasura.net | `ky_comic_asura_en` |
| 181 | Comic Boost | ja | `QuickJS` | https://comic-boost.com | `mh_comicboost_ja` |
| 182 | Comic Border | ja | `giga_viewer` | https://comicborder.com | `mh_comicborder_com_ja` |
| 183 | Comic Days | ja | `giga_viewer` | https://comic-days.com | `mh_comic_days_com_ja` |
| 184 | Comic Earth Star | ja | `giga_viewer` | https://comic-earthstar.com | `mh_comic_earthstar_com_ja` |
| 185 | Comic Festa | ja | `Declarative` | https://comic.iowl.jp | `ky_comic_iowl_jp_ja` |
| 186 | Comic Fury | all, de, en, es, fi (+8) | `comic_fury` | https://comicfury.com | `mh_comicfury_com_all` (+12) |
| 187 | COMIC FUZ | ja | `Declarative` | https://comic-fuz.com | `ky_comic_fuz_ja` |
| 188 | Comic Gardo | ja | `giga_viewer` | https://comic-gardo.com | `mh_comic_gardo_com_ja` |
| 189 | Comic Grast | ja | `Declarative` | https://novema.jp | `ky_novema_jp_ja` |
| 190 | Comic Growl | all | `comici_viewer` | https://comic-growl.com | `mh_comic_growl_com_all` |
| 191 | Comic Nettai | ja | `QuickJS` | https://www.comicnettai.com | `mh_comicnettai_ja` |
| 192 | Comic Ogyaaa | ja | `giga_viewer` | https://comic-ogyaaa.com | `mh_comic_ogyaaa_com_ja` |
| 193 | Comic Pash | ja | `comici_viewer` | https://comicpash.jp | `mh_comicpash_jp_ja` |
| 194 | Comic Ride | ja | `comici_viewer` | https://comicride.jp | `mh_comicride_jp_ja` |
| 195 | Comic Room Base | ja | `comici_viewer` | https://comic-room-base.com | `mh_comic_room_base_com_ja` |
| 196 | Comic Ryu | ja | `comici_viewer` | https://comic-ryu.jp | `mh_comic_ryu_jp_ja` |
| 197 | Comic Seasons | ja | `giga_viewer` | https://comic-seasons.com | `mh_comic_seasons_com_ja` |
| 198 | Comic Trail | ja | `giga_viewer` | https://comic-trail.com | `mh_comic_trail_com_ja` |
| 199 | Comic Verse | ar | `zeist_manga` | https://arcomixverse.blogspot.com | `mh_arcomixverse_blogspot_com_ar` |
| 200 | Comic Y-OURs | ja | `giga_viewer` | https://comic-y-ours.com | `mh_comic_y_ours_com_ja` |
| 201 | Comicaso | id | `Declarative` | https://comicaso.co | `ky_comicaso_id` |
| 202 | ComicHubFree | en | `QuickJS` | https://comichubfree.com | `ky_comichubfree_com_en` |
| 203 | Comick (Unoriginal) | all | `Declarative` | https://comick.live | `mh_comick_live_all` |
| 204 | ComicLand | en | `QuickJS` | https://comicland.org | `ky_comicland_org_en` |
| 205 | Comico.moe | de, en, es-419, fr, he (+9) | `comico_moe` | https://comico.moe | `mh_comico_moe_de` (+13) |
| 206 | Comics18 | es | `QuickJS` | https://comics18.org | `mh_comics18_es` |
| 207 | ComicsValley | en | `madara` | https://comicsvalley.com | `kt_comicsvalley_com_en` |
| 208 | Comikey | en, es, id, pt-BR | `Declarative` | https://comikey.com | `mh_comikey_com_en` (+3) |
| 209 | Comikey Brasil | pt-BR | `Declarative` | https://br.comikey.com | `mh_br_comikey_com_pt_` |
| 210 | Comirela | ja | `comici_viewer` | https://comirela.com | `mh_comirela_com_ja` |
| 211 | Comix | all | `comix` | https://comix.li | `em_comix_to_all` |
| 212 | ComixTopia | uk | `QuickJS` | https://comixtopia.in.ua | `mh_comixtopia_uk` |
| 213 | Commit Strip | all | `QuickJS` | https://www.commitstrip.com | `mh_commitstrip_all` |
| 214 | Complex Bowler | en | `QuickJS` | https://complexbowler.neocities.org | `mh_complexbowler_neocities_org_en` |
| 215 | Coolmic | en | `Declarative` | https://coolmic.me | `ky_coolmic_me_en` |
| 216 | Copy Manga | zh | `QuickJS` | https://www.mangacopy.com | `mh_mangacopy_com_zh` |
| 217 | Corocoro Online | ja | `Declarative` | https://www.corocoro.jp | `ky_corocoro_jp_ja` |
| 218 | Corona EX | ja | `Declarative` | https://to-corona-ex.com | `ky_corona_ex_ja` |
| 219 | CosmicScans | id | `Declarative` | https://04.cosmicscans.to | `ky_04_cosmicscans_to_id` |
| 220 | CosplayTele | all | `QuickJS` | https://cosplaytele.com | `mh_cosplaytele_all` |
| 221 | Coven Scan | pt-BR | `madara` | https://covendasbruxonas.com | `mh_covendasbruxonas_com_pt_` |
| 222 | CrotPedia | id | `z_manga` | https://crotpedia.net | `mh_crotpedia_net_id` |
| 223 | CrunchyScan | fr | `madara` | https://crunchyscan.fr | `kt_crunchyscan_fr_fr` (+1) |
| 224 | Cubari | en | `Declarative` | https://cubari.moe | `ky_cubari_moe_en` |
| 225 | Cucumber Manga | en | `madara` | https://cucumbermanga.com | `mh_cucumbermanga_com_en` |
| 226 | CulturedWorks | en | `manga_themesia` | https://culturedworks.com | `ny_culturedworks_com_en` |
| 227 | Cutie Comics | en | `Declarative` | https://cutiecomics.com | `ky_cutiecomics_com_en` |
| 228 | CuuTruyen | vi | `Declarative` | https://cuutruyen.net | `ky_cuutruyen_vi` |
| 229 | CuuTruyen (unoriginal) | vi | `Declarative` | https://cuutruyen.moe | `ky_cuutruyen_moe_vi` |
| 230 | CvnScan | pt | `madara` | https://covendasbruxonas.com | `ny_covendasbruxonas_com_pt` |
| 231 | CyComi | ja | `QuickJS` | https://cycomi.com | `mh_cycomi_ja` |
| 232 | DamCoNuong | vi | `QuickJS` | https://damconuong.cafe | `ky_damconuong_cafe_vi` |
| 233 | Danbooru | all | `QuickJS` | https://danbooru.donmai.us | `mh_danbooru_donmai_us_all` |
| 234 | Danke fürs Lesen | en | `guya` | https://danke.moe | `mh_danke_moe_en` |
| 235 | DaoMeoDen | vi | `Declarative` | https://daomeoden.net | `ky_daomeoden_net_vi` |
| 236 | Dark Legacy Comics | en | `QuickJS` | https://www.darklegacycomics.com | `mh_darklegacycomics_com_en` |
| 237 | Dark Room Fansub | es | `zeist_manga` | https://lector-darkroomfansub.blogspot.com | `mh_lector_darkroomfansub_blogspot_com_es` |
| 238 | Dark Science | en | `QuickJS` | https://dresdencodak.com | `mh_dresdencodak_com_en` |
| 239 | Darths & Droids | en | `QuickJS` | https://www.darthsanddroids.net | `mh_darthsanddroids_net_en` |
| 240 | Dashtoon | en | `Declarative` | https://dashtoon.com | `ky_dashtoon_com_en` |
| 241 | Dassou Scan | fr | `Declarative` | https://dassouscan.com | `mh_dassouscan_com_fr` |
| 242 | Dat-Gar Scan | es | `zeist_manga` | https://datgarscanlation.blogspot.com | `mh_datgarscanlation_blogspot_com_es` |
| 243 | DatgarScanlation | es | `zeist_manga` | https://datgarscanlation.blogspot.com | `ny_datgarscanlation_blogspot_com_es` |
| 244 | DC Universe Infinite | en | `QuickJS` | https://www.dcuniverseinfinite.com | `mh_dcuniverseinfinite_en` |
| 245 | DDT Team | it | `pizza_reader` | https://ddt.hastateam.com | `mh_ddt_hastateam_com_it` |
| 246 | deathtollscans | en | `madara` | https://reader.deathtollscans.net | `mh_reader_deathtollscans_net_en` |
| 247 | Decadence Scans | en | `madara` | https://reader.decadencescans.com | `mh_reader_decadencescans_com_en` |
| 248 | demonicscans.org | all | `Declarative` | https://demonicscans.org | `mdl_demonicscans_org_all` |
| 249 | DemonSlayerScan | fr | `one_manga` | https://demonslayerscan.com | `ny_demonslayerscan_com_fr` |
| 250 | DesireScans | en | `QuickJS` | https://desirescans.com | `mh_desirescans_com_en` |
| 251 | Despair Manga | ar | `Declarative` | https://despair-world.com | `ky_despair_manga_ar` |
| 252 | Desu | ru | `QuickJS` | https://desu.uno | `mh_desu_uno_ru` |
| 253 | DeviantArt | all | `Declarative` | https://www.deviantart.com | `ky_deviantart_com_all` |
| 254 | DGManga | uk | `QuickJS` | https://dgmanga.app | `ky_dgmanga_app_uk` |
| 255 | DiamondFansub | tr | `QuickJS` | https://diamondfansub.com | `mh_diamondfansub_com_tr` |
| 256 | Digimon Web | en | `Declarative` | https://digimon.net | `ky_digimon_net_en` |
| 257 | Digital Comic Museum | en | `Declarative` | https://digitalcomicmuseum.com | `ky_digitalcomicmuseum_com_en` |
| 258 | Dilar | ar | `Declarative` | https://dilar.tube | `ky_dilar_tube_ar` |
| 259 | Dilib | vi | `QuickJS` | https://dilib.vn | `ky_dilib_vi` |
| 260 | Diva Scans | en | `QuickJS` | https://divascans.org | `mh_divascans_org_en` |
| 261 | DLsite | en | `Declarative` | https://www.dlsite.com | `ky_dlsite_com_en` |
| 262 | DMM | ja | `Declarative` | https://book.dmm.com | `ky_book_dmm_com_ja` |
| 263 | Docomo | ja | `QuickJS` | https://dbook.docomo.ne.jp | `mh_dbook_docomo_ne_jp_ja` |
| 264 | DocTruyen3Q | vi | `wp_comics` | https://doctruyen3qhub.club | `kt_doctruyen3qui15_pro_vi` (+2) |
| 265 | DocTruyen5s | vi | `liliana` | https://manga.io.vn | `mh_manga_io_vn_vi` |
| 266 | Doge Manga | zh | `QuickJS` | https://dogemanga.com | `mh_dogemanga_zh` |
| 267 | Dojing.net | id | `manga_themesia` | https://dojing.net | `mh_dojing_net_id` |
| 268 | Dokiraw | ja | `QuickJS` | https://dokiraw.quest | `mh_dokiraw_quest_ja` |
| 269 | Dong Manga | th | `QuickJS` | https://dongmanga.com | `mh_dongmanga_th` |
| 270 | Doodmanga | th | `madara` | https://www.doodmanga.com | `mh_doodmanga_com_th` |
| 271 | DouDouDoujin | all | `QuickJS` | https://doudoudoujin.com | `mh_doudoudoujin_all` |
| 272 | Doujin Moon | th | `manga_themesia` | https://doujinmoon.com | `mh_doujinmoon_com_th` |
| 273 | Doujin-Lc | th | `madara` | https://doujin-lc.net | `mh_doujin_lc_net_th` |
| 274 | Doujin.io - J18 | en | `Declarative` | https://doujin.io | `ky_doujin_io_en` |
| 275 | Doujin69 | th | `manga_themesia` | https://doujin69.com | `mh_doujin69_com_th` |
| 276 | Doujindesu | id | `Declarative` | https://doujin.desu.xxx | `ky_doujin_desu_xxx_id` |
| 277 | DoujinDesu.uk | all | `gallery_adults` | https://doujin-desu.id | `ny_doujin_desu_id_all` |
| 278 | DoujinHentai.net | es | `madara` | https://doujinhentai.net | `ny_doujinhentai_net_es` |
| 279 | Doujinku | id | `manga_themesia` | https://doujinku.org | `mh_doujinku_org_id` |
| 280 | Doujins | en | `QuickJS` | https://doujins.com | `mh_doujins_en` |
| 281 | DoujinShell | es | `madara` | https://doujinshell.net | `kt_doujinshell_com_es` |
| 282 | DoujinsHell | es | `madara` | https://doujinshell.net | `mh_doujinshell_net_es` |
| 283 | Doujinx-H | th | `madara` | https://doujinx-h.com | `mh_doujinx_h_com_th` |
| 284 | DoujinZa | th | `madara` | https://doujinza.com | `mh_doujinza_com_th` |
| 285 | Doujiva | all | `Declarative` | https://doujiva.com | `ky_doujiva_com_all` |
| 286 | Dragon Ball Multiverse | ar, bg, br, ca, co (+27) | `db_multiverse` | https://www.dragonball-multiverse.com | `mh_dragonball_multiverse_com_ar` (+31) |
| 287 | DragonTea | en | `madara` | https://dragontea.ink | `mh_dragontea_ink_en` |
| 288 | DragonTranslation.org | es | `madara` | https://dragontranslation.org | `ny_dragontranslation_org_es` |
| 289 | Drake Scans | en | `QuickJS` | https://drakecomic.net | `mh_drakecomic_net_en` |
| 290 | Dream-Manga | en | `Declarative` | https://dream-manga.com | `ky_dream_manga_com_en` |
| 291 | DreamTeams Scans | id | `Declarative` | https://dreamteams.space | `mh_dreamteams_space_id` |
| 292 | DreComi+ | ja | `Declarative` | https://drecomi-plus.jp | `ky_drecomi_plus_jp_ja` |
| 293 | DrStone | fr | `one_manga` | https://drstone.fr | `ny_drstone_fr_fr` |
| 294 | Duo Scans | pt, pt-BR | `zeist_manga` | https://duoscanlators.blogspot.com | `ky_duoscanlators_blogspot_com_pt` (+1) |
| 295 | Dynasty Scans | en | `QuickJS` | https://dynasty-scans.com | `mh_dynasty_scans_com_en` |
| 296 | dynasty-scans.com | all | `Declarative` | https://dynasty-scans.com | `mdl_dynasty_scans_com_all` |
| 297 | Dưa Leo Truyện | vi | `QuickJS` | https://dualeotruyenxm.com | `ky_dualeotruyentj_com_vi` |
| 298 | e621 | all | `QuickJS` | https://e621.net | `ky_e621_net_all` |
| 299 | eBookJapan | ja | `Declarative` | https://ebookjapan.yahoo.co.jp | `ky_ebookjapan_yahoo_co_jp_ja` |
| 300 | EbookRenta | en | `Declarative` | https://www.ebookrenta.com | `ky_ebookrenta_com_en` |
| 301 | Ecchi-Doujin | th | `manga_themesia` | https://ecchi-doujin.com | `mh_ecchi_doujin_com_th` |
| 302 | EcchiDoujin | th | `manga_themesia` | https://ecchi-doujin.com | `ny_ecchi_doujin_com_th` |
| 303 | Eggporncomics | en | `Declarative` | https://eggporncomics.com | `ky_eggporncomics_com_en` |
| 304 | Ego Toons | pt-BR | `Declarative` | https://egotoons.com | `mh_egotoons_com_pt_` |
| 305 | El Goonish Shive | en | `QuickJS` | https://www.egscomics.com | `mh_egscomics_com_en` |
| 306 | El Vosque | es | `QuickJS` | https://elvosque.es | `mh_elvosque_es` |
| 307 | Elan School | en | `QuickJS` | https://elan.school | `mh_elanschool_en` |
| 308 | Elder Manga | tr | `QuickJS` | https://eldermanga.com | `mh_eldermanga_com_tr` |
| 309 | Elf Toon | en | `QuickJS` | https://elftoon.net | `mh_elftoon_net_en` |
| 310 | Elftoon | en | `manga_themesia` | https://elftoon.com | `ny_elftoon_com_en` |
| 311 | emaqi | en | `Declarative` | https://emaqi.com | `mh_emaqi_com_en` |
| 312 | EmperorScan | es | `madara` | https://imperiomanhua.com | `ny_imperiomanhua_com_es` |
| 313 | Empire Webtoon | ar | `madara` | https://webtoonempire-bl.com | `mh_webtoonempire_bl_com_ar` |
| 314 | Epsilon Scan | fr | `Declarative` | https://epsilonscan.to | `ky_epsilonscan_to_fr` |
| 315 | Ero18x | en, und | `madara` | https://ero18x.com | `mh_ero18x_com_en` (+1) |
| 316 | EShadow | ar | `QuickJS` | https://eshadow.net | `ky_eshadow_net_ar` |
| 317 | Eski Mangalar | tr | `QuickJS` | https://eskimangalar.com | `mh_eskimangalar_com_tr` |
| 318 | EternalMangas | es | `Declarative` | https://eternalmangas.org | `mh_eternalmangas_org_es` |
| 319 | Euphoria Scan | pt-BR | `madara` | https://euphoriascan.com | `mh_euphoriascan_com_pt_` |
| 320 | Eva Scans | en | `manga_themesia` | https://evascans.net | `mh_evascans_net_en` |
| 321 | Everia.club | all | `Declarative` | https://everia.club | `ky_everia_club_all` |
| 322 | Evil production | cs | `manga_themesia` | https://evil-manga.eu | `mh_evil_manga_eu_cs` |
| 323 | EvilManga | cs | `manga_themesia` | https://evil-manga.eu | `ny_evil_manga_eu_cs` |
| 324 | ExHentai.net.br | pt, pt-BR | `Declarative, QuickJS` | https://exhentai.net.br | `kys_exhentai_net_br_pt` (+1) |
| 325 | Existential Comics | en | `QuickJS` | https://existentialcomics.com | `mh_existentialcomics_en` |
| 326 | Extra Fabulous Comics | en | `QuickJS` | https://www.extrafabulouscomics.com | `mh_extrafabulouscomics_en` |
| 327 | EZmanga | en | `QuickJS` | https://ezmanga.org | `mh_ezmanga_org_en` |
| 328 | Fanon | en | `Declarative` | https://www.fanon.co | `ky_fanon_co_en` |
| 329 | FANZA | ja | `Declarative` | https://book.dmm.co.jp | `ky_book_dmm_co_jp_ja` |
| 330 | Fastest Manga | all, ar, en, tr | `madara` | https://www.fastestmanga.com/ar | `ky_fastestmanga_com_all` (+3) |
| 331 | FastScan | vi | `Declarative` | https://fastscan.org | `ky_fastscan_org_vi` |
| 332 | Faust | uk | `Declarative` | https://faust-web.com | `ky_faust_web_com_uk` |
| 333 | Feel Web | ja | `giga_viewer` | https://feelweb.jp | `mh_feelweb_jp_ja` |
| 334 | Femjoy Hunter | all | `masonry` | https://www.femjoyhunter.com | `ky_femjoyhunter_com_all` |
| 335 | Fenix Project | pt-BR | `Declarative` | https://fenixproject.website | `mh_fenixproject_website_pt_` |
| 336 | fenixproject.website | all | `QuickJS` | https://fenixproject.website | `mdl_fenixproject_website_all` |
| 337 | Fin Manga | th | `manga_themesia` | https://www.fin-manga.com | `mh_fin_manga_com_th` |
| 338 | FireCross | ja | `Declarative` | https://firecross.jp | `ky_firecross_jp_ja` |
| 339 | Fl-Ares | ar | `manga_themesia` | https://fl-ares.com | `ny_fl_ares_com_ar` |
| 340 | Flame Comics | en | `QuickJS` | https://flamecomics.xyz | `mh_flamecomics_xyz_en` |
| 341 | Flash-Manga | th | `manga_themesia` | https://www.flash-manga.net | `mh_flash_manga_net_th` |
| 342 | Fleur Blanche | pt, pt-BR | `madara` | https://squadxfbs.com | `ky_squadxfbs_com_pt` (+1) |
| 343 | Fliptru | pt, pt-BR | `Declarative, QuickJS` | https://fliptru.com.br | `kys_fliptru_com_br_pt` (+1) |
| 344 | Flower Comics | ja | `Declarative` | https://flowercomics.jp | `ky_flowercomics_jp_ja` |
| 345 | FlowerManga | pt | `madara` | https://flowermangas.net | `ny_flowermangas_net_pt` |
| 346 | FlowerManga.net | pt, pt-BR | `madara` | https://flowermangas.net | `ky_flowermangas_net_pt` (+1) |
| 347 | FMTEAM | fr | `pizza_reader` | https://fmteam.fr | `mh_fmteam_fr_fr` |
| 348 | FoamGirl | all | `QuickJS` | https://foamgirl.net | `mh_foamgirl_all` |
| 349 | FOD | ja | `Declarative` | https://manga.fod.fujitv.co.jp | `ky_manga_fod_fujitv_co_jp_ja` |
| 350 | FokaScans | es | `QuickJS` | https://fokascans.pages.dev | `mh_fokascans_pages_dev_es` |
| 351 | Fr-Scan | fr | `madara` | https://fr-scan.com | `ny_fr_scan_com_fr` |
| 352 | FreakScans | en | `manga_themesia` | https://freakscans.com | `ny_freakscans_com_en` |
| 353 | Free Adult Comix | en | `QuickJS` | https://freeadultcomix.com | `mh_freeadultcomix_en` |
| 354 | FreeManhwa | en | `Declarative` | https://freemanhwa.net | `emoe_freemanhwa_en` |
| 355 | Fropi | en | `madara` | https://fropi.net | `em_fropi_net_en` |
| 356 | FSI Comics | de, en, es, fr, it | `QuickJS, fsi_comics` | https://de.fsicomics.com | `mh_de_fsicomics_com_de` (+4) |
| 357 | FTV Hunter | all | `masonry` | https://www.ftvhunter.com | `mh_ftvhunter_com_all` |
| 358 | Funbe | en | `QuickJS` | https://014.funbe.org | `emoe_funbe_en` |
| 359 | Funktoon | pt-BR | `Declarative` | https://funktoon.com | `ky_funktoon_com_pt_br` |
| 360 | furyosociety.com | all | `Declarative` | https://furyosociety.com | `mdl_furyosociety_com_all` |
| 361 | FuryoSquad | fr | `Declarative` | https://www.furyosociety.com | `mh_furyosociety_com_fr` |
| 362 | Futapo | en | `QuickJS` | https://futapo.com | `mh_futapo_com_en` |
| 363 | G-Comi | ja | `comici_viewer` | https://g-comi.jp | `mh_g_comi_jp_ja` |
| 364 | gafeland | tr | `manga_themesia` | https://gafeland.com | `mh_gafeland_com_tr` |
| 365 | Gaiatoon | tr | `manga_themesia` | https://gaiatoon.com | `mh_gaiatoon_com_tr` |
| 366 | GakaMangas | en | `madara` | https://gakamangas.com | `mh_gakamangas_com_en` |
| 367 | GALAX Scans | pt-BR | `zeist_manga` | https://galaxscanlator.blogspot.com | `mh_galaxscanlator_blogspot_com_pt_` |
| 368 | GalaxScanlator | pt | `zeist_manga` | https://galaxscanlator.blogspot.com | `ny_galaxscanlator_blogspot_com_pt` |
| 369 | GalaxyDegenScans | en | `madara` | https://gdscans.com | `mh_gdscans_com_en` |
| 370 | Gangan Online | ja | `QuickJS` | https://www.ganganonline.com | `mh_ganganonline_com_ja` |
| 371 | GANMA! | ja | `Declarative` | https://ganma.jp | `ky_ganma_jp_ja` |
| 372 | Gaugau Monster Plus | ja | `QuickJS` | https://gaugau.futabanet.jp | `mh_gaugau_futabanet_jp_ja` |
| 373 | Gcomics | es | `QuickJS` | https://gcomics.online | `mh_gcomics_online_es` |
| 374 | Geass Comics | pt | `QuickJS` | https://geasscomics.xyz | `mh_geasscomics_pt` |
| 375 | GEDE Comix | en | `madara` | https://gedecomix.com | `mh_gedecomix_com_en` |
| 376 | Gensura | en | `QuickJS` | https://gensura.net | `mh_gensura_net_en` |
| 377 | Genz Toons | en | `keyoapp` | https://genztoons.net | `ky_genztoons_net_en` |
| 378 | GenzToon | en | `keyoapp` | https://genztoons.net | `ny_genzupdates_com_en` |
| 379 | GhosToon | tr | `QuickJS` | https://ghostoon.com | `mh_ghostoon_com_tr` |
| 380 | Gibiverso | pt-BR | `Declarative` | https://gibiverso.com | `ky_gibiverso_com_pt_br` |
| 381 | GlobalComix | ar, bg, bn, cs, da (+32) | `global_comix` | https://globalcomix.com | `mh_globalcomix_com_ar` (+36) |
| 382 | Go Manga | th | `manga_themesia` | https://www.go-manga.com | `mh_go_manga_com_th` |
| 383 | Goc Truyen Tranh Vui | vi | `Declarative` | https://goctruyentranhvui41.com | `ky_goctruyentranhvui41_com_vi` |
| 384 | GoComics | en | `Declarative` | https://www.gocomics.com | `ky_gocomics_com_en` |
| 385 | God-Doujin | th | `manga_themesia` | https://god-doujin.com | `mh_god_doujin_com_th` |
| 386 | Goda | en | `Declarative` | https://manhuascans.org | `mh_manhuascans_org_en` |
| 387 | GoDa漫画 | zh | `Declarative` | https://baozimh.org | `mh_baozimh_org_zh` |
| 388 | GodhMan | th | `manga_themesia` | https://www.godhman.net | `mh_godhman_net_th` |
| 389 | GolgeBahcesi | tr | `manga_themesia` | https://golgebahcesi.com | `ny_golgebahcesi_com_tr` |
| 390 | GoodToon | ko | `madara` | https://www.goodtoon015.com | `ky_goodtoon010_com_ko` |
| 391 | Goon Scans | ar | `manga_themesia` | https://goonscans.org | `mh_goonscans_org_ar` |
| 392 | Goraku Web | ja | `Declarative` | https://gorakuweb.com | `ky_goraku_web_ja` |
| 393 | Gourmet Scans | en | `QuickJS` | https://gourmetsupremacy.com | `mh_gourmetsupremacy_com_en` |
| 394 | Grabber | en | `madara` | https://grabber.zone | `ny_grabber_zone_en` |
| 395 | Grabber Zone | all | `madara` | https://grabber.zone | `mh_grabber_zone_all` |
| 396 | Greed Scans | en | `manga_themesia` | https://greedscans.com | `ny_greedscans_com_en` |
| 397 | GremoryMangas | es | `manga_themesia` | https://gremorymangas.com | `ny_gremorymangas_com_es` |
| 398 | Grrl Power Comic | en | `Declarative` | https://www.grrlpowercomic.com | `mh_grrlpowercomic_com_en` |
| 399 | GTO The Great Site | it | `pizza_reader` | https://reader.gtothegreatsite.net | `mh_reader_gtothegreatsite_net_it` |
| 400 | Gunnerkrigg Court | en | `QuickJS` | https://www.gunnerkrigg.com | `mh_gunnerkrigg_com_en` |
| 401 | Guya | en | `guya` | https://guya.cubari.moe | `mh_guya_cubari_moe_en` |
| 402 | H-Comic | zh | `QuickJS` | https://h-comic.com | `ky_h_comic_zh` |
| 403 | Hachiraw | ja | `Declarative` | https://hachiraw.net | `ky_hachiraw_net_ja` |
| 404 | Hachirumi | en | `guya` | https://hachirumi.com | `mh_hachirumi_com_en` |
| 405 | Hades no Fansub | es | `madara` | https://lectorhades.latamtoon.com | `mh_lectorhades_latamtoon_com_es` |
| 406 | HadesNoFansub | es | `madara` | https://hadesnofansub.com | `ny_hadesnofansub_com_es` |
| 407 | Haikyuu | fr | `one_manga` | https://haikyuu.fr | `ny_haikyuu_fr_fr` |
| 408 | Hakusensha e-net | ja | `Declarative` | https://www.hakusensha-e.net | `ky_hakusensha_e_net_ja` |
| 409 | Hana Book | fr | `QuickJS` | https://www.hana-book.fr | `mh_hanabook_fr` |
| 410 | Hana To Yume+ | ja | `comici_viewer` | https://hanayume.com | `mh_hanayume_com_ja` |
| 411 | Hanami Heaven | pt-BR | `madara` | https://hanamiheaven.org | `mh_hanamiheaven_org_pt_` |
| 412 | Hanime1 | zh | `QuickJS` | https://hanimeone.me | `mh_hanime1_zh` |
| 413 | HANMAN18 | zh | `manga18` | https://hanman18.com | `mh_hanman18_com_zh` |
| 414 | Hanmokku Scan | pt, pt-BR | `zeist_manga` | https://hanmokkuscan.blogspot.com | `ky_hanmokkuscan_blogspot_com_pt` (+1) |
| 415 | Hasta Team | it | `pizza_reader` | https://reader.hastateam.com | `mh_reader_hastateam_com_it` |
| 416 | Hatsu | id | `Declarative` | https://new.hatsu.to | `mh_new_hatsu_to_id` |
| 417 | Hattori Manga | tr | `Declarative` | https://hattorimanga.net | `ky_hattorimanga_net_tr` |
| 418 | Hattori Scans | tr | `Declarative` | https://hattoriscans.com | `ky_hattoriscans_com_tr` |
| 419 | HAYA Comic | ja | `comici_viewer` | https://hayacomic.jp | `mh_hayacomic_jp_ja` |
| 420 | Hayalistic | tr | `madara` | https://hayalistic.online | `mh_hayalistic_online_tr` (+1) |
| 421 | HD Porn Comics | en | `Declarative` | https://hdporncomics.com | `ky_hdporncomics_com_en` |
| 422 | HDoujin | en | `Declarative` | https://hdoujin.org | `ky_hdoujin_org_en` |
| 423 | HeavenManga | es | `Declarative` | https://heavenmanga.com | `mh_heavenmanga_com_es` |
| 424 | HeckScans | pt | `zeist_manga` | https://heckscans.blogspot.com | `kt_heckscans_blogspot_com_pt` |
| 425 | HellsParadiseScan | fr | `one_manga` | https://hellsparadisescan.com | `ny_hellsparadisescan_com_fr` |
| 426 | Hentai Comics | pt | `QuickJS` | https://hentaicomics.biz | `mh_hentaicomics_pt` |
| 427 | Hentai Cosplay | all | `QuickJS` | https://hentai-cosplay-xxx.com | `mh_hentai_cosplay_xxx_com_all` |
| 428 | Hentai Crot | id | `QuickJS` | https://hentaicrot.com | `mh_hentaicrot_com_id` |
| 429 | Hentai da Tia | pt | `QuickJS` | https://hentaidatia.com | `mh_hentaidatia_pt` |
| 430 | Hentai Desi | en | `manga_themesia` | https://hentaidesi.com | `mh_hentaidesi_com_en` |
| 431 | Hentai Fusion | pt | `QuickJS` | https://hentaifusion.me | `mh_hentaifusion_pt` |
| 432 | Hentai Image | all | `QuickJS` | https://hentai-img.com | `mh_hentai_img_com_all` |
| 433 | Hentai ITA | it | `QuickJS` | https://hentai-ita.net | `mh_hentaiita_it` |
| 434 | Hentai Kai | pt | `QuickJS` | https://hentaikai.com | `mh_hentaikai_pt` |
| 435 | Hentai Origines | fr | `Declarative` | https://hentai-origines.com | `mh_hentai_origines_com_fr` |
| 436 | Hentai Season | pt | `gattsu` | https://hentaiseason.com | `mh_hentaiseason_com_pt` |
| 437 | Hentai Slayer | ar | `QuickJS` | https://hentaislayer.net | `mh_hentaislayer_net_ar` |
| 438 | Hentai Teca | pt, pt-BR | `madara` | https://hentaiteca.online | `ky_hentaiteca_online_pt` (+1) |
| 439 | Hentai Teca.net | pt | `madara` | https://hentaiteca.net | `mh_hentaiteca_net_pt` |
| 440 | Hentai Tokyo | pt-BR | `gattsu` | https://hentaitokyo.net | `mh_hentaitokyo_net_pt_` |
| 441 | Hentai Yaoi | pt | `QuickJS` | https://hentaiyaoi.net | `mh_hentaiyaoi_pt` |
| 442 | Hentai-One | ja | `Declarative` | https://hentai-one.com | `ky_hentai_one_com_ja` |
| 443 | Hentai-Scantrad | fr | `madara` | https://hentai-scantrad.org | `mh_hentai_scantrad_org_fr` (+1) |
| 444 | Hentai.name | all | `gallery_adults` | https://www.hentai.name | `mh_hentai_name_all` |
| 445 | Hentai.yoga | en | `QuickJS` | https://hentai.yoga | `mh_hentaiyoga_en` |
| 446 | Hentai1.io | en | `madara` | https://hentai1.io | `mh_hentai1_io_en` |
| 447 | Hentai18 | en | `QuickJS` | https://hentai18.net | `mh_hentai18_net_en` |
| 448 | Hentai20 | en | `manga_themesia` | https://hentai20.io | `kt_hentai20_io_en` |
| 449 | Hentai20 (Unoriginal) | en | `madara` | https://hentai20.lol | `ky_hentai20_lol_en` |
| 450 | Hentai20.ink (unoriginal) | all, en, ko | `madara` | https://www.hentai20.ink | `mh_hentai20_ink_all` (+2) |
| 451 | Hentai4Free | en | `madara` | https://hentai4free.net | `mh_hentai4free_net_en` |
| 452 | HentaiArchive | it | `QuickJS` | https://www.hentai-archive.com | `mh_hentai_archive_com_it` |
| 453 | HentaiBox | vi | `Declarative` | https://hentaibox.top | `kys_hentaibox_top_vi` |
| 454 | HentaiClap | all, de, en, es, fr (+3) | `gallery_adults` | https://hentaiclap.com | `mh_hentaiclap_com_all` (+7) |
| 455 | HentaiDad | en | `QuickJS` | https://hentaidad.com | `mh_hentaidad_com_en` |
| 456 | HentaiDeck | en | `manga_themesia` | https://hentaideck.com | `mh_hentaideck_com_en` |
| 457 | HentaiEnvy | all, de, en, es, fr (+3) | `gallery_adults` | https://hentaienvy.com | `mh_hentaienvy_com_all` (+7) |
| 458 | HentaiEra | all, de, en, es, fr (+3) | `gallery_adults` | https://hentaiera.com | `mh_hentaiera_com_all` (+7) |
| 459 | HentaiFantasy | it | `Declarative` | https://hentaifantasy.it | `mh_hentaifantasy_it_it` |
| 460 | HentaiFC | en | `QuickJS` | https://hentaifc.com | `mh_hentaifc_en` |
| 461 | HentaiFox | all, en, ja, ko, zh | `gallery_adults` | https://hentaifox.com | `mh_hentaifox_com_all` (+4) |
| 462 | HentaiHand | all, ar, bg, ceb, cs (+29) | `hentai_hand` | https://hentaihand.com | `mh_hentaihand_com_all` (+33) |
| 463 | HentaiHere | en | `Declarative` | https://hentaihere.com | `mh_hentaihere_com_en` |
| 464 | HentaiKisu | en | `QuickJS` | https://hentaikisu.com | `ky_hentaikisu_com_en` |
| 465 | HentaiKun | en | `QuickJS` | https://hentaikun.com | `mh_hentaikun_en` |
| 466 | HentaiLoop | all | `Declarative` | https://hentailoop.com | `ky_hentailoop_com_all` |
| 467 | HentaiManga | en | `madara` | https://hentaimanga.me | `ny_hentaimanga_me_en` |
| 468 | HentaiMode | es | `QuickJS` | https://hentaimode.com | `ky_hentaimode_com_es` |
| 469 | HentaiNexus | en | `QuickJS` | https://hentainexus.com | `mh_hentainexus_en` |
| 470 | HentaiPaw | all | `Declarative` | https://hentaipaw.com | `ky_hentaipaw_com_all` |
| 471 | HentaiPill | en | `QuickJS` | https://hentaipill.com | `ky_hentaipill_com_en` |
| 472 | HentaiRead | en | `Declarative` | https://hentairead.com | `ky_hentairead_com_en` |
| 473 | HentaiRead.io | en | `QuickJS` | https://hentairead.io | `mh_hentairead_io_en` |
| 474 | HentaiReader | es | `manga_themesia` | https://hentaireader.org | `ny_hentaireader_org_es` |
| 475 | HentaiRox | all, en, ja | `gallery_adults` | https://hentairox.com | `mh_hentairox_com_all` (+2) |
| 476 | HentaiRun | all, de, en, es, fr (+3) | `hentai_run` | https://hentairun.com | `mh_hentairun_com_all` (+7) |
| 477 | HentaiThai | th | `QuickJS` | https://hentaithai.com | `mh_hentaithaicom_th` |
| 478 | HentaiTnT | en | `QuickJS` | https://hentaitnt.net | `mh_hentaitnt_en` |
| 479 | HentaiTokyo | pt | `gattsu` | https://hentaitokyo.net | `ny_hentaitokyo_net_pt` |
| 480 | HentaiVNReal | vi | `QuickJS` | https://hentaivnreal.com | `mh_hentaivnreal_com_vi` |
| 481 | HentaiVNx | vi | `Declarative` | https://www.hentaivnx.com | `ky_hentaivnx_com_vi` |
| 482 | HentaiWebtoon | en | `madara` | https://hentaiwebtoon.com | `ny_hentaiwebtoon_com_en` |
| 483 | HentaiXComic | en | `madara` | https://hentaixcomic.com | `mh_hentaixcomic_com_en` |
| 484 | HentaiXDickgirl | en | `madara` | https://hentaixdickgirl.com | `mh_hentaixdickgirl_com_en` |
| 485 | HentaiXYuri | en | `madara` | https://hentaixyuri.com | `mh_hentaixyuri_com_en` |
| 486 | HentaiZap | all, de, en, es, fr (+3) | `gallery_adults` | https://hentaizap.com | `mh_hentaizap_com_all` (+7) |
| 487 | HentaiZone | fr | `madara` | https://hentaizone.xyz | `ny_hentaizone_xyz_fr` |
| 488 | Hentara | en | `Declarative` | https://hentara.com | `mh_hentara_com_en` |
| 489 | HERO'S Web | ja | `comici_viewer` | https://heros-web.com | `mh_heros_web_com_ja` |
| 490 | Hibon BL Scanlation | es | `QuickJS` | https://hibon-bl.blogspot.com | `mh_hibon_bl_blogspot_com_es` |
| 491 | Hijala | ar | `manga_themesia` | https://hijala.com | `mh_hijala_com_ar` |
| 492 | Hijala Scans | en | `iken` | https://en-hijala.com | `mh_en_hijala_com_en` |
| 493 | Hijalacom | ar | `manga_themesia` | https://hijala.com | `ny_hijala_com_ar` |
| 494 | Hikarinagi | zh | `Declarative` | https://www.hikarinagi.org | `ky_hikarinagi_org_zh` |
| 495 | HipercooL | pt | `Declarative` | https://lerhentais.com | `ky_hipercool_pt` |
| 496 | Hiperdex | en | `Declarative` | https://hiperdex.tv | `ky_hiperdex_tv_en` |
| 497 | Hive Scans | en | `Declarative` | https://hivetoons.org | `mh_hivetoons_org_en` |
| 498 | Hiveworks Comics | en | `Declarative` | https://hiveworkscomics.com | `ky_hiveworkscomics_com_en` |
| 499 | Hizo Manga | ar | `madara` | https://hizomanga.net | `mh_hizomanga_net_ar` |
| 500 | HM2D | en | `QuickJS` | https://doujindistrict.com | `mh_doujindistrict_com_en` |
| 501 | HManga | es | `QuickJS` | https://hmanga.asia | `mh_hmanga_es` |
| 502 | HNI-Scantrad | all | `pizza_reader` | https://hni-scantrad.net | `mh_hni_scantrad_net_all` |
| 503 | HniScantrad | fr | `pizza_reader` | https://hni-scantrad.net | `ny_hni_scantrad_net_fr` |
| 504 | HOLONOMETRIA | all | `QuickJS` | https://holoearth.com | `mh_holoearth_com_all` |
| 505 | Holotoon | id | `Declarative` | https://holodek.run | `ky_holodek_run_id` |
| 506 | Holy Scans | tr | `Declarative` | https://holyscans.com.tr | `mh_holyscans_com_tr_tr` |
| 507 | HOMOcdrs | es | `zeist_manga` | https://hmcdrscan.site | `ky_hmcdrscan_site_es` |
| 508 | HoneyManga | uk | `QuickJS` | https://honey-manga.com.ua | `ky_honeymanga_uk` |
| 509 | Honeytoon | all, de, en, es, fr (+2) | `Declarative` | https://honeytoon.com | `kys_honeytoon_com_all` (+6) |
| 510 | HongTraTeam | vi | `madara` | https://hongtrateam.com | `ky_hongtrateam_com_vi` |
| 511 | Honkai Impact 3rd | en | `QuickJS` | https://manga.honkaiimpact3.com | `mh_manga_honkaiimpact3_com_en` |
| 512 | Honto | ja | `Declarative` | https://honto.jp | `ky_honto_jp_ja` |
| 513 | Hora Hentai | pt | `QuickJS` | https://horahentai.com | `mh_horahentai_pt` |
| 514 | Hot Cabaret Scan | pt, pt-BR | `madara` | https://hotcabaretscan.com | `ky_hotcabaretscan_com_pt` (+1) |
| 515 | HotComics | en | `Declarative` | https://hotcomics.io | `ky_hotcomics_io_en` |
| 516 | House Of Otakus | es | `madara` | https://houseofotakusv2.xyz | `mh_houseofotakusv2_xyz_es` |
| 517 | HQ de Sexo | pt-BR | `QuickJS` | https://www.hqdesexo.com | `mh_hqdesexo_com_pt_` |
| 518 | Hunlight Comics | en | `madara` | https://hunlightcomics.com | `mh_hunlightcomics_com_en` |
| 519 | Hunters Scans | pt | `madara` | https://readhunters.xyz | `mh_readhunters_xyz_pt` |
| 520 | HunterXHunterScan | fr | `one_manga` | https://hunterxhunterscan.com | `ny_hunterxhunterscan_com_fr` |
| 521 | Hwago | id | `QuickJS` | https://01.hwago.com | `mh_01_hwago_com_id` |
| 522 | Hyakuro Translations | en | `QuickJS` | https://hyakuro.net | `mh_hyakuro_net_en` |
| 523 | Học Viện 2Ten | vi | `Declarative` | https://hv2tcomics.net | `ky_hv2tcomics_net_vi` |
| 524 | I Roved Out | en | `QuickJS` | https://www.irovedout.com | `mh_irovedout_en` |
| 525 | I Think I Like You | all | `QuickJS` | https://ithinkilikeyou.net | `mh_ithinkilikeyou_all` |
| 526 | I'm An Evil God | en | `QuickJS` | https://imanevilgod.com | `mh_imanevilgod_en` |
| 527 | Ichicomi | ja | `giga_viewer` | https://ichicomi.com | `mh_ichicomi_com_ja` |
| 528 | Ichijou Translations | es | `Declarative` | https://ichijoutranslations.com | `ky_ichijoutranslations_com_es` |
| 529 | Idol. gravureprincess .date | ja | `QuickJS` | https://idol.gravureprincess.date | `mh_idolgravureprincessdate_ja` |
| 530 | Ikiru | id | `natsu` | https://v1.ikiru.wtf | `ny_08_ikiru_wtf_id` |
| 531 | ILikeComix | en | `QuickJS` | https://ilikecomix.com | `mh_ilikecomix_en` |
| 532 | IMHentai | all, de, en, es, fr (+3) | `gallery_adults` | https://imhentai.xxx | `mh_imhentai_xxx_all` (+7) |
| 533 | InfinityScans | en | `Declarative` | https://infinityscans.org | `ky_infinityscans_org_en` |
| 534 | InfraFandub | es | `madara` | https://infrafandub.com | `ky_infrafandub_com_es` |
| 535 | IniOtaku | id | `zeist_manga` | https://www.iniotaku2.com | `mh_iniotaku2_com_id` |
| 536 | Inkapk | pt, pt-BR | `madara` | https://inkapk.net | `ky_inkapk_net_pt` (+1) |
| 537 | INKR | en | `Declarative` | https://comics.inkr.com | `ky_comics_inkr_com_en` |
| 538 | InkReads | en | `madara` | https://inkreads.com | `ny_inkreads_com_en` |
| 539 | INKRUSH | en, id | `QuickJS` | https://inkwelt.xyz | `mh_inkrush_site_en` (+1) |
| 540 | InManga | es | `QuickJS` | https://inmanga.com | `ky_inmanga_com_es` |
| 541 | Inmortal Scan | es | `madara` | https://scan-inmortal.com | `ky_scan_inmortal_com_es` |
| 542 | InsanosScan | es | `QuickJS` | https://insanoslibrary.com | `mh_insanosscan_es` |
| 543 | Instahentai | pt-BR | `QuickJS` | https://instahentai.com | `mh_instahentai_com_pt_` |
| 544 | Inu Manga | th | `manga_themesia` | https://www.inu-manga.net | `mh_inu_manga_net_th` |
| 545 | InuManga | th | `manga_themesia` | https://www.inu-manga.com | `ny_www_inu_manga_com_th` |
| 546 | Inventario Oculto | es | `madara` | https://inventariooculto.com | `mh_inventariooculto_com_es` |
| 547 | ItsYouRightManhua | en | `madara` | https://itsyourightmanhua.com | `ny_itsyourightmanhua_com_en` |
| 548 | Izanami Scans | id | `manga_themesia` | https://izanamiscans.my.id | `mh_izanamiscans_my_id_id` |
| 549 | J-N Books | ja | `comici_viewer` | https://comic.j-nbooks.jp | `mh_comic_j_nbooks_jp_ja` |
| 550 | J-Novel | en | `Declarative` | https://j-novel.club | `mh_j_novel_club_en` |
| 551 | Jago Dibuja | all | `QuickJS` | https://jagodibuja.com | `mh_jagodibuja_all` |
| 552 | Japscan (unoriginal) | fr | `Declarative` | https://japscan.st | `mh_japscan_st_fr` |
| 553 | JComic | zh | `Declarative` | https://jcomic.net | `ky_jcomic_zh` |
| 554 | Jeaz Scans | es | `Declarative` | https://lectorhub.j5z.xyz | `mh_lectorhub_j5z_xyz_es` |
| 555 | Jelly Comics | vi | `madara` | https://jellycomics.online | `mh_jellycomics_online_vi` |
| 556 | JenTranslation | es | `zeist_manga` | https://jentranslation11.blogspot.com | `mh_jentranslation11_blogspot_com_es` |
| 557 | Jestful | ja | `Declarative` | https://jestful.net | `mh_jestful_net_ja` |
| 558 | JiangzaiToon | tr | `madara` | https://jiangzaitoon.nl | `ny_jiangzaitoon_nl_tr` |
| 559 | Jinmangas | en | `madara` | https://mangafree.info | `mh_mangafree_info_en` |
| 560 | JJCOS | all | `QuickJS` | https://jjcos.com | `mh_jjcos_all` |
| 561 | Jmanga | ja | `manga_themesia` | https://jmanga.global | `ky_jmanga_ja` |
| 562 | Joymii Hub | all | `masonry` | https://www.joymiihub.com | `mh_joymiihub_com_all` |
| 563 | Juin Jutsu Team Reader | it | `fool_slide` | https://www.juinjutsureader.ovh | `mh_juinjutsureader_ovh_it` |
| 564 | Jump Rookie! | ja | `Declarative` | https://rookie.shonenjump.com | `kys_rookie_shonenjump_com_ja` |
| 565 | Jump Toon | ja | `Declarative` | https://jumptoon.com | `mh_jumptoon_com_ja` |
| 566 | Junmeitu | all | `QuickJS` | https://meijuntu.com | `mh_meijuntu_com_all` |
| 567 | JuraTempest | tr | `Declarative` | https://juratempe.st | `ky_juratempe_st_tr` |
| 568 | JustManga | en | `QuickJS` | https://justanime.to/manga | `emoe_justmanga_en` |
| 569 | K Manga | en | `Declarative` | https://kmanga.kodansha.com | `mh_kmanga_kodansha_com_en` |
| 570 | Kagane | en | `Declarative` | https://kagane.moe | `em_kagane_moe_en` |
| 571 | Kaguya | id | `Declarative` | https://01.kaguya.re | `ky_kaguya_id` |
| 572 | Kaiji Manga Online | en | `solo_manga` | https://w9.kaijimanga.com | `mh_w9_kaijimanga_com_en` |
| 573 | Kairatoon | tr | `Declarative` | https://kairatoon.net | `mh_kairatoon_net_tr` |
| 574 | Kaizen Scan | en | `keyoapp` | https://kaizenscan.com | `mh_kaizenscan_com_en` |
| 575 | KaliScans.org | en | `QuickJS` | https://kaliscans.org | `mh_kaliscans_org_en` |
| 576 | Kami Sama Explorer | pt | `QuickJS` | https://leitor.kamisama.com.br | `mh_leitor_kamisama_com_br_pt` |
| 577 | Kana Konoha (unoriginal) | fr | `Declarative` | https://kana-konoha.st | `mh_kana_konoha_st_fr` |
| 578 | Kanzenin | id | `manga_themesia` | https://kanzenin.info | `mh_kanzenin_info_id` |
| 579 | Kappa Beast | en | `QuickJS` | https://kappabeast.com | `mh_kappabeast_com_en` |
| 580 | KariKari | pt-BR | `Declarative` | https://karikari.app | `ky_karikari_app_pt_br` |
| 581 | Kawii Manga | ar | `Declarative` | https://kawaiimanga.org | `ky_kawii_manga_ar` |
| 582 | Kayn Scans | en | `QuickJS` | https://kaynscans.com | `mh_kaynscans_com_en` |
| 583 | KazeScans | tr | `QuickJS` | https://www.kazescans.com | `mh_kazescans_com_tr` |
| 584 | Kazoku Den | es | `madara` | https://www.kazokuden.com | `mh_kazokuden_com_es` |
| 585 | keenspot | en | `QuickJS` | https://twokinds.keenspot.com | `mh_keenspot_en` |
| 586 | Keikomik | id | `Declarative` | https://keikomik.net | `mh_keikomik_net_id` |
| 587 | Kemono | all | `kemono` | https://kemono.cr | `mh_kemono_cr_all` |
| 588 | Kemono Café | en | `QuickJS` | https://kemono.cafe | `mh_kemonocafe_en` |
| 589 | KenScans | en | `keyoapp` | https://kencomics.com | `ny_kencomics_com_en` |
| 590 | Kensscan | en | `QuickJS` | https://kensscan.com | `mh_kensscan_com_en` |
| 591 | KeroScans | en | `QuickJS` | https://keroscans.net | `mh_keroscans_en` |
| 592 | KillSixBillionDemons | en | `Declarative` | https://killsixbilliondemons.com | `mh_killsixbilliondemons_com_en` |
| 593 | KimiComi | ja | `comici_viewer` | https://kimicomi.com | `mh_kimicomi_com_ja` |
| 594 | King of Shojo | en | `manga_themesia` | https://kingofshojo.com | `mh_kingofshojo_com_en` |
| 595 | KingComiX | en | `QuickJS` | https://kingcomix.com | `mh_kingcomix_en` |
| 596 | KingdomScan | fr | `one_manga` | https://kingdomscan.com | `ny_kingdomscan_com_fr` |
| 597 | KingOfScans | en | `manga_themesia` | https://myshojo.com | `ny_myshojo_com_en` |
| 598 | KiraKira | vi | `QuickJS` | https://truyenkira.net | `ky_kirakira_vi` |
| 599 | Kiryuu | id | `natsu` | https://v7.kiryuu.to | `mh_v7_kiryuu_to_id` |
| 600 | KissLove | ja | `Declarative` | https://klz9.com | `ky_kisslove_ja` |
| 601 | KissManga | en | `madara` | https://kissmanga.in | `ny_kissmanga_in_en` |
| 602 | Kissmanga.in | en | `madara` | https://kissmanga.in | `mh_kissmanga_in_en` |
| 603 | Kitsune Dawn | en | `keyoapp` | https://kitsunedawn.com | `mh_kitsunedawn_com_en` |
| 604 | Kiutaku | all | `Declarative` | https://kiutaku.com | `ky_kiutaku_com_all` |
| 605 | KlikManga | id | `madara` | https://klikmanga.org | `mh_klikmanga_org_id` |
| 606 | Klmanga | ja | `Declarative` | https://klmanga.show | `mh_klmanga_show_ja` |
| 607 | Klto9 | ja | `Declarative` | https://klto9.com | `mh_klto9_com_ja` |
| 608 | Kmansin09 | ja | `QuickJS` | https://kmansin09.top | `mh_kmansin09_top_ja` |
| 609 | Kodansha | en | `Declarative` | https://kodansha.us | `mh_kodansha_us_en` |
| 610 | Kodoku Studio | all | `QuickJS` | https://kodokustudio.com | `ky_kodoku_studio_all` |
| 611 | KofiScans | id | `manga_themesia` | https://isekaikomik.com | `ny_isekaikomik_com_id` |
| 612 | Kokkokutei Scan KT | es | `zeist_manga` | https://kokkokuteisukyankt.blogspot.com | `mh_kokkokuteisukyankt_blogspot_com_es` |
| 613 | KokoMangas | en | `madara` | https://kokomangas.com | `mh_kokomangas_com_en` |
| 614 | Kombatch | id | `manga_themesia` | https://kombatch.cc | `mh_kombatch_cc_id` |
| 615 | Komiic | zh | `Declarative` | https://komiic.com | `ky_komiic_zh` |
| 616 | Komik AV | id | `QuickJS` | https://komikav.net | `mh_komikav_net_id` |
| 617 | Komik Dewasa Art | id | `manga_themesia` | https://komikdewasa.art | `mh_komikdewasa_art_id` |
| 618 | Komik Dewasak | id | `manga_themesia` | https://komikdewasa.mom | `mh_komikdewasa_mom_id` |
| 619 | Komik Next G Online | id | `QuickJS` | https://komiknextgonline.com | `mh_komiknextgonline_com_id` |
| 620 | Komik Station | id | `QuickJS` | https://komikstation.org | `mh_komikstation_org_id` |
| 621 | KomikDewasa.Online | id | `manga_themesia` | https://komikdewasa.art | `ny_komikdewasa_art_id` (+1) |
| 622 | Komikindo | id | `manga_themesia` | https://komikindo.click | `mh_komikindo_click_id` |
| 623 | KomikIndo.ch | id | `manga_themesia` | https://komikindo.ch | `ny_komikindo_ch_id` |
| 624 | Komikindo.live | id | `manga_themesia` | https://komikindo.live | `ny_komikindo_live_id` |
| 625 | KomikLokal | id | `manga_themesia` | https://komikmu.top | `ny_komikmu_top_id` |
| 626 | KomikMama | id | `manga_themesia` | https://komikmama.online | `ny_komikmama_online_id` |
| 627 | Komikmu | id | `manga_themesia` | https://komikmu.top | `mh_komikmu_top_id` |
| 628 | Komiko | fr | `QuickJS` | https://www.komiko.io | `mh_komiko_io_fr` |
| 629 | KomikPoi | id | `manga_themesia` | https://komikpoi.com | `kt_komikpoi_com_id` |
| 630 | KomikRealm | id | `QuickJS` | https://komikrealm.org | `mh_komikrealm_id` |
| 631 | KomikSay | id | `manga_themesia` | https://komiksay.info | `ny_komiksay_info_id` |
| 632 | KomikStation | id | `manga_themesia` | https://komikstation.org | `ny_komikstation_org_id` |
| 633 | Komiktap | id | `manga_themesia` | https://komiktap.info | `mh_komiktap_info_id` |
| 634 | Komiku | id | `manga_themesia` | https://komiku.org | `ny_komiku_org_id` |
| 635 | Komiku.com | id | `QuickJS` | https://01.komiku.asia | `mh_01_komiku_asia_id` |
| 636 | Komikzoid | id | `Declarative` | https://01.komikzoid.id | `ky_01_komikzoid_id_id` |
| 637 | Komiwa | es | `Declarative` | https://www.komiwa.net | `ky_komiwa_net_es` |
| 638 | Komix | en | `QuickJS` | https://komix.to | `mh_komix_to_en` |
| 639 | Koreli Manga | tr | `QuickJS` | https://korelimanga.com | `mh_korelimanga_com_tr` |
| 640 | Koreli Scans | tr | `manga_themesia` | https://www.nabicix.com | `mh_nabicix_com_tr` |
| 641 | KSGroupScans | en | `madara` | https://ksgroupscans.com | `mh_ksgroupscans_com_en` |
| 642 | Kuaikanmanhua | zh | `QuickJS` | https://www.kuaikanmanhua.com | `mh_kuaikanmanhua_zh` |
| 643 | Kumanga | es | `Declarative` | https://www.kumanga.com | `ky_kumanga_com_es` |
| 644 | KumaPoi | id | `manga_themesia` | https://kumapoi.cc | `ky_kumapoi_id` |
| 645 | Kumaraw | ja | `Declarative` | https://kumaraw.com | `ky_kumaraw_com_ja` |
| 646 | KumoPoi | id | `Declarative` | https://beta.kumopoi.com | `ky_kumopoi_id` |
| 647 | Kun Manga Online | en | `zin_manga_art` | https://www.kunmanga.online | `mh_kunmanga_online_en` |
| 648 | KunManga | en | `madara` | https://kunmanga.com | `ny_kunmanga_com_en` |
| 649 | KunManga.co.uk | en | `zin_manga_art` | https://www.kunmanga.co.uk | `mh_kunmanga_co_uk_en` |
| 650 | Kurage Bunch | ja | `giga_viewer` | https://kuragebunch.com | `mh_kuragebunch_com_ja` |
| 651 | KuraManga | en | `QuickJS` | https://kuramanga.com | `mh_kuramanga_com_en` |
| 652 | Kuro Manga | id | `manga_themesia` | https://kuromanga.id | `mh_kuromanga_id_id` |
| 653 | Kuroi Manga | tr | `QuickJS` | https://www.kuroimanga.site | `mh_kuroimanga_site_tr` |
| 654 | KuroMangas | pt-BR | `Declarative` | https://kuromangas.com | `ky_kuromangas_com_pt_br` |
| 655 | L'orange Team | vi | `QuickJS` | https://lorangeteam.art | `ky_lorangeteam_art_vi` |
| 656 | Lagoon Scans | en | `manga_themesia` | https://lagoonscans.com | `mh_lagoonscans_com_en` |
| 657 | LamiManga | th | `manga_themesia` | https://mangalami.com | `kt_mangalami_com_th` |
| 658 | LanorTrad | fr | `QuickJS` | https://lanortrad.com | `mh_lanortrad_fr` |
| 659 | Lapkzone | pt | `QuickJS` | https://lapkzone.com | `mh_lapkzone_pt` |
| 660 | Lava Scans | ar | `manga_themesia` | https://lavascans.com | `mh_lavascans_com_ar` |
| 661 | Lavinia Fansub | tr | `madara` | https://laviniafansub.my | `mh_laviniafansub_my_tr` |
| 662 | League of Legends | cs, de, el, en, es (+11) | `league_of_legends` | https://universe.leagueoflegends.com/cs_cz/comic | `mh_universe_leagueoflegends_com_cs` (+15) |
| 663 | Lector Asteria | es | `QuickJS` | https://visor.chifa-tong.online | `mh_visor_chifa_tong_online_es` |
| 664 | Lector Hentai | en | `manga_themesia` | https://lectorhentai.com | `ky_lectorhentai_com_en` |
| 665 | LectorJPG | es | `QuickJS` | https://visorjpg.lat | `ky_lectorjpg_es` |
| 666 | LectorManga | es | `madara` | https://lectormangaa.com | `ny_lectormangaa_com_es` |
| 667 | LectorManga.lat | es | `QuickJS` | https://lector-mangas.lat | `mh_lector_mangas_lat_es` |
| 668 | LectorMiau | es | `manga_themesia` | https://leemiau.com | `ny_leemiau_com_es` |
| 669 | LectorTMO (unoriginal) | es | `Declarative` | https://lectortmo.vip | `mh_lectortmo_vip_es` |
| 670 | LectorTmo.online (unoriginal) | es | `Declarative` | https://lectortmo.online | `ky_lectortmo_online_es` |
| 671 | LectorXD | es | `Declarative` | https://lectorxd.com | `ky_lectorxd_com_es` |
| 672 | LeerCapitulo | es | `QuickJS` | https://www.leercapitulo.co | `mh_leercapitulo_es` |
| 673 | LeerManhwas | es | `madara` | https://leermanhwas.com | `ky_leermanhwas_com_es` |
| 674 | Leitor Reverse | pt, pt-BR | `zeist_manga` | https://leitorreverse.blogspot.com | `ky_leitorreverse_blogspot_com_pt` (+1) |
| 675 | LeitorDeManga | pt | `madara` | https://leitordemangas.com | `ny_leitordemangas_com_pt` |
| 676 | Leitura Manga | pt | `Declarative` | https://leituramanga.net | `kys_leituramanga_net_pt` |
| 677 | Leitura Mangá | pt-BR | `Declarative` | https://leituramanga.net | `mh_leituramanga_net_pt_` |
| 678 | LekManga.org | ar | `madara` | https://lekmanga.org | `ny_lekmanga_org_ar` |
| 679 | LekMangaCom | ar | `madara` | https://lekmanga.site | `ny_lekmanga_site_ar` |
| 680 | Lelmanga | fr | `manga_themesia` | https://www.lelmanga.com | `mh_lelmanga_com_fr` |
| 681 | Lelscan-VF | fr | `Declarative` | https://www.lelscanfr.com | `mh_lelscanfr_com_fr` |
| 682 | lelscanfr.com | all | `QuickJS` | https://www.lelscanfr.com | `mdl_lelscanfr_com_all` |
| 683 | Lemoon | all | `Declarative` | https://lemoon.io | `mh_lemoon_io_all` |
| 684 | LepoyTL | id | `zeist_manga` | https://www.lepoytl.my.id | `mh_lepoytl_my_id_id` |
| 685 | Ler 999 | pt, pt-BR | `zeist_manga` | https://ler999.blogspot.com | `ky_ler999_blogspot_com_pt` (+1) |
| 686 | Lermangas | pt | `madara` | https://lermangas.me | `ny_lermangas_me_pt` |
| 687 | LewdManhwa | en | `Declarative` | https://lewdmanhwa.com | `ky_lewdmanhwa_com_en` |
| 688 | Lezhin | de, es, fr, th | `QuickJS` | https://www.lezhin.es | `mh_lezhin_es_es` (+3) |
| 689 | Lgbtics | en | `madara` | https://lgbtics.com | `mh_lgbtics_com_en` |
| 690 | LGBToon | en | `QuickJS` | https://lgbtoon.com | `mh_lgbtoon_en` |
| 691 | lHentai (unoriginal) | es | `QuickJS` | https://lhentai.com | `mh_lhentaiunoriginal_es` |
| 692 | LHTranslation | en | `madara` | https://lhtranslation.net | `mh_lhtranslation_net_en` |
| 693 | LianScans | id | `manga_themesia` | https://www.lianscans.com | `kt_lianscans_com_id` |
| 694 | Lightsaber Scanlation | id | `zeist_manga` | https://lsscanlation.blogspot.com | `mh_lsscanlation_blogspot_com_id` |
| 695 | Like-Manga.net | ar | `madara` | https://like-manga.net | `ny_like_manga_net_ar` |
| 696 | LikeManga | en | `Declarative` | https://mgread.io | `emoe_likemanga_en` |
| 697 | Lily Manga | en | `madara` | https://lilymanga.net | `ky_lilymanga_net_en` |
| 698 | Limon Manga | tr | `QuickJS` | https://limonmanga.com | `mh_limonmanga_com_tr` |
| 699 | Link-Manga.com | ar | `madara` | https://link-manga.com | `ny_link_manga_com_ar` |
| 700 | LinkManga | en | `madara` | https://linkmanga.com | `mh_linkmanga_com_en` |
| 701 | Little Tyrant | pt | `madara` | https://tiraninha.world | `mh_tiraninha_world_pt` |
| 702 | Lmtos | es | `madara` | https://lmtos.net | `ny_lmtos_net_es` |
| 703 | Loading Artist | en | `QuickJS` | https://loadingartist.com | `mh_loadingartist_com_en` |
| 704 | LoLoBun | en | `QuickJS` | https://www.lolobun.com | `mh_www_lolobun_com_en` |
| 705 | Loner TL | en | `zeist_manga` | https://loner-tl.blogspot.com | `loner_tl` |
| 706 | Loner Translations | ar | `zeist_manga` | https://loner-tl.blogspot.com | `mh_loner_tl_blogspot_com_ar` |
| 707 | LoppyToon | vi | `QuickJS` | https://loppytoonn.com | `ky_loppytoonn_com_vi` |
| 708 | Love4u | ja | `fm_reader` | https://love4u.net | `mh_love4u_net_ja` |
| 709 | Lovesjane Scans | en | `madara` | https://lovesjane.site | `mh_lovesjane_site_en` |
| 710 | luascans | en | `QuickJS` | https://luacomic.org | `mh_luacomic_org_en` |
| 711 | Luminare Translations | en | `Declarative` | https://luminaretranslations.com | `mh_luminaretranslations_com_en` |
| 712 | LumosKomik | id | `madara` | https://03.lumosgg.com | `ny_03_lumosgg_com_id` |
| 713 | Luna Scans | tr | `madara` | https://tuhafscans.com | `mh_tuhafscans_com_tr` |
| 714 | Luna Toons | en | `keyoapp` | https://lunatoons.net | `mh_lunatoons_net_en` |
| 715 | Lunar - Manga | en | `Declarative` | https://lunarx.to | `em_lunarx_to_en` |
| 716 | LunaScans | tr | `madara` | https://tuhafscans.com | `ny_tuhafscans_com_tr` |
| 717 | LuotTruyen | vi | `wp_comics` | https://luottruyen999.com | `ky_luottruyen999_com_vi` |
| 718 | LupiTeam | it | `pizza_reader` | https://lupiteam.net | `mh_lupiteam_net_it` |
| 719 | Lura Toon | pt-BR | `Declarative` | https://luratoons.net | `ky_luratoons_net_pt_br` |
| 720 | Luscious | all, de, en, es, fr (+6) | `QuickJS` | https://www.luscious.net | `mh_luscious_net_all` (+10) |
| 721 | LustToon | en | `Declarative` | https://lustoon.com | `ky_lusttoon_en` |
| 722 | Luvaholic | vi | `Declarative` | https://luvaholic.website | `ky_luvaholic_website_vi` |
| 723 | LuvEvaLand | vi | `Declarative` | https://luvevalandn1.co | `ky_luvevalandn1_co_vi` |
| 724 | Luvyaa | id | `manga_themesia` | https://v4.luvyaa.co | `mh_v6_luvyaa_co_id` (+1) |
| 725 | LuxManga | en | `QuickJS` | https://luxmanhwa.com | `mh_luxmanhwa_com_en` |
| 726 | LxManga.org (unoriginal) | vi | `QuickJS` | https://lxmanga.org | `mh_lxmanga_org_vi` |
| 727 | Lycan Toons | pt-BR | `Declarative` | https://lycantoons.com | `ky_lycantoons_com_pt_br` |
| 728 | Ma Brute | fr | `madara` | https://mabrute.com | `mh_mabrute_com_fr` |
| 729 | Madara Scans | en | `manga_themesia` | https://madarascans.com | `mh_madarascans_net_en` (+1) |
| 730 | MadaraDex | en | `madara` | https://madaradex.org | `mh_madaradex_en` |
| 731 | Madokami | en | `Declarative` | https://manga.madokami.al | `ky_madokami_en` |
| 732 | Magazine Pocket | ja | `Declarative` | https://pocket.shonenmagazine.com | `ky_pocket_shonenmagazine_com_ja` |
| 733 | MAGCOMI | ja | `giga_viewer` | https://magcomi.com | `mh_magcomi_com_ja` |
| 734 | Magical Translators | all | `guya` | https://mahoushoujobu.com | `mh_mahoushoujobu_com_all` |
| 735 | MagKan | ja | `comici_viewer` | https://kansai.mag-garden.co.jp | `mh_kansai_mag_garden_co_jp_ja` |
| 736 | Magus Manga | en | `iken` | https://magustoon.org | `mh_magustoon_org_en` |
| 737 | Mahouirexnohentaikarte | en | `QuickJS` | https://mahouirexnohentaikarte.com | `ky_mahouirexnohentaikarte_en` |
| 738 | Maid - Manga | id | `z_manga` | https://www.maid.my.id | `mh_maid_my_id_id` |
| 739 | Maid Scan | pt-BR | `Declarative` | https://empreguetes.wtf | `ky_empreguetes_wtf_pt_br` |
| 740 | Makimaaaaa | th | `manga_themesia` | https://makimaaaaa.com | `ny_makimaaaaa_com_th` |
| 741 | Manga 18x | en | `QuickJS` | https://manga18x.net | `mh_manga18x_net_en` |
| 742 | Manga Ai Land | ar | `zeist_manga` | https://manga-ai-land.blogspot.com | `mh_manga_ai_land_blogspot_com_ar` |
| 743 | Manga Bab | ar | `Declarative` | https://mangabab.com | `kys_mangabab_com_ar` |
| 744 | Manga Bahçesi | tr | `QuickJS` | https://mangabahcesi.com | `mh_mangabahcesi_com_tr` |
| 745 | Manga Ball | ar, bg, cs, da, de (+23) | `manga_ball` | https://mangaball.net | `mh_mangaball_net_ar` (+27) |
| 746 | Manga Can | id | `manga_themesia` | https://mangacanblog.com | `mh_mangacanblog_com_id` |
| 747 | Manga Club | ar, de, en, es, fr (+3) | `Declarative` | https://www.mangaclub.net | `mh_mangaclub_net_ar` (+7) |
| 748 | Manga Dass | en | `madara` | https://mangadass.com | `mh_mangadass_com_en` |
| 749 | Manga Demon | en | `Declarative` | https://demonicscans.org | `mh_demonicscans_org_en` |
| 750 | Manga District | en | `madara` | https://mangadistrict.com | `mh_mangadistrict_com_en` |
| 751 | Manga Eclipse | en | `madara` | https://mangaeclipse.com | `mh_mangaeclipse_com_en` |
| 752 | Manga Kingdom | ja | `Declarative` | https://comic.k-manga.jp | `ky_comic_k_manga_jp_ja` |
| 753 | Manga Koma | ja | `liliana` | https://mangakoma01.top | `mh_mangakoma01_top_ja` |
| 754 | Manga Kulesi | tr | `QuickJS` | https://mangakulesi.com | `mh_mangakulesi_com_tr` |
| 755 | Manga Kusu | tr | `manga_themesia` | https://mangakusu.com | `mh_mangakusu_com_tr` |
| 756 | Manga Kütüphanem | tr | `QuickJS` | https://mangakutuphanem.com | `mh_mangakutuphanem_tr` |
| 757 | Manga Livre Blog | pt, pt-BR | `Declarative, QuickJS` | https://mangalivre.blog | `kys_mangalivre_blog_pt` (+1) |
| 758 | Manga Livre.to | pt, pt-BR | `madara` | https://mangalivre.to | `ky_mangalivre_to_pt` (+1) |
| 759 | Manga Lotus (unoriginal) | all, en, ja, ko, zh | `manga_lotus` | https://mangalotus.com | `mh_mangalotus_com_all` (+4) |
| 760 | Manga Million | af, am, ar, as, be (+103) | `manga_million` | https://mangamillion.shueisha.co.jp | `mh_mangamillion_shueisha_co_jp_af` (+107) |
| 761 | Manga Mirai | en | `Declarative` | https://mangamirai.com | `emoe_manga_mirai_en` |
| 762 | Manga MTL | en | `Declarative` | https://mtlmanga.org | `ky_mtlmanga_org_en` |
| 763 | Manga Multi | ar, en, es, fr, pt-BR (+2) | `Declarative, QuickJS` | https://www.mangamulti.com | `mh_mangamulti_com_ar` (+6) |
| 764 | Manga NXY | pt-BR | `Declarative` | https://manganyx.com | `ky_manganyx_com_pt_br` |
| 765 | Manga Omega | all, en, es | `QuickJS` | https://mangaomega.com | `kys_mangaomega_com_all` (+2) |
| 766 | Manga One | ja | `Declarative` | https://manga-one.com | `ky_manga_one_com_ja` |
| 767 | Manga Online | pt, pt-BR | `Declarative, QuickJS` | https://mangaonline.love | `kys_mangaonline_love_pt` (+1) |
| 768 | Manga Origin | ar | `QuickJS` | https://teammangaorigin.blogspot.com | `mh_mangaorigin_ar` |
| 769 | MANGA Plus by SHUEISHA | de, en, es, fr, id (+4) | `manga_plus` | https://mangaplus.shueisha.co.jp | `mh_mangaplus_shueisha_co_jp_de` (+8) |
| 770 | MANGA Plus Creators by SHUEISHA | en, es | `manga_plus_creators` | https://mangaplus-creators.jp | `mh_mangaplus_creators_jp_en` (+1) |
| 771 | Manga Portalı | tr | `Declarative` | https://www.mangaportali.com | `ky_mangaportali_com_tr` |
| 772 | Manga Ruhu | tr | `madara` | https://ruhmanga.net | `ky_ruhmanga_net_tr` |
| 773 | Manga Saison | ja | `Declarative` | https://mechacomi.jp | `ky_mechacomi_jp_ja` |
| 774 | Manga SPA | ja | `comici_viewer` | https://mangaspa.nikkan-spa.jp | `mh_mangaspa_nikkan_spa_jp_ja` |
| 775 | Manga Starz | ar | `madara` | https://starzmanga.net | `mh_starzmanga_net_ar` |
| 776 | Manga Stop | pt-BR | `Declarative` | https://mangastop.net | `ky_mangastop_net_pt_br` |
| 777 | Manga Tales | ar | `Declarative` | https://www.mangatales.com | `ky_manga_tales_ar` |
| 778 | Manga Time Square | ja | `giga_viewer` | https://mangatime-square.com | `mh_mangatime_square_com_ja` |
| 779 | Manga Toshokan Z | ja | `QuickJS` | https://www.mangaz.com | `mh_mangatoshokanz_ja` |
| 780 | Manga Trend | en | `manga_themesia` | https://mangatrend.org | `mh_mangatrend_org_en` |
| 781 | Manga Tube | de | `Declarative` | https://manga-tube.me | `ky_manga_tube_me_de` |
| 782 | Manga TV | es | `manga_themesia` | https://mangatv.net | `mh_mangatv_es` |
| 783 | Manga UP! | en | `Declarative` | https://global.manga-up.com | `ky_global_manga_up_com_en` |
| 784 | Manga Xiao Si | zh | `Declarative` | https://www.jjmhw2.top | `mh_jjmhw2_top_zh` |
| 785 | Manga Zegra | ja | `comici_viewer` | https://manga-zegra.com | `mh_manga_zegra_com_ja` |
| 786 | Manga-5 | ja | `QuickJS` | https://manga-5.com | `mh_mangafive_ja` |
| 787 | MANGA-D | th | `Declarative` | https://manga-d.com | `kys_manga_d_com_th` |
| 788 | Manga-Lc | th | `madara` | https://manga-lc.net | `mh_manga_lc_net_th` |
| 789 | Manga-Leko.org | ar | `madara` | https://manga-leko.org | `ny_manga_leko_org_ar` |
| 790 | Manga-Lionz | ar | `madara` | https://manga-lionz.com | `ny_manga_lionz_com_ar` |
| 791 | Manga-Neko | th | `manga_themesia` | https://manga-neko.com | `mh_manga_neko_com_th` |
| 792 | Manga-Park | ja | `Declarative` | https://manga-park.com | `mh_manga_park_com_ja` |
| 793 | Manga-Scantrad | fr | `madara` | https://manga-scantrad.io | `mh_manga_scantrad_io_fr` |
| 794 | Manga-shi | ru | `Declarative` | https://manga-shi.org | `ky_manga_shi_org_ru` |
| 795 | Manga-Starz | ar | `madara` | https://manga-starz.net | `ny_manga_starz_net_ar` |
| 796 | Manga-TH.Net | th | `QuickJS` | https://manga-th.net | `mh_manga_th_net_th` |
| 797 | Manga-TR | tr | `Declarative` | https://manga-tr.com | `ky_manga_tr_com_tr` |
| 798 | Manga.uno | en | `QuickJS` | https://manga.uno | `ky_manga_uno_en` |
| 799 | MANGA/in/UA | uk | `Declarative` | https://manga.in.ua | `mh_manga_in_ua_uk` |
| 800 | Manga1000 | ja | `Declarative` | https://hachiraw.win | `mh_hachiraw_win_ja` |
| 801 | Manga168 | th | `manga_themesia` | https://manga168x.com | `ny_manga168x_com_th` |
| 802 | Manga18.Club | en | `manga18` | https://manga18.club | `mh_manga18_club_en` |
| 803 | Manga18.me | all, en | `madara` | https://manga18.me | `mh_manga18_me_all` (+1) |
| 804 | Manga18Free | en | `madara` | https://manga18free.com | `ky_manga18free_com_en` |
| 805 | Manga18fx | all, en | `madara` | https://manga18fx.com | `mh_manga18fx_com_all` (+1) |
| 806 | Manga18Fx | und | `madara` | https://manga18fx.com | `ny_manga18fx_com_und` |
| 807 | Manga1st | en | `madara` | https://manga1st.online | `ny_manga1st_online_en` |
| 808 | Manga689 | th | `manga_themesia` | https://manga689.com | `ny_manga689_com_th` |
| 809 | MangaBang Comics | ja | `comici_viewer` | https://comics.manga-bang.com | `mh_comics_manga_bang_com_ja` |
| 810 | Mangabat | en | `manga_box` | https://www.mangabats.com | `ky_mangabats_com_en` |
| 811 | MangaBay | en | `madara` | https://manga-bay.biz | `em_manga_bay_biz_en` |
| 812 | MangaBerri | en | `Declarative` | https://mangaberri.com | `em_mangaberri_com_en` |
| 813 | MangaBlackCat | th | `QuickJS` | https://mangablackcat.com | `mh_mangablackcat_th` |
| 814 | MangaBolt | en | `QuickJS` | https://mangabolt.com | `mh_mangabolt_com_en` |
| 815 | MangaBox | ja | `Declarative` | https://www.mangabox.me | `ky_mangabox_me_ja` |
| 816 | MangaBu | ja | `comici_viewer` | https://mangabu.jp | `mh_mangabu_jp_ja` |
| 817 | MangaBuddy | en | `QuickJS` | https://mangak.io | `mh_mangak_io_en` |
| 818 | MangaBuff | ru | `Declarative` | https://mangabuff.ru | `ky_mangabuff_ru_ru` |
| 819 | MangaCherri | en | `Declarative` | https://mangacherri.com | `mh_mangacherri_com_en` |
| 820 | Mangack | en | `QuickJS` | https://mangack.com | `mh_mangack_com_en` |
| 821 | MangaCloud | en | `QuickJS` | https://mangacloud.org | `ky_mangacloud_org_en` |
| 822 | MangaCrab | es | `madara` | https://mangacrab.org | `ny_mangacrab_org_es` |
| 823 | MangaCrazy | all, und | `madara` | https://mangacrazy.net | `mh_mangacrazy_net_all` (+1) |
| 824 | MangaDar | ar | `Declarative` | https://mangadar.com | `ky_mangadar_com_ar` |
| 825 | MangaDash | pt-BR | `Declarative` | https://mangadash.net | `ky_mangadash_net_pt_br` |
| 826 | MangaDE | en | `QuickJS` | https://mangade.io | `mh_mangade_io_en` |
| 827 | MangaDenizi | tr | `QuickJS` | https://mangadenizi.net | `mh_mangadenizi_net_tr` |
| 828 | MangaDex | all, ar, az, be, bg (+53) | `manga_dex_api` | https://mangadex.org | `mh_mangadex_org_all` (+57) |
| 829 | MangaDNA | all, en | `madara` | https://mangadna.com | `mh_mangadna_com_all` (+1) |
| 830 | MangaDoom | en | `Declarative` | https://manga-doom.com | `emoe_mangadoom_en` |
| 831 | MangaDop | id | `manga_themesia` | https://mangadop.net | `ny_mangadop_net_id` |
| 832 | Mangadot | en | `manga_dot` | https://mangadot.net | `em_mangadot_net_en` |
| 833 | Mangadraft (unoriginal) | fr | `Declarative` | https://mangadraft.st | `mh_mangadraft_st_fr` |
| 834 | MangaDrama | en | `QuickJS` | https://mangadrama.com | `mh_mangadrama_com_en` |
| 835 | Mangadusleri | tr | `Declarative` | https://mangadusleri.mom | `ky_mangadusleri_mom_tr` |
| 836 | MangaEclipse | en | `madara` | https://mangaeclipse.com | `ny_mangaeclipse_com_en` |
| 837 | MangaFast.net | en | `madara` | https://manhuafast.net | `ny_manhuafast_net_en` |
| 838 | MangaFire | en, es, es-419, fr, ja (+2) | `manga_fire` | https://mangafire.to | `mh_mangafire_to_en` (+6) |
| 839 | MangaFlame | ar | `manga_themesia` | https://mangaflame.com | `ny_mangaflame_com_ar` |
| 840 | MangaFlix | pt-BR | `Declarative` | https://mangaflix.net | `ky_mangaflix_net_pt_br` |
| 841 | MangaForFree | en | `madara` | https://mangaforfree.com | `ny_mangaforfree_com_en` |
| 842 | Mangaforfree.com | en | `madara` | https://mangaforfree.com | `mh_mangaforfree_com_en` |
| 843 | MangaForFree.net | all, en, ko | `madara` | https://mangaforfree.net | `mh_mangaforfree_net_all` (+2) |
| 844 | MangaFox | en | `Declarative` | https://fanfox.net | `ky_fanfox_net_en` |
| 845 | MangaFox.fun | en | `manga_hub` | https://mangafox.fun | `mh_mangafox_fun_en` |
| 846 | Mangafreak | en | `Declarative` | https://ww3.mangafreak.me | `mh_ww3_mangafreak_me_en` |
| 847 | MangaGeko | en | `QuickJS` | https://www.mgeko.cc | `mh_mgeko_cc_en` |
| 848 | MangaGG | en | `madara` | https://mangagg.com | `mh_mangagg_com_en` |
| 849 | Mangago | en | `QuickJS` | https://www.mangago.me | `mh_mangago_me_en` |
| 850 | MangaHentai | en | `madara` | https://mangahentai.me | `ny_mangahentai_me_en` |
| 851 | Mangahere | en | `QuickJS` | https://www.mangahere.cc | `mh_mangahere_cc_en` |
| 852 | MangaHere.onl | en | `manga_hub` | https://mangahere.onl | `mh_mangahere_onl_en` |
| 853 | MangaHome | en | `QuickJS` | https://www.mangahome.com | `mh_mangahome_com_en` |
| 854 | MangaHona | pl | `madara` | https://mangahona.pl | `ny_mangahona_pl_pl` |
| 855 | MangaHot | en | `madara` | https://mangahot.org | `mh_mangahot_org_en` |
| 856 | MangaHub | ar, en | `madara, manga_hub` | https://mangahub.io | `mh_mangahub_io_en` (+1) |
| 857 | Mangahub | ru | `QuickJS` | https://mangahub.ru | `mh_mangahub_ru_ru` |
| 858 | MangaHub.fr | fr | `madara` | https://mangahub.fr | `mh_mangahub_fr_fr` |
| 859 | MangaIsekaiThai | th | `madara` | https://www.mangaisekaithai.net | `mh_mangaisekaithai_net_th` |
| 860 | Mangakakalot | en | `manga_box` | https://www.mangagoku.com | `mh_mangagoku_com_en` |
| 861 | Mangakakalot.fun | en | `manga_hub` | https://mangakakalot.fun | `mh_mangakakalot_fun_en` |
| 862 | MangaKatana | en | `QuickJS` | https://mangakatana.com | `mh_mangakatana_com_en` |
| 863 | mangakatana.com | all | `Declarative` | https://mangakatana.com | `mdl_mangakatana_com_all` |
| 864 | Mangakawaii | fr | `Declarative` | https://www.mangakawaii.fr | `kys_mangakawaii_fr_fr` |
| 865 | MangaKimi | th | `manga_themesia` | https://www.mangakimi.com | `mh_mangakimi_com_th` |
| 866 | MangaKiss | en | `madara` | https://www.mangakiss.vip | `ny_mangakiss_vip_en` |
| 867 | MangaKita | id | `manga_themesia` | https://mangakita.id | `ny_mangakita_id_id` |
| 868 | MangaKoma01 | ja | `liliana` | https://mangakoma01.com | `kt_mangakoma01_com_ja` |
| 869 | MangaKomi | en | `madara` | https://mangakomi.io | `ny_mangakomi_io_en` |
| 870 | MangaKuro | ja | `QuickJS` | https://mangakuro.net | `kys_mangakuro_net_ja` |
| 871 | Mangalay | id | `QuickJS` | http://mangalay.blogspot.com | `mh_mangalay_id` |
| 872 | MangaLib | ru | `Declarative` | https://mangalib.me | `ky_mangalib_me_ru` |
| 873 | MangaLionz | ar | `madara` | https://manga-lionz.org | `mh_manga_lionz_org_ar` |
| 874 | MangaLix | en | `QuickJS` | https://mangalix.com | `mh_mangalix_com_en` |
| 875 | Mangalt | ja | `comici_viewer` | https://mangalt.jp | `mh_mangalt_jp_ja` |
| 876 | MangaMAC | tr | `Declarative` | https://mangamac.com | `mh_mangamac_com_tr` |
| 877 | MangaMachina | all, en, es | `QuickJS` | https://mangamachina.com | `kys_mangamachina_com_all` (+2) |
| 878 | MangaManiacs | en | `madara` | https://mangamaniacs.org | `mh_mangamaniacs_org_en` |
| 879 | MangaMee | ja | `Declarative` | https://manga-mee.jp | `ky_mangamee_ja` |
| 880 | MangaMeets | ja | `QuickJS` | https://manga-meets.jp | `mh_mangameets_ja` |
| 881 | MangaMelon | en | `QuickJS` | https://mangamelon.com | `ky_mangamelon_com_en` |
| 882 | MangaMen | ru | `Declarative` | https://mangamen.com | `ky_mangamen_com_ru` |
| 883 | MangaMikan | en | `Declarative` | https://mangamikan.com | `em_mangamikan_com_en` |
| 884 | Mangamo | en | `Declarative` | https://www.mangamo.com | `ky_mangamo_en` |
| 885 | MangaMoins | fr | `Declarative` | https://mangamoins.com | `ky_mangamoins_com_fr` |
| 886 | Manganato | en | `manga_box` | https://www.manganato.gg | `kt_natomanga_com_en` (+2) |
| 887 | Manganato.gg | en | `manga_box` | https://www.manganato.gg | `em_manganato_gg_en` |
| 888 | MangaNel | en | `manga_hub` | https://manganel.me | `mh_manganel_me_en` |
| 889 | MangaNo | ja | `QuickJS` | https://manga-no.com | `mh_mangano_ja` |
| 890 | MangaNova | fr | `Declarative` | https://www.manga-nova.com | `mh_manga_nova_com_fr` |
| 891 | MangaNow | en | `manga_themesia` | https://manganow.to | `mh_manganow_to_en` |
| 892 | MangaOneLove | ru | `madara` | https://mangaonelove.website | `ny_mangaonelove_website_ru` |
| 893 | MangaOni | es | `Declarative` | https://manga-oni.com | `ky_manga_oni_com_es` |
| 894 | MangaOnline.fun | en | `manga_hub` | https://mangaonline.fun | `mh_mangaonline_fun_en` |
| 895 | MangaOwl.io (unoriginal) | en | `madara` | https://mangaowl.io | `mh_mangaowl_io_en` |
| 896 | MangaPanda.onl | en | `manga_hub` | https://mangapanda.onl | `mh_mangapanda_onl_en` |
| 897 | MangaPark.tv (unoriginal) | en | `madara` | https://mangapark.tv | `mh_mangapark_tv_en` |
| 898 | MangaPill | en | `manga_pill` | https://mangapill.com | `mh_mangapill_en` |
| 899 | MangaPlaza | en | `Declarative` | https://mangaplaza.com | `ky_mangaplaza_com_en` |
| 900 | Mangaplexe | fr | `QuickJS` | https://www.mangaplexe.com | `mh_mangaplexe_fr` |
| 901 | Mangapoi | id | `z_manga` | https://mangapoi.io | `mh_mangapoi_io_id` |
| 902 | MangaPoisk | ru | `Declarative` | https://mangapoisk.me | `mh_mangapoisk_me_ru` |
| 903 | Mangarama | uk | `madara` | https://mangarama.com.ua | `mh_mangarama_com_ua_uk` |
| 904 | Mangaraw.best | ja | `Declarative` | https://mangaraw.best | `ky_mangaraw_best_ja` |
| 905 | Mangaraw.ink | ja | `Declarative` | https://mangaraw.ink | `mh_mangaraw_ink_ja` |
| 906 | MangaRaw4u | ja | `manga_themesia` | https://mangaraw4u.com | `em_mangaraw4u_com_ja` |
| 907 | MangaRawJP | ja | `Declarative` | https://mangarawjp.net | `mh_mangarawjp_net_ja` |
| 908 | MangaRead.org | en | `madara` | https://www.mangaread.org | `mh_mangaread_org_en` |
| 909 | MangaReader.site | en | `manga_hub` | https://mangareader.site | `mh_mangareader_site_en` |
| 910 | Mangaruu | ja | `Declarative` | https://mangaruu.com | `ky_mangaruu_com_ja` |
| 911 | Mangas Brasuka | pt-BR | `Declarative` | https://mangasbrasuka.org | `mh_mangasbrasuka_org_pt_` |
| 912 | Mangas No Sekai | es | `madara` | https://mangasnosekai.com | `mh_mangasnosekai_com_es` |
| 913 | Mangas Origines (unoriginal) | fr | `Declarative` | https://mangas-origines.st | `mh_mangas_origines_st_fr` |
| 914 | Mangas.in | es | `Declarative` | https://m440.in | `ky_mangas_in_es` |
| 915 | MangaScantrad.io | fr | `madara` | https://manga-scantrad.io | `ny_manga_scantrad_io_fr` |
| 916 | MangaScroll | en | `Declarative` | https://mangascroll.app | `emoe_mangascroll_en` |
| 917 | MangaSehri.com | tr | `madara` | https://manga-sehri.com | `ny_manga_sehri_com_tr` |
| 918 | MangaSehri.net | tr | `madara` | https://manga-sehri.net | `ny_manga_sehri_net_tr` |
| 919 | MangasNoSekai | es | `madara` | https://mangasnosekai.com | `ny_mangasnosekai_com_es` |
| 920 | MangasOrigines.fr | fr | `madara` | https://mangas-origines.fr | `ny_mangas_origines_fr_fr` |
| 921 | MangaSpark | ar | `madara` | https://sparkmanga.net | `mh_sparkmanga_net_ar` |
| 922 | Mangastash | en | `QuickJS` | https://mangastash.org | `mh_mangastash_org_en` |
| 923 | Mangastep | th | `manga_themesia` | https://mangastep.com | `mh_mangastep_com_th` |
| 924 | Mangasushi | en | `madara` | https://mangasushi.org | `mh_mangasushi_org_en` |
| 925 | Mangasusu | id | `manga_themesia` | https://mangasusuku.com | `mh_mangasusuku_com_id` |
| 926 | MangaSwat | ar | `Declarative` | https://meshmanga.com | `ky_meshmanga_com_ar` |
| 927 | MangaTale | id | `manga_themesia` | https://ikiru.one | `ny_ikiru_one_id` |
| 928 | MangaTaro | en | `QuickJS` | https://mangataro.org | `mh_mangataro_org_en` |
| 929 | MangaTek | ar | `Declarative` | https://mangatek.com | `ky_mangatek_com_ar` |
| 930 | Mangatellers | en | `fool_slide` | https://reader.mangatellers.gr | `mh_reader_mangatellers_gr_en` |
| 931 | MangaTik | ar | `Declarative` | https://mangatik.com | `kys_mangatik_com_ar` |
| 932 | MangaTilkisi | tr | `madara` | https://www.tilkiscans.com | `mh_tilkiscans_com_tr` |
| 933 | MangaToday | en | `manga_hub` | https://mangatoday.fun | `mh_mangatoday_fun_en` |
| 934 | MangaToon (Limited) | all | `Declarative` | https://mangatoon.mobi | `ky_mangatoon_limited_all` |
| 935 | MangaTop | und | `madara` | https://mangatop.org | `ny_mangatop_org_und` |
| 936 | Mangatown | en | `mangatown` | https://www.mangatown.com | `mh_mangatown_en` |
| 937 | MangaTuk | ar | `QuickJS` | https://mangatuk.com | `mh_mangatuk_com_ar` |
| 938 | MangaVault | es | `QuickJS` | https://mangavault.lat | `mh_mangavault_es` |
| 939 | mangaworld | it | `madara` | https://www.mangaworld.me | `mh_mangaworld_me_it` |
| 940 | mangaworldadult | it | `madara` | https://www.mangaworldadult.org | `mh_mangaworldadult_org_it` |
| 941 | MangaWOW | tr | `madara` | https://mangawow.org | `mh_mangawow_org_tr` |
| 942 | MangaWt.com | tr | `madara` | https://mangawt.com | `ny_mangawt_com_tr` (+1) |
| 943 | MangaYi | en | `QuickJS` | https://mangayi.com | `mh_mangayi_en` |
| 944 | MangaZodiac | vi | `madara` | https://mangazodiac.com | `ny_mangazodiac_com_vi` |
| 945 | Mangitto | tr | `Declarative` | https://mangtto.com | `ky_mangtto_com_tr` |
| 946 | MangoLibreria | es | `Declarative` | https://lectorfenix.com | `mh_lectorfenix_com_es` |
| 947 | Manhastro | pt | `QuickJS` | https://manhastro.net | `ny_manhastro_net_pt` |
| 948 | Manhatic | ar | `madara` | https://hentailek.com | `ny_manhatic_com_ar` |
| 949 | Manhatok | ar | `zeist_manga` | https://manhatok.blogspot.com | `mh_manhatok_blogspot_com_ar` |
| 950 | Manhua Plus | en | `madara` | https://manhuaplus.com | `mh_manhuaplus_com_en` |
| 951 | ManhuaBuddy | en | `Declarative` | https://manhuabuddy.com | `em_manhuabuddy_com_en` |
| 952 | ManhuaBug | th | `madara` | https://www.manhuabug.com | `mh_manhuabug_com_th` |
| 953 | ManhuaFast | en | `madara` | https://manhuafast.com | `ny_manhuafast_com_en` |
| 954 | ManHuaGui | zh | `QuickJS` | https://www.manhuagui.com | `mh_manhuagui_com_zh` |
| 955 | ManhuaHot | en | `madara` | https://manhuahot.com | `mh_manhuahot_com_en` |
| 956 | Manhuanext | en | `madara` | https://manhuanext.com | `mh_manhuanext_com_en` |
| 957 | ManhuaPlus (Unoriginal) | en | `liliana` | https://manhuaplus.org | `mh_manhuaplus_org_en` |
| 958 | manhuaplus.top | all | `Declarative` | https://manhuaplus.top | `mdl_manhuaplus_top_all` |
| 959 | ManhuaPlus.top | en | `QuickJS` | https://manhuaplus.top | `mh_manhuaplus_top_en` |
| 960 | ManhuaRMTL | en | `madara` | https://manhuarmtl.com | `em_manhuarmtl_com_en` |
| 961 | ManhuaThai | th | `madara` | https://www.manhuathai.com | `mh_manhuathai_com_th` |
| 962 | ManhuaTop | en | `QuickJS` | https://manhuatop.org | `mh_manhuatop_org_en` |
| 963 | Manhuaus | en | `madara` | https://manhuaus.club | `em_manhuaus_club_en` |
| 964 | ManhuaUS | en | `madara` | https://manhuaus.com | `mh_manhuaus_com_en` |
| 965 | Manhuauss | en | `madara` | https://manhua.us.com | `ny_manhua_us_com_en` |
| 966 | ManhuaZonghe | en | `madara` | https://www.manhuazonghe.com | `ny_www_manhuazonghe_com_en` |
| 967 | Manhwa Indo | id | `Declarative` | https://www.manhwaindo.my | `mh_manhwaindo_my_id` |
| 968 | Manhwa List | id | `manga_themesia` | https://m1.manhwalist.my.id | `mh_m1_manhwalist_my_id_id` |
| 969 | Manhwa Reads | en | `madara` | https://manhwareads.com | `ky_manhwareads_com_en` |
| 970 | Manhwa-Es | es | `madara` | https://manhwa-es.com | `ny_manhwa_es_com_es` |
| 971 | Manhwa-raw | all | `madara` | https://manhwa-raw.com | `mh_manhwa_raw_com_all` |
| 972 | Manhwa18 | en | `Declarative` | https://manhwa18.com | `mh_manhwa18_com_en` |
| 973 | Manhwa18.app | en | `madara` | https://manhwa18.xyz | `ny_manhwa18_xyz_en` |
| 974 | Manhwa18.cc | all, en, ko, und | `madara` | https://manhwa18.cc | `mh_manhwa18_cc_all` (+3) |
| 975 | Manhwa18.Net | en | `manhwa18_net` | https://manhwa18.net | `mh_manhwa18_net_en` |
| 976 | Manhwa18.org | en | `madara` | https://manhwa18.xyz | `ny_manhwa18_xyz_en` |
| 977 | Manhwa18.today | en | `madara` | https://www.manhwa18.today | `mh_manhwa18_today_en` |
| 978 | Manhwa18Dash | en | `Declarative` | https://manhwa18dash.com | `mh_manhwa18dash_com_en` |
| 979 | Manhwa18TX | en | `madara` | https://manhwa18tx.com | `ky_manhwa18tx_com_en` |
| 980 | Manhwa210 | en | `Declarative` | https://manhwa210.com | `mh_manhwa210_com_en` |
| 981 | Manhwa68 | en | `madara` | https://manhwa68.com | `ny_manhwa68_com_en` |
| 982 | ManhwaBreakup | th | `madara` | https://www.manhwabreakup.com | `mh_manhwabreakup_com_th` |
| 983 | ManhwaBuddy | en | `madara` | https://manhwabuddy.com | `ky_manhwabuddy_com_en` |
| 984 | ManhwaClan | en | `madara` | https://manhwaclan.com | `ny_manhwaclan_com_en` |
| 985 | ManhwaClub.net | all, en, ko | `madara` | https://manhwaclub.net | `ky_manhwaclub_net_all` (+2) |
| 986 | Manhwaddict | en | `madara` | https://manhwaddict.com | `ky_manhwaddict_com_en` |
| 987 | ManhwaDen | en | `madara` | https://www.manhwaden.com | `mh_manhwaden_com_en` |
| 988 | ManhwaDesu | id | `manga_themesia` | https://manhwadesu.im | `mh_manhwadesu_rest_id` (+1) |
| 989 | ManhwaFan | en | `zin_manga_art` | https://www.manhwafan.com | `mh_manhwafan_com_en` |
| 990 | ManhwaFull | en | `madara` | https://manhwafull.com | `ny_manhwafull_com_en` |
| 991 | ManhwaGalaxy | en | `madara` | https://manhwagalaxy.com | `ky_manhwagalaxy_com_en` |
| 992 | ManhwaH | en | `QuickJS` | https://manhwah.com | `ky_manhwah_com_en` |
| 993 | ManhwaHub | id | `madara` | https://manhwahub.to | `ny_manhwahub_to_id` |
| 994 | ManhwaHub.to | en | `madara` | https://manhwahub.to | `mh_manhwahub_to_en` |
| 995 | ManhwaIndo | id | `manga_themesia` | https://www.manhwaindo.my | `ny_www_manhwaindo_my_id` |
| 996 | ManhwaLand.baby (unoriginal) | id | `manga_themesia` | https://www.manhwaland.baby | `mh_manhwaland_baby_id` |
| 997 | ManhwaLand.mom | id | `Declarative` | https://link.manhwaland.land | `mh_link_manhwaland_land_id` |
| 998 | ManhwaLand.vip | id | `manga_themesia` | https://www.manhwaland.baby | `ny_www_manhwaland_baby_id` |
| 999 | ManhwaLatino | es | `madara` | https://manhwa-latino.com | `ny_manhwa_latino_com_es` |
| 1000 | Manhwalike | en | `Declarative` | https://manhwalike.com | `mh_manhwalike_com_en` |
| 1001 | ManhwaList.org | id | `manga_themesia` | https://isekaikomik.com | `ny_isekaikomik_com_id` |
| 1002 | ManhwaManhua | en | `madara` | https://manhwamanhua.com | `ny_manhwamanhua_com_en` |
| 1003 | Manhwanex | en | `madara` | https://manhwanex.com | `em_manhwanex_com_en` |
| 1004 | ManhwaOnline | en, es | `madara` | https://manhwa-online.com | `ky_manhwaonline_org_en` (+1) |
| 1005 | ManhwaRaw | und | `madara` | https://manhwa-raw.com | `ny_manhwa_raw_com_und` |
| 1006 | ManhwaRead | en | `Declarative` | https://manhwaread.com | `ky_manhwaread_com_en` |
| 1007 | ManhwaShot | es | `Declarative` | https://manhwashot.lat | `mh_manhwashot_lat_es` |
| 1008 | Manhwato | en | `Declarative` | https://manhwato.com | `em_manhwato_com_en` |
| 1009 | Manhwatop | en | `madara` | https://manhwatop.com | `mh_manhwatop_com_en` |
| 1010 | ManhwaUS | en | `madara` | https://manhwaus.net | `mh_manhwaus_net_en` |
| 1011 | ManhwaWeb | es | `QuickJS` | https://manhwaweb.com | `mh_manhwaweb_com_es` |
| 1012 | Manhwax | en | `manga_themesia` | https://manhwax.top | `ai_manhwax_top_en` |
| 1013 | ManhwaZ | en | `QuickJS` | https://manhwaz.cc | `ky_manhwaz_en` |
| 1014 | ManhwaZone | en | `Declarative` | https://manhwazone.com | `mh_manhwazone_com_en` |
| 1015 | Manta | en | `Declarative` | https://manta.net/en | `ky_manta_net_en` |
| 1016 | MantrazScan | es | `madara` | https://mantrazscan.co | `ny_mantrazscan_co_es` |
| 1017 | ManyToon.club | und | `madara` | https://manytoon.pro | `ny_manytoon_pro_und` |
| 1018 | ManyToon.me | en | `QuickJS` | https://manytoon.pro | `ny_manytoon_pro_en` (+1) |
| 1019 | Marmota | es | `madara` | https://marmota.me | `mh_marmota_me_es` |
| 1020 | MayoTune | all | `QuickJS` | https://mayochuu.xyz | `mh_mayochuu_xyz_all` |
| 1021 | Mecha Comic | ja | `Declarative` | https://mechacomic.jp | `ky_mechacomic_jp_ja` |
| 1022 | MeDamTruyen | vi | `QuickJS` | https://saytongtaii.site | `mh_saytongtaii_site_vi` |
| 1023 | MegaHentai | pt, pt-BR | `Declarative, QuickJS` | https://megahentai.biz | `kys_megahentai_biz_pt` (+1) |
| 1024 | MeHentai | vi | `madara` | https://mehentai.live | `ky_mehentai_live_vi` |
| 1025 | MeHentaiVN | vi | `wp_comics` | https://www.hentaivnx.autos | `ny_www_hentaivnx_autos_vi` |
| 1026 | Mehgazone | en | `Declarative` | https://mehgazone.com | `mh_mehgazone_com_en` |
| 1027 | MeiToon | en | `keyoapp` | https://meitoon.org | `mh_meitoon_org_en` |
| 1028 | Melapela Comics | es | `QuickJS` | https://melapelacomics.com | `mh_melapelacomics_es` |
| 1029 | Menudo Fansub | es | `fool_slide` | https://www.menudo-fansub.com | `ny_menudo_fansub_com_es` |
| 1030 | MeoSua | vi | `QuickJS` | https://meosua.org | `mh_meosua_org_vi` |
| 1031 | Merlin Manga | tr | `QuickJS` | https://merlinmanga.com | `mh_merlinmanga_com_tr` |
| 1032 | Merlin Scans | tr | `QuickJS` | https://merlintoon.net | `mh_merlintoon_net_tr` |
| 1033 | merlinshoujo.com | all | `QuickJS` | https://merlinshoujo.com | `mdl_merlinshoujo_com_all` |
| 1034 | Metart Hunter | all | `masonry` | https://www.metarthunter.com | `mh_metarthunter_com_all` |
| 1035 | MgKomik | id | `madara` | https://id.mgkomik.cc | `ny_id_mgkomik_cc_id` |
| 1036 | Mgread.io | en | `QuickJS` | https://mgread.io | `mh_mgread_io_en` |
| 1037 | MH1234 | zh | `QuickJS` | https://m.wmh1234.com | `ky_mh1234_zh` |
| 1038 | MHScans | es | `QuickJS` | https://mhscans.com | `mh_mhscans_com_es` |
| 1039 | Miau Scan | all, es, pt-BR | `manga_themesia` | https://leer.lectovela.com | `ky_leer_lectovela_com_all` (+2) |
| 1040 | MiHentai | id | `manga_themesia` | https://mihentai.com | `kt_mihentai_com_id` |
| 1041 | Mihentai | id | `manga_themesia` | https://mihentai.net | `mh_mihentai_net_id` |
| 1042 | Mikoroku | id | `zeist_manga` | https://www.mikoroku.com | `ny_www_mikoroku_com_id` |
| 1043 | Mikrokosmos Fansub | tr | `QuickJS` | https://mikrokosmos.fans | `ky_mikrokosmos_fansub_tr` |
| 1044 | Mikrokosmosfb | tr | `zeist_manga` | https://mikrokosmosfb.blogspot.com | `ny_mikrokosmosfb_blogspot_com_tr` |
| 1045 | MikuDoujin | th | `QuickJS` | https://miku-doujin.com | `mh_miku_doujin_com_th` |
| 1046 | MilaSub | tr | `madara` | https://millascan.com | `mh_millascan_com_tr` |
| 1047 | Milftoon | en | `Declarative` | https://milftoon.xxx | `ky_milftoon_en` |
| 1048 | MiMi | vi | `Declarative` | https://mimihentai.moe | `ky_mimihentai_moe_vi` |
| 1049 | MiMiHentai | vi | `Declarative` | https://mimihentai.net | `ky_mimihentai_net_vi` |
| 1050 | Minda Fansub | tr | `madara` | https://mindafansub.nl | `mh_mindafansub_nl_tr` |
| 1051 | MiniTwo Scan | pt | `madara` | https://minitwoscan.com | `mh_minitwoscan_com_pt` |
| 1052 | MiniTwoScan | pt | `madara` | https://minitwoscan.com | `ny_minitwoscan_com_pt` |
| 1053 | MirrorKomik | id | `Declarative` | https://mirrorkomik.info | `mh_mirrorkomik_info_id` |
| 1054 | MissKon | all | `QuickJS` | https://misskon.com | `mh_misskon_all` |
| 1055 | Mist Scans | en | `keyoapp` | https://mistscans.to | `mh_mistscans_to_en` |
| 1056 | Mitaku | all | `Declarative` | https://mitaku.net | `ky_mitaku_net_all` |
| 1057 | MKissa Manga | en | `Declarative` | https://mkissa.to | `em_mkissa_to_en` |
| 1058 | MoeTruyen | vi | `Declarative` | https://moetruyen.net | `ky_moetruyen_net_vi` |
| 1059 | Mokuro | ja | `Declarative` | https://mokuro.moe/catalog | `ky_mokuro_ja` |
| 1060 | Mono Manga | tr | `Declarative` | https://monomanga.com.tr | `kys_monomanga_com_tr_tr` |
| 1061 | Monochrome Scans | en | `QuickJS` | https://manga.d34d.one | `mh_manga_d34d_one_en` |
| 1062 | Monopoly Scan | es | `madara` | https://monopolymanhua.com | `mh_monopolymanhua_com_es` |
| 1063 | Monte Tai | pt-BR | `madara` | https://montetaiscanlator.xyz | `mh_montetaiscanlator_xyz_pt_` |
| 1064 | Moon Daisy Scans | tr | `manga_themesia` | https://moondaisyscans.pro | `mh_moondaisyscans_pro_tr` |
| 1065 | Mugiwaras Oficial | pt-BR | `Declarative` | https://mugiwarasoficial.org | `mh_mugiwarasoficial_org_pt_` |
| 1066 | MugiwarasOficial | pt | `madara` | https://mugiwarasoficial.com | `ny_mugiwarasoficial_com_pt` |
| 1067 | Muito Hentai | pt-BR | `QuickJS` | https://www.muitohentai.com | `ky_muitohentai_com_pt` |
| 1068 | Multporn | en | `QuickJS` | https://multporn.net | `mh_multporn_en` |
| 1069 | Mundo Hentai | pt-BR | `QuickJS` | https://mundohentaioficial.com | `mh_mundohentaioficial_com_pt_` |
| 1070 | Mundo Manhwa | es | `QuickJS` | https://mundomanhwa.com | `mh_mundomanhwa_com_es` |
| 1071 | MurimScan | en | `zeist_manga` | https://www.murimscans.site | `mh_murimscans_site_en` |
| 1072 | Music Book Japan | ja | `Declarative` | https://music-book.jp/oversea.html | `ky_music_book_japan_ja` |
| 1073 | MyAdultComics | en | `QuickJS` | https://myadultcomics.com | `mh_myadultcomics_com_en` |
| 1074 | MyComic | zh | `QuickJS` | https://mycomic.com | `mh_mycomic_com_zh` |
| 1075 | MyHentaiComics | en | `QuickJS` | https://myhentaicomics.com | `mh_myhentaicomics_en` |
| 1076 | MyHentaiGallery | en | `QuickJS` | https://myhentaigallery.com | `mh_myhentaigallery_en` |
| 1077 | MyHeroacAdemiaScan | fr | `one_manga` | https://myheroacademiascan.com | `ny_myheroacademiascan_com_fr` |
| 1078 | MyNimeku | id | `Declarative` | https://www.mynimeku.com | `mh_mynimeku_com_id` |
| 1079 | MyReadingComic | en | `madara` | https://myreadingcomic.com | `ky_myreadingcomic_com_en` |
| 1080 | MyReadingManga | all, ar, de, en, es (+9) | `Declarative, my_reading_manga` | https://myreadingmanga.info | `kys_myreadingmanga_info_all` (+13) |
| 1081 | MyShojo | en | `manga_themesia` | https://myshojo.com | `ny_myshojo_com_en` |
| 1082 | NakedPics | all | `QuickJS` | https://hotnakedwomen.com | `mh_hotnakedwomen_com_all` |
| 1083 | Nami Comic | ja | `comici_viewer` | https://namicomic.jp | `mh_namicomic_jp_ja` |
| 1084 | NamiComi | ar, bg, ca, cs, de (+22) | `nami_comi` | https://namicomi.com | `mh_namicomi_com_ar` (+26) |
| 1085 | NarasiNinja | id | `Declarative` | https://narasininja.net | `mh_narasininja_net_id` |
| 1086 | Natsu | id | `natsu` | https://natsu.one | `mh_natsu_one_id` |
| 1087 | Naver Webtoon | ko | `QuickJS` | https://comic.naver.com | `mh_comic_naver_com_ko` |
| 1088 | NavyTeam | vi | `QuickJS` | https://navyteams.com | `ky_navyteams_com_vi` |
| 1089 | Nebulosa Scan | pt, pt-BR | `madara` | https://nebulosascan.com | `ky_nebulosascan_com_pt` (+1) |
| 1090 | Neko Hentai | th | `Declarative` | https://neko-hentai.net | `ky_neko_hentai_net_th` |
| 1091 | NekoPost | th | `QuickJS` | https://www.nekopost.net | `ny_nekopost_net_th` |
| 1092 | NekoScans | es | `manga_themesia` | https://nekoproject.org | `ky_nekoproject_org_es` |
| 1093 | Neroxus | pt | `madara` | https://neroxus.com.br | `ny_neroxus_com_br_pt` |
| 1094 | NetTruyen | vi | `wp_comics` | https://nettruyenar.com | `ny_nettruyenar_com_vi` |
| 1095 | NetTruyenCO (unoriginal) | vi | `wp_comics` | https://nettruyenar.com | `mh_nettruyenar_com_vi` |
| 1096 | NetTruyenHE | vi | `wp_comics` | https://nettruyenhe.com | `ny_nettruyenhe_com_vi` |
| 1097 | NetTruyenS (unoriginal) | vi | `wp_comics` | https://nettruyen17s.com | `mh_nettruyen17s_com_vi` |
| 1098 | NetTruyenVie | vi | `wp_comics` | https://nettruyenvia.com | `ny_nettruyenvia_com_vi` |
| 1099 | NetTruyenViet (unoriginal) | vi | `wp_comics` | https://nettruyenviet10.com | `ky_nettruyenviet10_com_vi` |
| 1100 | NetTruyenX (unoriginal) | vi | `wp_comics` | https://nettruyenx.net | `mh_nettruyenx_net_vi` |
| 1101 | NetTruyenZZ (unoriginal) | vi | `QuickJS` | https://nettruyen.com.co | `mh_nettruyen_com_co_vi` |
| 1102 | NeuManga.xyz | id | `anime_bootstrap` | https://01.neumanga.id | `ny_neumanga_id_id` |
| 1103 | Newtoki (SBXH) | ko | `Declarative` | https://sbxh9.com | `ky_sbxh9_com_ko` |
| 1104 | NewXToon | ko | `QuickJS` | https://newxtoon5.com | `ky_newxtoon_ko` |
| 1105 | NexComic | en | `Declarative` | https://nexcomic.com | `mh_nexcomic_com_en` |
| 1106 | Nexus Mangás | pt-BR | `Declarative` | https://www.nexusmangas.com | `ky_nexusmangas_com_pt_br` |
| 1107 | Nexus Toons | pt-BR | `Declarative` | https://nexustoons.com | `ky_nexustoons_com_pt_br` |
| 1108 | NexusScanlation | es | `Declarative` | https://nexusscanlation.com | `mh_nexusscanlation_com_es` |
| 1109 | NgamenKomik | id | `zeist_manga` | https://ngamenkomik05.blogspot.com | `mh_ngamenkomik05_blogspot_com_id` |
| 1110 | Ngomik | id | `manga_themesia` | https://02.ngomik.cc | `ny_ngomik_asia_id` |
| 1111 | Ngomik (unoriginal) | id | `manga_themesia` | https://02.ngomik.cc | `mh_02_ngomik_cc_id` |
| 1112 | NhatTruyen | vi | `wp_comics` | https://nhattruyenqq.com | `mh_nhattruyenqq_com_vi` |
| 1113 | NhatTruyenVN | vi | `wp_comics` | https://nhattruyenqq.com | `ny_nhattruyenqq_com_vi` |
| 1114 | nHentai Yaoi | all | `madara` | https://nhentaiyaoi.com | `mh_nhentaiyaoi_com_all` |
| 1115 | nHentai.com (unoriginal) | all, ar, bg, ceb, cs (+14) | `hentai_hand` | https://nhentai.com | `mh_nhentai_com_all` (+18) |
| 1116 | NHentai.net | all | `gallery_adults` | https://nhentai.net | `ny_nhentai_net_all` |
| 1117 | NHentai.to | all | `QuickJS` | https://nhentai.to | `ny_nhentai_to_all` |
| 1118 | NHentai.xxx | all, en, ja, zh | `gallery_adults` | https://nhentai.xxx | `mh_nhentai_xxx_all` (+3) |
| 1119 | Niadd | en, es, pt-BR | `niadd` | https://br.niadd.com | `mh_br_niadd_com_pt_` (+2) |
| 1120 | nicelink (wolftoon) | en | `QuickJS` | https://wftoon240.com | `emoe_nicelink_wolftoon_en` |
| 1121 | Niceoppai | th | `QuickJS` | https://www.niceoppai.net | `mh_niceoppai_net_th` |
| 1122 | Nicomanga | ja | `Declarative` | https://nicomanga.com | `ky_nicomanga_ja` |
| 1123 | Nicovideo Seiga | ja | `Declarative` | https://sp.manga.nicovideo.jp | `ky_sp_manga_nicovideo_jp_ja` |
| 1124 | NihonKuni | ja | `fm_reader` | https://nihonkuni.com | `ky_nihonkuni_com_ja` |
| 1125 | Niji Translations | ar | `madara` | https://niji-translations.com | `mh_niji_translations_com_ar` |
| 1126 | Nikkangecchan | ja | `Declarative` | https://nikkangecchan.jp | `ky_nikkangecchan_jp_ja` |
| 1127 | NineGrid | ru | `Declarative` | https://9grid.cc | `mh_9grid_cc_ru` |
| 1128 | NineHentai | en | `QuickJS` | https://9hentai.so | `ky_9hentai_so_en` |
| 1129 | Ninekon | en | `Declarative` | https://www.dehentai.com/en | `emoe_ninekon_en` |
| 1130 | Ninja Scan | pt-BR | `madara` | https://ninjacomics.xyz | `mh_ninjacomics_xyz_pt_` |
| 1131 | NinjaComics | pt | `madara` | https://ninjacomics.xyz | `ny_ninjacomics_xyz_pt` |
| 1132 | Ninko Comics | en | `Declarative` | https://ninkocomics.com | `mh_ninkocomics_com_en` |
| 1133 | Nivera Fansub | tr | `madara` | https://niverafansub.dev | `mh_niverafansub_dev_tr` |
| 1134 | Nocturne Summer | pt | `QuickJS` | https://nocfsb.com | `mh_nocfsb_com_pt` |
| 1135 | NocturneSummer | pt | `madara` | https://nocfsb.com | `ny_nocfsb_com_pt` |
| 1136 | Nona Fansub | tr | `madara` | https://nonafansub.com | `mh_nonafansub_com_tr` |
| 1137 | Noromax | id | `manga_themesia` | https://noromax02.my.id | `mh_noromax02_my_id_id` |
| 1138 | Nortverse | en | `Declarative` | https://nortverse.com | `ky_nortverse_com_en` |
| 1139 | NovelCool | fr, pt-BR | `QuickJS` | https://br.novelcool.com | `mh_br_novelcool_com_pt_` (+1) |
| 1140 | NovelCrow | en | `madara` | https://novelcrow.com | `mh_novelcrow_com_en` |
| 1141 | NoxManga | pt-BR | `Declarative` | https://noxmangas.org | `ky_noxmangas_org_pt_br` |
| 1142 | NTR-Manga | th | `manga_themesia` | https://www.ntr-manga.net | `mh_ntr_manga_net_th` |
| 1143 | NtrManga | th | `manga_themesia` | https://www.ntr-manga.com | `kt_ntr_manga_com_th` |
| 1144 | Nude-Moon | ru | `Declarative` | https://nude-moon.org | `ky_nude_moon_org_ru` |
| 1145 | Nuvia Toon | en | `QuickJS` | https://nuviatoon.org | `mh_nuviatoon_en` |
| 1146 | Nux Scans | en | `QuickJS` | https://nuxscans-comics.blogspot.com | `mh_nuxscans_en` |
| 1147 | nyraxmanga.com | all | `manga_themesia` | https://nyraxmanga.com | `mdl_nyraxmanga_com_all` |
| 1148 | Nyx Scans | en | `iken` | https://nyxscans.com | `mh_nyxscans_com_en` |
| 1149 | O Translations | en | `Declarative` | https://otl.moe | `mh_otl_moe_en` |
| 1150 | OceComic | en | `QuickJS` | https://ocecomic.com | `mh_ocecomic_com_en` |
| 1151 | OctopusManga | en | `madara` | https://octopusmanga.com | `mh_octopusmanga_com_en` |
| 1152 | Oduto | ar | `QuickJS` | https://nb19u.blogspot.com | `mh_oduto_ar` |
| 1153 | Oglaf | en | `QuickJS` | https://www.oglaf.com | `mh_oglaf_com_en` |
| 1154 | Oh Joy Sex Toy | en | `Declarative` | https://www.ohjoysextoy.com | `mh_ohjoysextoy_com_en` |
| 1155 | Ohta Web Comic | ja | `Declarative` | https://webcomic.ohtabooks.com | `ky_webcomic_ohtabooks_com_ja` |
| 1156 | OkuToon | tr | `Declarative` | https://okutoon.net | `ky_okutoon_net_tr` |
| 1157 | Olympus Scanlation | es | `QuickJS` | https://olympusxyz.com | `ky_olympusxyz_com_es` |
| 1158 | Omega Scans | en | `QuickJS` | https://omegascans.org | `mh_omegascans_org_en` |
| 1159 | Omniscient Scan | es | `QuickJS` | https://omniscan.site | `mh_omniscan_site_es` |
| 1160 | Omoi | en | `Declarative` | https://www.omoi.com | `mh_omoi_com_en` |
| 1161 | One Piece Fans | all | `QuickJS` | https://one-piece-fans2.com | `mh_one_piece_fans2_com_all` |
| 1162 | One Punch Man Online | en | `QuickJS` | https://w21.1punchman.com | `mh_w21_1punchman_com_en` |
| 1163 | OneManga.info | en | `manga_hub` | https://onemanga.info | `mh_onemanga_info_en` |
| 1164 | OnePiece-Tube | de | `Declarative` | https://onepiece.tube | `mh_onepiece_tube_de` |
| 1165 | OnePunchManScan | fr | `one_manga` | https://onepunchmanscan.com | `ny_onepunchmanscan_com_fr` |
| 1166 | OneReader | pt | `Declarative` | https://onereader.net | `ky_onereader_pt` |
| 1167 | ONF MANGAS | es | `Declarative` | https://onfmangas.com | `ky_onfmangas_com_es` |
| 1168 | OniSaga | en | `Declarative` | https://onisaga.com | `em_onisaga_com_en` |
| 1169 | Only The Best Hentai | en | `QuickJS` | https://onlythebesthentai.com | `mh_onlythebesthentai_en` |
| 1170 | Only Yaoi Scan Trad | fr | `Declarative` | https://yaoi.only-yuri-scan-trad.fr | `ky_yaoi_only_yuri_scan_trad_fr_fr` |
| 1171 | Only Yuri Scan Trad | fr | `Declarative` | https://only-yuri-scan-trad.fr | `ky_only_yuri_scan_trad_fr_fr` |
| 1172 | Ono | fr | `Declarative` | https://www.ono.live | `ky_ono_live_fr` |
| 1173 | Opiatoon | tr | `madara` | https://opiatoon.shop | `mh_opiatoon_shop_tr` |
| 1174 | Orchisasia | en | `madara` | https://www.orchisasia.org | `mh_orchisasia_org_en` |
| 1175 | Orcku Mangas | es | `Declarative` | https://orckumangas.com | `ky_orckumangas_com_es` |
| 1176 | OreManga | th | `z_manga` | https://www.oremanga.net | `mh_oremanga_net_th` |
| 1177 | Ori Manga | tr | `Declarative` | https://orimanga.net | `ky_orimanga_net_tr` |
| 1178 | Orion Scans | en | `iken` | https://orion-scans.com | `mh_orion_scans_com_en` |
| 1179 | OriYami | en | `Declarative` | https://oriyami.com | `mh_oriyami_com_en` |
| 1180 | Ortega Scans | fr | `QuickJS` | https://ortegascans.fr | `ky_ortegascans_fr_fr` |
| 1181 | Ota Scans | id | `madara` | https://yurilab.top | `ky_ota_scans_id` |
| 1182 | OtakuAngel | tr | `QuickJS` | https://otakuangel.com | `mh_otakuangel_tr` |
| 1183 | Otakusic | vi | `QuickJS` | https://otakusic.com | `mh_otakusic_com_vi` |
| 1184 | Our Feel | ja | `giga_viewer` | https://ourfeel.jp | `mh_ourfeel_jp_ja` |
| 1185 | Outcats Scans | tr | `madara` | https://outcatscans.net | `mh_outcatscans_net_tr` |
| 1186 | Panda Suki | pt | `QuickJS` | https://pandasuki.net | `mh_pandasuki_net_pt` |
| 1187 | PandaToons | ko | `Declarative` | https://pandatoons.com | `ky_pandatoons_com_ko` |
| 1188 | Panomic | vi | `Declarative` | https://panomic.online | `ky_panomic_online_vi` |
| 1189 | Pantheon Scan | fr | `madara` | https://pantheon-scan.com | `mh_pantheon_scan_com_fr` |
| 1190 | PantheonScan.com | fr | `madara` | https://pantheon-scan.com | `ny_pantheon_scan_com_fr` |
| 1191 | Paradise BL | ar | `madara` | https://paradise-bl.com | `mh_paradise_bl_com_ar` |
| 1192 | Paradise Scans | en | `QuickJS` | https://paradisescans.com | `mh_paradisescans_com_en` |
| 1193 | Paradox Scans | tr | `Declarative` | https://paradoxscans.com | `ky_paradoxscans_com_tr` |
| 1194 | Paritehaber | en | `madara` | https://www.paritehaber.com | `mh_paritehaber_com_en` |
| 1195 | Pash Up! | ja | `Declarative` | https://pash-up.jp | `ky_pash_up_jp_ja` |
| 1196 | Patch Friday | en | `QuickJS` | https://patchfriday.com | `mh_patchfriday_com_en` |
| 1197 | Pati Manga | tr | `manga_themesia` | https://www.patimanga.com | `mh_patimanga_com_tr` |
| 1198 | PatiManga | tr | `manga_themesia` | https://www.patimanga.com | `ny_www_patimanga_com_tr` |
| 1199 | Pawchive | all | `kemono` | https://pawchive.pw | `mh_pawchive_pw_all` |
| 1200 | PeachBl | ar | `manga_themesia` | https://peach-bl.com | `ny_peach_bl_com_ar` |
| 1201 | Petrotechsociety | en | `madara` | https://www.petrotechsociety.org | `mh_petrotechsociety_org_en` |
| 1202 | Philia Scans | en | `madara` | https://philiascans.org | `ny_philiascans_org_en` |
| 1203 | Phoenix Scans | it | `pizza_reader` | https://www.phoenixscans.com | `mh_phoenixscans_com_it` |
| 1204 | Photos18 | all | `QuickJS` | https://www.photos18.com | `mh_photos18_all` |
| 1205 | PiaComic | ja | `comici_viewer` | https://piacomic.jp | `mh_piacomic_jp_ja` |
| 1206 | Picacomic | zh | `Declarative` | https://manhuabika.com | `ky_picacomic_zh` |
| 1207 | Piccoma | ja | `QuickJS` | https://piccoma.com | `mh_piccoma_ja` |
| 1208 | Piescans | tr | `Declarative` | https://piescans.com | `mh_piescans_com_tr` |
| 1209 | Pink Rosa | pt, pt-BR | `zeist_manga` | https://scanpinkrosa.blogspot.com | `ky_scanpinkrosa_blogspot_com_pt` (+1) |
| 1210 | Pink Sea Unicorn | pt-BR | `madara` | https://psunicorn.com | `ky_psunicorn_com_pt_br` |
| 1211 | Pix Hentai | id | `QuickJS` | https://pixhentai.com | `mh_pixhentai_com_id` |
| 1212 | Pixiv | en | `Declarative` | https://www.pixiv.net | `ky_pixiv_net_en` |
| 1213 | Pixiv Comic | ja | `Declarative` | https://comic.pixiv.net | `ky_pixiv_comic_ja` |
| 1214 | PizzariaScan | pt-BR | `Declarative` | https://pizzariacomics.com | `mh_pizzariacomics_com_pt_` |
| 1215 | Platinum Lily Scan | es | `QuickJS` | https://platinumlilyscan.com | `mh_platinumlilyscan_es` |
| 1216 | Playmate Hunter | all | `masonry` | https://pmatehunter.com | `mh_pmatehunter_com_all` |
| 1217 | Plot Twist No Fansub | es | `Declarative` | https://plotnofansub.com | `ky_plotnofansub_com_es` |
| 1218 | Pluma Comics | pt | `Declarative` | https://plumacomics.cloud/manutencao | `ky_pluma_comics_pt` |
| 1219 | Plumics | en | `plumics` | https://plumics.com | `ky_plumics_com_en` |
| 1220 | Point Zero Toons | pt, pt-BR | `Declarative, QuickJS` | https://kitsuneyako.com | `kys_kitsuneyako_com_pt` (+1) |
| 1221 | PointZero Toons | pt | `manga_themesia` | https://pointzerotoons.com | `ny_pointzerotoons_com_pt` |
| 1222 | PornComix | en | `QuickJS` | https://bestporncomix.com | `mh_bestporncomix_com_en` |
| 1223 | Pornhwaz | en | `madara` | https://www.pornhwaz.com | `mh_pornhwaz_com_en` |
| 1224 | Portal Yaoi | pt | `madara` | https://portalyaoi.com | `mh_portalyaoi_com_pt` |
| 1225 | Poseidon Scans | fr | `Declarative` | https://poseidon-scans.net | `ky_poseidon_scans_net_fr` |
| 1226 | ProComic | ar | `Declarative` | https://procomic.pro | `ky_procomic_pro_ar` |
| 1227 | Project Suki | all | `Declarative` | https://projectsuki.com | `mh_projectsuki_com_all` |
| 1228 | Punk Records | fr | `QuickJS` | https://punkrecordz.com | `mh_punkrecords_fr` |
| 1229 | QiScans | en | `Declarative` | https://qimanga.com | `mh_qimanga_com_en` |
| 1230 | Qtoon (unoriginal) | en, es, fr, pt-BR | `QuickJS` | https://qtoon.org | `mh_qtoon_en` (+3) |
| 1231 | Quadrinhos de Sexo | pt | `QuickJS` | https://www.quadrinhosdesexo.com | `mh_quadrinhosdesexo_pt` |
| 1232 | Questionable Content | en | `QuickJS` | https://www.questionablecontent.net | `mh_questionablecontent_net_en` |
| 1233 | Quả Anh Đào Cuteo | vi | `madara` | https://qadcuteo.cc | `ny_qadcuteo_cc_vi` |
| 1234 | Rackus | en | `manga_themesia` | https://rackusreads.com | `ky_rackusreads_com_en` |
| 1235 | RackusReads | en | `manga_themesia` | https://rackusreads.com | `ny_rackusreads_com_en` |
| 1236 | Rage Scans | en | `manga_themesia` | https://ragescans.com | `mh_ragescans_com_en` |
| 1237 | Ragna Scans | es | `QuickJS` | https://lector.ragnascan.xyz | `mh_lector_ragnascan_xyz_es` |
| 1238 | Ragnar Scans | tr | `Declarative` | https://ragnarscans2.com | `mh_ragnarscans2_com_tr` |
| 1239 | Ragnarok Scanlation | es | `madara` | https://ragnarokscanlation.org | `mh_ragnarokscanlation_org_es` |
| 1240 | RagnarokScan | es | `madara` | https://ragnarokscanlation.org | `ny_ragnarokscanlation_org_es` |
| 1241 | RaijinScans | fr | `madara` | https://raijin-scans.fr | `ny_raijin_scans_fr_fr` |
| 1242 | Rakuen Translations | es | `manga_themesia` | https://rakuentranslations.com | `mh_rakuentranslations_com_es` |
| 1243 | Randowiz | en | `QuickJS` | https://randowis.com | `mh_randowiz_en` |
| 1244 | Ranker-Manga | th | `QuickJS` | https://www.ranker-manga.com | `mh_ranker_manga_com_th` |
| 1245 | Ranoa | es | `QuickJS` | https://www.ranoa.lat | `mh_ranoa_es` |
| 1246 | Raven Scans | en | `manga_themesia` | https://ravenscans.org | `mh_ravenscans_org_en` |
| 1247 | RavenManga | es | `QuickJS` | https://raventard.xyz | `ky_ravenmanga_es` |
| 1248 | RavenScans | en | `manga_themesia` | https://ravenscans.org | `ny_ravenscans_org_en` |
| 1249 | Raw Manga | en | `Declarative` | http://ww19.mangaraw.org | `emoe_raw_manga_en` |
| 1250 | Raw UwU | ja | `raw_spa` | https://rawuwu.net | `mh_rawuwu_net_ja` |
| 1251 | Raw1001 | ja | `liliana` | https://raw1001.net | `mh_raw1001_net_ja` |
| 1252 | Raw18 | ja | `wp_comics` | https://raw18.chat | `mh_raw18_chat_ja` |
| 1253 | RawBaka | ja | `Declarative` | https://rawbaka.site | `mh_rawbaka_site_ja` |
| 1254 | Rawdevart.art | ja | `raw_spa` | https://rawdevart.art | `mh_rawdevart_art_ja` |
| 1255 | Rawfree | ja | `QuickJS` | https://rawfree.guru | `mh_rawfree_news_ja` |
| 1256 | RawINU | ja | `fm_reader` | https://rawinu.com | `mh_rawinu_com_ja` |
| 1257 | Rawkuma | ja | `natsu` | https://rawkuma.net | `mh_rawkuma_net_ja` |
| 1258 | RawLazy | ja | `QuickJS` | https://rawlazy.io | `mh_rawlazy_io_ja` |
| 1259 | RawNaver | ja | `Declarative` | https://rawnaver.com | `ky_rawnaver_com_ja` |
| 1260 | RawOtaku | en | `QuickJS` | https://rawotaku.com | `emoe_rawotaku_en` |
| 1261 | RawSakura | ja | `raw_spa` | https://rawsakura.org | `mh_rawsakura_org_ja` |
| 1262 | Read Berserk Manga | en | `manga_catalog` | https://readberserk.com | `mh_readberserk_com_en` |
| 1263 | Read Blue Lock Manga Online | en | `manga_catalog` | https://ww3.bluelockread.com | `mh_ww3_bluelockread_com_en` |
| 1264 | Read Comics Online | en | `mmrcms` | https://readcomicsonline.ru | `mh_readcomicsonline_ru_en` |
| 1265 | Read Fairy Tail & Edens Zero Manga Online | en | `manga_catalog` | https://ww9.readfairytail.com | `mh_ww9_readfairytail_com_en` |
| 1266 | Read Hindi Manga | hi | `Declarative` | https://readhindimanga.app | `mh_readhindimanga_app_hi` |
| 1267 | Read Ichi the Witch Manga Online | en | `manga_catalog` | https://ww2.readichithewitch.com | `mh_ww2_readichithewitch_com_en` |
| 1268 | Read Kagurabachi Manga Online | en | `manga_catalog` | https://ww2.readkagurabachimanga.com | `mh_ww2_readkagurabachimanga_com_en` |
| 1269 | Read Maid Sama Manga Online | en | `solo_manga` | https://w14.maid-sama.com | `mh_w14_maid_sama_com_en` |
| 1270 | Read Nanatsu no Taizai 7 Deadly Sins Manga Online | en | `manga_catalog` | https://ww8.read7deadlysins.com | `mh_ww8_read7deadlysins_com_en` |
| 1271 | Read One Piece Manga Online | en | `manga_catalog` | https://ww13.readonepiece.com | `mh_ww13_readonepiece_com_en` |
| 1272 | Read One-Punch Man Manga Online | en | `manga_catalog` | https://ww7.readopm.com | `mh_ww7_readopm_com_en` |
| 1273 | Read Solo Leveling Manga Manhwa Online | en | `manga_catalog` | https://ww4.readsololeveling.org | `mh_ww4_readsololeveling_org_en` |
| 1274 | Read The Beginning After The End Manga Online | en | `Declarative` | https://w22.thebeginningaftertheendmanga.com | `mh_w22_thebeginningaftertheendmanga_com_en` |
| 1275 | Read The Exiled Heavy Knight Manga Online | en | `solo_manga` | https://w4.theexiledheavyknight.com | `mh_w4_theexiledheavyknight_com_en` |
| 1276 | Read Vagabond Manga | en | `QuickJS` | https://readbagabondo.com | `mh_readbagabondo_com_en` |
| 1277 | readattackontitanshingekinokyojinmanga | en | `madara` | https://ww12.readsnk.com | `mh_ww12_readsnk_com_en` |
| 1278 | readchainsawmanmangaonline | en | `madara` | https://ww6.readchainsawman.com | `mh_ww6_readchainsawman_com_en` |
| 1279 | ReadComicsOnline.lol | en | `QuickJS` | https://readcomicsonline.lol | `mh_readcomicsonlinelol_en` |
| 1280 | Reader Store | ja | `QuickJS` | https://ebookstore.sony.jp | `mh_readerstore_ja` |
| 1281 | readjujutsukaisenmangaonline | en | `madara` | https://ww6.readjujutsukaisen.com | `mh_ww6_readjujutsukaisen_com_en` |
| 1282 | ReadKomik | en | `manga_themesia` | https://novelstreams.com | `ny_novelstreams_com_en` |
| 1283 | ReadManga | ru | `QuickJS` | https://b.zazaza.me | `mh_b_zazaza_me_ru` |
| 1284 | ReadManga18 | en | `madara` | https://readmanga18.com | `ky_readmanga18_com_en` |
| 1285 | ReadManhua (Broken) | en | `madara` | https://readmanhua.website | `ny_readmanhua_website_en` |
| 1286 | ReadNifTeam | it | `fool_slide` | https://read-nifteam.info | `ny_read_nifteam_info_it` |
| 1287 | ReadRealm | th | `Declarative` | https://readrealm.co | `ky_readrealm_co_th` |
| 1288 | readsakamotodaysmangaonline | en | `madara` | https://ww2.readsakadays.com | `mh_ww2_readsakadays_com_en` |
| 1289 | readtokyoghoulretokyoghoulmangaonline | en | `madara` | https://ww12.tokyoghoulre.com | `mh_ww12_tokyoghoulre_com_en` |
| 1290 | ReadToon | th | `Declarative` | https://readtoon.com | `ky_readtoon_com_th` |
| 1291 | ReaperTrans | th | `manga_themesia` | https://reapertrans.com | `mh_reapertrans_com_th` |
| 1292 | Rehanman | zh | `QuickJS` | https://rehanman.com | `mh_rehanman_zh` |
| 1293 | ReiManga | en | `QuickJS` | https://reimanga.net | `mh_reimanga_en` |
| 1294 | Reinbach Art | en | `QuickJS` | https://reinbachart.com | `mh_reinbach_en` |
| 1295 | Renascans | en | `manga_themesia` | https://renascans.net | `ky_renascans_net_en` |
| 1296 | Revistas e Quadrinhos | pt | `QuickJS` | https://revistasequadrinhos.com | `mh_revistasequadrinhos_pt` |
| 1297 | Revival Scans | en | `QuickJS` | https://www.revivalscans.com | `ky_revivalscans_com_en` |
| 1298 | RevolutionScantrad | fr | `manga_themesia` | https://www.manganimeden.net | `ny_revolutionscantrad_com_fr` |
| 1299 | ReYume | id | `QuickJS` | https://www.re-yume.my.id | `mh_re_yume_my_id_id` |
| 1300 | RF Dragon Scan | pt-BR | `Declarative` | https://rfdragonscan.net | `ky_rfdragonscan_net_pt_br` |
| 1301 | RichtoScan | es | `QuickJS` | https://r1.richtoon.top | `mh_r1_richtoon_top_es` |
| 1302 | RidiBooks | ko | `QuickJS` | https://ridibooks.com | `mh_ridibooks_com_ko` |
| 1303 | RimacomiPlus | ja | `comici_viewer` | https://rimacomiplus.jp | `mh_rimacomiplus_jp_ja` |
| 1304 | Rimu Scans | fr | `QuickJS` | https://rimu-scans.com | `mh_rimu_scans_com_fr` |
| 1305 | Rinko Comics | en | `Declarative` | https://rinkocomics.com | `mh_rinkocomics_com_en` |
| 1306 | RitharScans | en | `keyoapp` | https://ritharscans.com | `mh_ritharscans_com_en` |
| 1307 | Ritto | es | `Declarative` | https://ritto.cc | `ky_ritto_cc_es` |
| 1308 | RizzComic | en | `manga_themesia` | https://rizzfables.com | `ny_rizzfables_com_en` |
| 1309 | Rncalation | es | `Declarative` | https://rncalation.online | `ky_rncalation_online_es` |
| 1310 | Roads Team | vi | `madara` | https://nhaduong.com | `mh_nhaduong_com_vi` |
| 1311 | RocksManga | ar | `madara` | https://rocksmanga.com | `ny_rocksmanga_com_ar` |
| 1312 | Rokari Comics | en | `manga_themesia` | https://rokaricomics.com | `ny_rokaricomics_com_en` |
| 1313 | RokariComics | en | `manga_themesia` | https://rokaricomics.com | `mh_rokaricomics_com_en` |
| 1314 | Roku Hentai | all | `QuickJS` | https://rokuhentai.com | `mh_rokuhentai_com_all` |
| 1315 | Rolia Scan | en | `QuickJS` | https://roliascan.com | `mh_roliascan_com_en` |
| 1316 | RomantikManga | tr | `madara` | https://webtoonhatti.club | `ny_webtoonhatti_club_tr` (+1) |
| 1317 | Rose Squad Scans | en | `madara` | https://rosesquadscans.aishiteru.org | `mh_rosesquadscans_aishiteru_org_en` |
| 1318 | Roseveil | id | `Declarative` | https://roseveil.my.id | `mh_roseveil_my_id_id` |
| 1319 | Rosyscans | id | `manga_themesia` | https://rosyscans.com | `mh_rosyscans_com_id` |
| 1320 | Roxinha | pt-BR | `Declarative` | https://roxinha.online | `ky_roxinha_online_pt_br` |
| 1321 | Ruby Comics | en | `madara` | https://rubycomics.net | `mh_rubycomics_net_en` |
| 1322 | Rule34 | all | `QuickJS` | https://rule34.xxx | `ky_rule34_xxx_all` |
| 1323 | Rule34Comic | en | `Declarative` | https://rule34comic.party | `mh_rule34comic_party_en` |
| 1324 | RuriDragon Manga Online | en | `solo_manga` | https://w2.ruridragon.com | `mh_w2_ruridragon_com_en` |
| 1325 | Rùa Hấp Chanh Dây | vi | `madara` | https://ruahapchanhday2.com | `mh_ruahapchanhday2_com_vi` |
| 1326 | Rüya Manga | tr | `madara` | https://www.ruyamanga2.com | `mh_ruyamanga2_com_tr` |
| 1327 | S2Manga | en | `madara` | https://s2read.com | `mh_s2read_com_en` |
| 1328 | SACACHISPA | en | `QuickJS` | https://sacachispa.site | `mh_sacachispa_en` |
| 1329 | Saikai Scan | pt-BR | `Declarative` | https://housesaikai.net | `ky_housesaikai_net_pt_br` |
| 1330 | SakamotoDays | fr | `one_manga` | https://sakamotodays.fr | `ny_sakamotodays_fr_fr` |
| 1331 | SamuraiScan | es | `madara` | https://samuraiscan.com | `ny_samuraiscan_com_es` |
| 1332 | Sana Scans | en | `iken` | https://sanascans.com | `mh_sanascans_com_en` |
| 1333 | Sang Chanh Team | vi | `QuickJS` | https://sangchanhteam.com | `mh_sangchanhteam_com_vi` |
| 1334 | Sankaku Complex | all | `Declarative` | https://sankaku.app | `ky_sankaku_app_all` |
| 1335 | Sany Team | vi | `QuickJS` | https://teamsany.com | `mh_teamsany_com_vi` |
| 1336 | Sasangeyou | id | `manga_themesia` | https://sasangeyou.net | `mh_sasangeyou_net_id` |
| 1337 | Saturday Morning Breakfast Comics | en | `Declarative` | https://smbc-comics.com | `ky_smbc_comics_com_en` |
| 1338 | Say Comics | ar, de, en, es, fil (+6) | `QuickJS` | https://saycomic.com | `mh_saycomic_com_ar` (+10) |
| 1339 | SayHentai | vi | `Declarative` | https://sayhentai.cx | `mh_sayhentai_cx_vi` |
| 1340 | SayManhwa | all, ar, de, en, es (+9) | `QuickJS` | https://saycomic.com | `kys_saycomic_com_all` (+13) |
| 1341 | Saç Güzellik | tr | `madara` | https://www.sacguzellik.com | `mh_sacguzellik_com_tr` |
| 1342 | Scan Reader | fr | `Declarative` | https://scanreader.net | `ky_scanreader_net_fr` |
| 1343 | Scan VF | fr | `mmrcms` | https://www.scan-vf.net | `mh_scan_vf_net_fr` |
| 1344 | ScanBoruto | fr | `one_manga` | https://scanboruto.fr | `ny_scanboruto_fr_fr` |
| 1345 | ScanHentai.Menu | fr | `madara` | https://x-manga.org | `ny_x_manga_org_fr` |
| 1346 | ScanJujutsuKaisen | fr | `one_manga` | https://scanjujutsukaisen.com | `ny_scanjujutsukaisen_com_fr` |
| 1347 | SchaleNetwork | all | `Declarative` | https://niyaniya.moe | `ky_schalenetwork_all` |
| 1348 | Schlock Mercenary | en | `QuickJS` | https://www.schlockmercenary.com | `mh_schlockmercenary_com_en` |
| 1349 | Scythe Scans | en | `manga_themesia` | https://scythescans.com | `mh_scythescans_com_en` |
| 1350 | Seikowo | vi | `zeist_manga` | https://seikowo-app.blogspot.com | `ky_seikowo_vi` |
| 1351 | SeiManga | ru | `QuickJS` | https://1.seimanga.me | `mh_1_seimanga_me_ru` |
| 1352 | Sekte Komik | id | `Declarative` | https://01.sektekomik.id | `ky_01_sektekomik_id_id` |
| 1353 | SekteDoujin | id | `manga_themesia` | https://sektedoujin.cc | `ny_sektedoujin_cc_id` |
| 1354 | SelfManga | ru | `QuickJS` | https://1.selfmanga.live | `mh_1_selfmanga_live_ru` |
| 1355 | Sen Manga | ja | `QuickJS` | https://raw.senmanga.com | `mh_raw_senmanga_com_ja` |
| 1356 | Senkognito | ru | `Declarative` | https://senkuro.me | `ky_senkuro_me_ru` |
| 1357 | SeraphicDeviltry | all, en | `madara` | https://seraphic-deviltry.com | `ky_seraphic_deviltry_com_all` (+1) |
| 1358 | Serein Scan | tr | `manga_themesia` | https://sereinscan.com | `mh_sereinscan_com_tr` |
| 1359 | SereinScan | tr | `manga_themesia` | https://sereinscan.com | `ny_sereinscan_com_tr` |
| 1360 | Setsu Scans | en | `madara` | https://manga.saytsu.com | `ky_setsuscans_com_en` (+1) |
| 1361 | SetsuScans | en | `madara` | https://setsuscans.com | `ny_setsuscans_com_en` |
| 1362 | SexKomix2 | de, en, es, pt, ru | `sex_komix2` | https://sexkomix2.com | `mh_sexkomix2_com_de` (+4) |
| 1363 | Shadow Manga | es | `QuickJS` | https://shademanga.com | `ky_shadow_manga_es` |
| 1364 | Shadow Çeviri | tr | `QuickJS` | https://shadowceviri.blogspot.com | `mh_shadowceviri_blogspot_com_tr` |
| 1365 | ShadowMangas | es | `manga_themesia` | https://shadowmangas.com | `ny_shadowmangas_com_es` |
| 1366 | Shijie Scans | tr | `manga_themesia` | https://shijiescans.com | `mh_shijiescans_com_tr` |
| 1367 | Shinigami | id | `Declarative` | https://s1.shinigami.mx | `ky_shinigami_id` |
| 1368 | Shinobi Scans | it | `madara` | https://shinobiscans.com | `mh_shinobiscans_com_it` |
| 1369 | Shirakami | id | `manga_themesia` | https://shirakami.xyz | `ny_shirakami_xyz_id` |
| 1370 | Shiro Doujin | id | `z_manga` | https://shirodoujin.com | `mh_shirodoujin_com_id` |
| 1371 | ShiyuraSub | id | `QuickJS` | https://shiyurasub.blogspot.com | `mh_shiyurasub_blogspot_com_id` |
| 1372 | ShojoScans | en | `manga_themesia` | https://violetscans.org | `ny_violetscans_org_en` |
| 1373 | Shonen Jump+ | ja | `giga_viewer` | https://shonenjumpplus.com | `mh_shonenjumpplus_com_ja` |
| 1374 | Siikomik | id | `madara` | https://siikomik.com | `ky_siikomik_com_id` |
| 1375 | SilentQuill | en | `QuickJS` | https://silentquill.net | `mh_silentquill_net_en` |
| 1376 | Simply Hentai | de, en, es, fr, it (+5) | `simply_hentai` | https://www.simply-hentai.com | `mh_simply_hentai_com_de` (+9) |
| 1377 | Sinergia sin control | es | `QuickJS` | https://sinergiasincontrol.blogspot.com | `mh_sinergiasincontrol_es` |
| 1378 | SingManga | th | `manga_themesia` | https://www.sing-manga.com | `mh_sing_manga_com_th` |
| 1379 | SinhSieuSao | vi | `QuickJS` | https://sinhsieusao.com | `ky_sinhsieusao_vi` |
| 1380 | Siren Scans | en | `keyoapp` | https://sirenscans.net | `mh_sirenscans_net_en` |
| 1381 | Siyah Melek | tr | `Declarative` | https://siyahmelek.my | `ky_siyahmelek_my_tr` |
| 1382 | Sleepy Translations | en | `madara` | https://sleepytranslations.com | `mh_sleepytranslations_com_en` |
| 1383 | Slept Manga | tr | `Declarative` | https://sleptmanga.com.tr | `mh_sleptmanga_com_tr_tr` |
| 1384 | Slow Manga | th | `manga_themesia` | https://www.slow-manga.net | `mh_slow_manga_net_th` |
| 1385 | SnkScan | fr | `one_manga` | https://snkscan.com | `ny_snkscan_com_fr` |
| 1386 | SnscoeurTurkey | tr | `zeist_manga` | https://snscoeurturkey.blogspot.com | `ny_snscoeurturkey_blogspot_com_tr` |
| 1387 | SoaiCaComic | vi | `Declarative` | https://soaicacomic2.top | `mh_soaicacomic2_top_vi` |
| 1388 | Sobatmanku | id | `zeist_manga` | https://www.sobatmanku.my.id | `ny_sobatmanku_my_id_id` |
| 1389 | Soft Epsilon Scan | fr | `Declarative` | https://epsilonsoft.to | `ky_epsilonsoft_to_fr` |
| 1390 | Softkomik | id | `Declarative` | https://softkomik.app | `mh_softkomik_app_id` |
| 1391 | Solar and Sundry | en | `QuickJS` | https://sas-api.fly.dev | `mh_sas_api_fly_dev_en` |
| 1392 | Solaris Scans | fr | `Declarative` | https://solaris-scans.fr | `ky_solaris_scans_fr_fr` |
| 1393 | SoraRaw | ja | `Declarative` | https://soraraw.com | `ky_soraraw_com_ja` |
| 1394 | Soul Scans | id | `Declarative` | https://s2.soulscans.fit | `mh_s2_soulscans_fit_id` |
| 1395 | SoulScans | id | `manga_themesia` | https://soulscans.my.id | `ny_soulscans_my_id_id` |
| 1396 | Speed Manga | th | `manga_themesia` | https://speed-manga.com | `mh_speed_manga_com_th` |
| 1397 | Spicy Scan | es | `Declarative` | https://spicyseries.com | `mh_spicyseries_com_es` |
| 1398 | SpnManga | es | `QuickJS` | https://www.spnmanga.com | `mh_spnmanga_es` |
| 1399 | SpoilerPlus | ja | `Declarative` | https://spoilerplus.sc | `ky_spoilerplus_sc_ja` |
| 1400 | SpyFakku | en | `Declarative` | https://hentalk.pw | `ky_hentalk_pw_en` |
| 1401 | StellarSaber | ar | `manga_themesia` | https://stellarsaber.pro | `ny_stellarsaber_pro_ar` |
| 1402 | StoneScape | en | `QuickJS` | https://stonescape.xyz | `mh_stonescape_xyz_en` |
| 1403 | Stray Fansub | tr | `manga_themesia` | https://strayfansub.buzz | `mh_strayfansub_buzz_tr` |
| 1404 | StreameX (unoriginal) | en | `Declarative` | https://streamex.hn | `ky_streamex_hn_en` |
| 1405 | Submanhwa | es | `QuickJS` | https://submanhwa.com | `mh_submanhwa_es` |
| 1406 | Sugo Comics | ja | `Declarative` | https://nadeshiko-shoten.jp | `ky_nadeshiko_shoten_jp_ja` |
| 1407 | SuicaoDex | vi | `QuickJS` | https://suicaodex.com | `mh_suicaodex_com_vi` |
| 1408 | SummerToon | tr | `manga_themesia` | https://summertoons.org | `mh_summertoons_org_tr` |
| 1409 | Sunday Web Every | ja | `giga_viewer` | https://www.sunday-webry.com | `mh_sunday_webry_com_ja` |
| 1410 | Super Hentai | pt | `QuickJS` | https://superhentai.blog | `mh_superhentai_pt` |
| 1411 | SUPER MEGA | en | `QuickJS` | https://www.supermegacomics.com | `mh_www_supermegacomics_com_en` |
| 1412 | SuperDoujin | th | `madara` | https://www.superdoujin.org | `ny_www_superdoujin_org_th` |
| 1413 | SuperHQ | pt | `QuickJS` | https://www.superhq.net | `mh_superhq_pt` |
| 1414 | Sushi-Scan | fr | `manga_themesia` | https://sushiscan.net | `mh_sushiscan_net_fr` |
| 1415 | Sushiscan (unoriginal) | fr | `Declarative` | https://sushiscan.st | `mh_sushiscan_st_fr` |
| 1416 | SushiScan.fr | fr | `manga_themesia` | https://sushiscan.fr | `ny_sushiscan_fr_fr` |
| 1417 | SushiScan.Net | fr | `manga_themesia` | https://sushiscan.net | `ny_sushiscan_net_fr` |
| 1418 | Swarm | en, es, es-419, fr, id (+3) | `swarm` | https://swarm.ws | `mh_swarm_ws_en` (+7) |
| 1419 | SwordMangas | all, en, es | `QuickJS` | https://swordmangas.com | `kys_swordmangas_com_all` (+2) |
| 1420 | Swords Comic | en | `QuickJS` | https://swordscomic.com | `mh_swordscomic_en` |
| 1421 | Syosetu (Unoriginal) | ja | `Declarative` | https://syosetu.toys | `mh_syosetu_toys_ja` |
| 1422 | Taddy INK (Webtoons) | all | `QuickJS` | https://taddy.org | `mh_taddy_org_all` |
| 1423 | Taimu Mangas | pt-BR | `Declarative` | https://beta.taimumangas.com | `ky_beta_taimumangas_com_pt_br` |
| 1424 | TakeComic | ja | `comici_viewer` | https://takecomic.jp | `mh_takecomic_jp_ja` |
| 1425 | Tankou Hentai | pt, pt-BR | `madara` | https://tankouhentai.com | `ky_tankouhentai_com_pt` (+1) |
| 1426 | Tanuki-Manga | th | `manga_themesia` | https://www.tanuki-manga.net | `mh_tanuki_manga_net_th` |
| 1427 | TanukiManga | th | `manga_themesia` | https://www.tanuki-manga.com | `ny_www_tanuki_manga_com_th` |
| 1428 | Tapas | en | `tapas` | https://tapas.io | `mh_tapas_en` |
| 1429 | Tappytoon | en | `Declarative` | https://www.tappytoon.com/en | `ky_tappytoon_com_en` |
| 1430 | Tarot Scans | tr | `madara` | https://www.tarotscans.com | `mh_tarotscans_com_tr` |
| 1431 | Taurus Fansub | es | `madara` | https://lectortaurus.com | `mh_lectortaurus_com_es` |
| 1432 | TCB Scans | en | `tcb_scans` | https://tcbonepiecechapters.com | `mh_tcbscans_en` |
| 1433 | Team Lanh Lung | vi | `QuickJS` | https://lanhlungteam3.top | `mh_lanhlungteam3_top_vi` |
| 1434 | Team Shadowi | en | `Declarative` | https://www.team-shadowi.com | `mh_team_shadowi_com_en` |
| 1435 | Team X | ar | `Declarative` | https://olympustaff.com | `mh_olympustaff_com_ar` |
| 1436 | TemakiMangas | pt | `zeist_manga` | https://temakimangas.blogspot.com | `ny_temakimangas_blogspot_com_pt` |
| 1437 | Temple Scan | en | `Declarative` | https://templetoons.com | `mh_templetoons_com_en` |
| 1438 | TempleScan | en | `madara` | https://templescan.net | `em_templescan_net_en` |
| 1439 | Tenshi Manga | tr | `Declarative` | https://tenshimanga.com | `mh_tenshimanga_com_tr` |
| 1440 | ThaiManga | th | `manga_themesia` | https://www.thaimanga.net | `mh_thaimanga_net_th` |
| 1441 | The Blank | en | `Declarative` | https://theblank.net | `ky_theblank_net_en` |
| 1442 | The Draw Play | en | `QuickJS` | https://www.thedrawplay.com | `mh_thedrawplay_com_en` |
| 1443 | The Duck Webcomics | en | `QuickJS` | https://www.theduckwebcomics.com | `mh_theduckwebcomics_com_en` |
| 1444 | The Far Side | en | `Declarative` | https://www.thefarside.com | `ky_thefarside_com_en` |
| 1445 | The Girl from Random Chatting Manga Online | en | `QuickJS` | https://thegirlfromrandomchatting.com | `mh_thegirlfromrandomchattingmangaonline_en` |
| 1446 | The Hentai | en, pt-BR | `QuickJS` | https://en.thehentai.net | `mh_en_thehentai_net_en` (+1) |
| 1447 | The Interpretation of Shadows | en | `Declarative` | https://tioscomic.com | `mh_tioscomic_com_en` |
| 1448 | The Library of Ohara | all | `QuickJS` | https://thelibraryofohara.com | `mh_thelibraryofohara_all` |
| 1449 | The Order Of The Stick (OOTS) | en | `Declarative` | https://www.giantitp.com | `ky_giantitp_com_en` |
| 1450 | The Property of Hate | en | `QuickJS` | https://jolleycomics.com | `mh_jolleycomics_com_en` |
| 1451 | The Wandering Inn | en | `QuickJS` | https://webcomic.wanderinginn.com | `mh_webcomic_wanderinginn_com_en` |
| 1452 | TheGioiTruyen | vi | `Declarative` | https://thegioitruyen.vn | `ky_thegioitruyen_vn_vi` |
| 1453 | TheManga | id | `Declarative` | https://themanga.site | `ky_themanga_site_id` |
| 1454 | ThienThaiTruyen | vi | `QuickJS` | https://thienthaitruyen17.com | `mh_thienthaitruyen17_com_vi` |
| 1455 | Thunder Scans | en | `manga_themesia` | https://en-thunderscans.com | `mh_en_thunderscans_com_en` |
| 1456 | ThunderScans | ar | `manga_themesia` | https://lavascans.com | `ny_lavascans_com_ar` |
| 1457 | Tia Manhwa | pt, pt-BR | `madara` | https://tiamanhwa.com | `ky_tiamanhwa_com_pt` (+1) |
| 1458 | Tidal Scans | en | `Declarative` | https://tidalscans.com | `mh_tidalscans_com_en` |
| 1459 | TimelessToons | en | `keyoapp` | https://timelesstoons.net | `mh_timelesstoons_net_en` |
| 1460 | Timeline Comics | pt | `QuickJS` | https://timelinecomics.blogspot.com | `mh_timelinecomics_pt` |
| 1461 | Tinyview | en | `QuickJS` | https://tinyview.com | `mh_tinyview_com_en` |
| 1462 | TitanManga | tr | `madara` | https://titanmanga.com | `ny_titanmanga_com_tr` |
| 1463 | TMOHentai (unoriginal) | es | `Declarative` | https://tmohentai.app | `ky_tmohentai_app_es` |
| 1464 | TmoManhwa | es | `madara` | https://tmomanhwa.com | `ky_tmomanhwa_com_es` |
| 1465 | Tomilo-lib | ru | `QuickJS` | https://tomilo-lib.ru | `mh_tomilolib_ru` |
| 1466 | Tonari no Young Jump | ja | `giga_viewer` | https://tonarinoyj.jp | `mh_tonarinoyj_jp_ja` |
| 1467 | TonizuToon | tr | `QuickJS` | https://tonizu.top | `mh_tonizu_top_tr` |
| 1468 | Toomics | all, de | `Declarative, hotcomics` | https://global.toomics.com | `kys_global_toomics_com_all` (+1) |
| 1469 | Toomics (Only free chapters) | de, es, it, pt-BR, zh-Hans (+1) | `toomics` | https://global.toomics.com | `mh_global_toomics_com_de` (+5) |
| 1470 | ToomTam-Manga | th | `manga_themesia` | https://toomtam-manga.com | `mh_toomtam_manga_com_th` |
| 1471 | ToomtamManga | th | `manga_themesia` | https://toomtam-manga.com | `ny_toomtam_manga_com_th` |
| 1472 | Toon FR | fr | `madara` | https://toonfr.com | `mh_toonfr_com_fr` |
| 1473 | Toon-es | es | `madara` | https://toon-es.com | `mh_toon_es_com_es` |
| 1474 | Toon18x | en | `Declarative` | https://toon18x.com/en | `emoe_toon18x_en` |
| 1475 | ToonCubus | id | `zeist_manga` | https://www.tooncubus.top | `ny_www_tooncubus_top_id` |
| 1476 | TOONFLIX (ntk01) | en | `Declarative` | https://newtoki1.org | `emoe_toonflix_ntk01_en` |
| 1477 | ToonFr | fr | `madara` | https://toonfr.com | `ny_toonfr_com_fr` |
| 1478 | ToonGod | en | `madara` | https://www.toongod.org | `mh_toongod_org_en` |
| 1479 | ToonGod (Unoriginal) | en | `madara` | https://toongod.cc | `ky_toongod_cc_en` |
| 1480 | ToonGrab | en | `QuickJS` | https://toongrab.com | `mh_toongrab_com_en` |
| 1481 | ToonHey | en | `Declarative` | https://toonhey.com | `ky_toonhey_com_en` |
| 1482 | ToonHunter | th | `manga_themesia` | https://toonhunter.com | `mh_toonhunter_com_th` |
| 1483 | Toonily | en | `madara` | https://toonily.com | `mh_toonily_com_en` |
| 1484 | Toonizy | en | `madara` | https://toonizy.com | `mh_toonizy_com_en` |
| 1485 | Toonjai | th | `Declarative` | https://toonjai.com | `ky_toonjai_com_th` |
| 1486 | Toonkor | ko | `QuickJS` | https://015.toonkor.net | `ky_009_toonkor_net_ko` |
| 1487 | Toonkotsu | en | `QuickJS` | https://toonkotsu.com | `em_toonkotsu_com_en` |
| 1488 | ToonLook | all, en, zh | `Declarative` | https://toonlook.com | `mh_toonlook_com_all` (+2) |
| 1489 | ToonSpace | ar, de, en, es, fr (+8) | `toon_space` | https://toon.space | `mh_toon_space_ar` (+12) |
| 1490 | Toonsutra | bn, en, es, gu, hi (+7) | `toonsutra` | https://www.toonsutra.com | `mh_toonsutra_com_bn` (+11) |
| 1491 | Toontaku | tr | `QuickJS` | https://toontaku.com | `mh_toontaku_com_tr` |
| 1492 | ToonTop | en | `madtheme` | https://toontop.io | `ny_toontop_io_en` |
| 1493 | Toonx | en | `Declarative` | https://toonx.to | `mh_toonx_to_en` |
| 1494 | Toonz | en | `Declarative` | https://toonz.to | `em_toonz_to_en` |
| 1495 | Top Manhua | en | `madara` | https://mangatop.org | `mh_mangatop_org_en` |
| 1496 | Top Truyen | vi | `wp_comics` | https://www.toptruyenzone15.com | `mh_toptruyenzone15_com_vi` |
| 1497 | TopComicPorno | es | `madara` | https://topcomicporno.com | `mh_topcomicporno_com_es` (+1) |
| 1498 | TopManga | en | `QuickJS` | https://topmanga.world | `mh_topmanga_world_en` |
| 1499 | TopManhua.fan | en | `madara` | https://www.topmanhua.fan | `mh_topmanhua_fan_en` |
| 1500 | Toptoon | en | `Declarative` | https://global.toptoon.com | `ky_global_toptoon_com_en` |
| 1501 | Toptoon.net | zh | `QuickJS` | https://www.toptoon.net | `mh_toptoon_zh` |
| 1502 | TopTruyen | vi | `wp_comics` | https://www.toptruyentv11.com | `ny_www_toptruyentv11_com_vi` |
| 1503 | Tortuga Ceviri | tr | `madara` | https://tortugaceviri.com | `mh_tortugaceviri_com_tr` |
| 1504 | Tower Of God Manga Online | en | `QuickJS` | https://w85.thetowerofgod.com | `mh_w85_thetowerofgod_com_en` |
| 1505 | Traduções do Lipe | pt-BR | `zeist_manga` | https://traducoesdolipe.blogspot.com | `mh_traducoesdolipe_blogspot_com_pt_` |
| 1506 | Transfusions | en | `Declarative` | https://transfusionscomic.com | `mh_transfusionscomic_com_en` |
| 1507 | TritiniaScans | en | `madara` | https://tritinia.org | `mh_tritinia_org_en` |
| 1508 | TrManga | tr | `Declarative` | https://trmanga.com | `mh_trmanga_com_tr` |
| 1509 | trmanga.com | all | `Declarative` | https://trmanga.com | `mdl_trmanga_com_all` |
| 1510 | TrueManga | en | `madtheme` | https://comizy.io | `ny_mangamonk_com_en` |
| 1511 | Truyen18 | vi | `Declarative` | https://truyen18.co | `mh_truyen18_co_vi` |
| 1512 | TruyenGGVN | vi | `Declarative` | https://truyenggvn.com | `ky_truyenggvn_com_vi` |
| 1513 | TruyenHentaiz | vi | `QuickJS` | https://truyenhentaiz.net | `ky_truyenhentaiz_vi` |
| 1514 | TruyenQQ | vi | `Declarative` | https://truyenqqko.com | `ky_truyenqqko_com_vi` |
| 1515 | TruyenQQ VN | vi | `Declarative` | https://truyenqq.com.vn | `ky_truyenqq_com_vn_vi` |
| 1516 | TruyenTuoiTho | vi | `madara` | https://truyentuoitho.com | `mh_truyentuoitho_com_vi` |
| 1517 | TruyenTVN | vi | `Declarative` | https://truyentvn.net | `ky_truyentvn_vi` |
| 1518 | Truyện Hentai 18+ | vi | `QuickJS` | https://truyenhentai18.net | `ky_truyenhentai18_net_vi` |
| 1519 | Truyện tranh đam mỹ | vi | `madara` | https://truyentranhdammyy.site | `ky_truyentranhdammyy_site_vi` |
| 1520 | Tsundoku | pt | `manga_themesia` | https://tsundoku.com.br | `ny_tsundoku_com_br_pt` |
| 1521 | Tsundoku Traduções | pt, pt-BR | `manga_themesia` | https://tsundoku.com.br | `ky_tsundoku_com_br_pt` (+1) |
| 1522 | TuiTruyen | vi | `Declarative` | https://tuitruyen.top | `mh_tuitruyen_top_vi` |
| 1523 | TuSachXinhXinh | vi | `Declarative` | https://tusachxinhxinh12.online | `ky_tusachxinhxinh_vi` |
| 1524 | TuttoAnimeManga | it | `pizza_reader` | https://tuttoanimemanga.net | `mh_tuttoanimemanga_net_it` |
| 1525 | Twi4 | ja | `QuickJS` | https://sai-zen-sen.jp/comics/twi4 | `mh_twi4_ja` |
| 1526 | Twicomi | all | `QuickJS` | https://twicomi.com | `mh_twicomi_all` |
| 1527 | Türkçe Manga Oku | tr | `madara` | https://trmangaoku.com | `mh_trmangaoku_com_tr` |
| 1528 | U-NEXT | ja | `Declarative` | https://video.unext.jp | `ky_video_unext_jp_ja` |
| 1529 | Uchuujin Projects | es | `QuickJS` | https://uchuujinmangas.com | `mh_uchuujinmangas_com_es` |
| 1530 | UnderTranslations | es | `QuickJS` | https://undertranslations.com | `mh_undertranslations_com_es` |
| 1531 | UniComics | ru | `QuickJS` | https://unicomics.ru | `mh_unicomics_ru` |
| 1532 | Univers Otaku (unoriginal) | fr | `Declarative` | https://univers-otaku.st | `mh_univers_otaku_st_fr` |
| 1533 | Universo Hentai | pt | `QuickJS` | https://universohentai.com | `mh_universohentai_com_pt` |
| 1534 | Up-Manga | th | `manga_themesia` | https://www.up-manga.com | `ai_up_manga_com_th` |
| 1535 | Utsukushii | bg | `mmrcms` | https://utsukushii-bg.com | `mh_utsukushii_bg_com_bg` |
| 1536 | uzaymanga.com | all | `QuickJS` | https://uzaymanga.com | `mdl_uzaymanga_com_all` |
| 1537 | V2PH | all | `Declarative` | https://www.v2ph.com | `ky_v2ph_com_all` |
| 1538 | Valir Scans | en | `QuickJS` | https://valirscans.org | `mh_valirscans_org_en` |
| 1539 | VCP | es | `Declarative` | https://vercomicsporno.com | `ky_vercomicsporno_com_es` |
| 1540 | Ver Manhwas | es | `madara` | https://vermanhwa.com | `mh_vermanhwa_com_es` |
| 1541 | vgperson | en | `QuickJS` | https://vgperson.com | `ky_vgperson_en` |
| 1542 | ViHentai | vi | `QuickJS` | https://vi-hentai.moe | `mh_vi_hentai_moe_vi` |
| 1543 | VinaHentai | vi | `QuickJS` | https://vinahentai.love | `mh_vinahentai_love_vi` |
| 1544 | VinlandSaga | fr | `one_manga` | https://vinlandsaga.fr | `ny_vinlandsaga_fr_fr` |
| 1545 | Vinnie Veritas - CCC | en | `QuickJS` | https://ccc.vinnieveritas.com | `mh_ccc_vinnieveritas_com_en` |
| 1546 | Violet Scans | en | `manga_themesia` | https://violetmanga.com | `ky_violetmanga_com_en` |
| 1547 | Vision Haze | en | `Declarative` | https://www.visionhaze.com | `ky_visionhaze_com_en` |
| 1548 | VisorManga (unoriginal) | es | `QuickJS` | https://visormanga.com | `mh_visormangaunoriginal_es` |
| 1549 | Visual Ikigai | es | `hean_cms` | https://ikigaimangas.com | `ny_ikigaimangas_com_es` |
| 1550 | ViTruyen | vi | `Declarative` | https://vitruyen1.com | `ky_vitruyen1_com_vi` |
| 1551 | Vixen Logic | en | `QuickJS` | https://www.vixenlogic.com | `mh_vixenlogic_com_en` |
| 1552 | VIZ Shonen Jump | en | `Declarative` | https://www.viz.com | `mh_viz_com_en` |
| 1553 | VMP | es | `Declarative` | https://vermangasporno.com | `mh_vermangasporno_com_es` |
| 1554 | VoraToon | id | `Declarative` | https://voratoon.co | `ky_voratoon_id` |
| 1555 | Vortex Scans | en | `iken` | https://vortexscans.org | `ky_vortexscans_org_en` |
| 1556 | Voyce.Me | en | `QuickJS` | https://www.voyce.me | `mh_voyceme_en` |
| 1557 | VyManga | en | `Declarative` | https://mangavyvy.com | `em_mangavyvy_com_en` |
| 1558 | VyvyManga | en | `Declarative` | https://mangavyvy.net | `ky_mangavyvy_net_en` |
| 1559 | Walpurgi Scan | it | `manga_themesia` | https://www.walpurgiscan.it | `mh_walpurgiscan_it_it` |
| 1560 | WalpurgiScan | it | `manga_themesia` | https://www.walpurgiscan.it | `ny_www_walpurgiscan_it_it` |
| 1561 | WaManga | ru | `QuickJS` | https://wamanga.ru | `mh_wamanga_ru` |
| 1562 | War For Rayuba | en | `Declarative` | https://xrabohrok.github.io/WarMap | `ky_war_for_rayuba_en` |
| 1563 | Webcomics | en, es, fr, id, pt | `webcomics` | https://webcomicsapp.com | `mh_webcomicsapp_com_en` (+4) |
| 1564 | Webdex Scans | en | `QuickJS` | https://webdexscans.com | `mh_webdexscans_com_en` |
| 1565 | WebDexScans | en | `madara` | https://webdexscans.com | `ny_webdexscans_com_en` |
| 1566 | Webnex | en | `Declarative` | https://webnex.cc | `em_webnex_cc_en` |
| 1567 | WebNovel | en | `QuickJS` | https://www.webnovel.com | `mh_webnovel_en` |
| 1568 | Webtoon Hatti | tr | `madara` | https://webtoonhatti.club | `mh_webtoonhatti_club_tr` |
| 1569 | Webtoon.xyz | en | `madara` | https://www.webtoon.xyz | `ny_www_webtoon_xyz_en` |
| 1570 | WebtoonClub | en | `QuickJS` | https://webtoonclub.com | `mh_webtoonclub_en` |
| 1571 | Webtoonia | tr | `QuickJS` | https://webtoonia.fun | `mh_webtoonia_fun_tr` |
| 1572 | WebtoonLib | en | `Declarative` | https://webtoonlib.to | `mh_webtoonlib_to_en` |
| 1573 | WebtoonOku | tr | `QuickJS` | https://webtoonoku.org | `mh_webtoonoku_tr` |
| 1574 | Webtoons.com | all, de, en, es, fr (+3) | `Declarative, webtoons` | https://www.webtoons.com | `kys_webtoons_com_all` (+7) |
| 1575 | WebtoonScan | en | `madara` | https://webtoonscan.com | `mh_webtoonscan_org_en` (+1) |
| 1576 | WebtoonXYZ | en | `madara` | https://www.webtoon.xyz | `mh_webtoon_xyz_en` |
| 1577 | Weeb Central | en | `QuickJS` | https://weebcentral.com | `mh_weebcentral_com_en` |
| 1578 | Weloma | ja | `fm_reader` | https://weloma.art | `kt_weloma_art_ja` |
| 1579 | WeLoveManga | ja | `fm_reader` | https://weloma.net | `mh_weloma_net_ja` |
| 1580 | West Manga | id | `Declarative` | https://v1.westmanga.my | `ky_v1_westmanga_my_id` |
| 1581 | WhaleManga | en | `madara` | https://whalemanga.com | `ny_whalemanga_com_en` |
| 1582 | WhyToon | th | `Declarative` | https://whytoon.com | `ky_whytoon_com_th` |
| 1583 | Wildtoon | en | `manga_themesia` | https://wildtoon.com | `mh_wildtoon_com_en` |
| 1584 | WitchScans | en | `manga_themesia` | https://witchscans.com | `ny_witchscans_com_en` |
| 1585 | WNACG | zh | `QuickJS` | https://www.wn01.cfd | `ky_wnacg_zh` |
| 1586 | WolfScanBr | pt | `zeist_manga` | https://wolfscanbr.blogspot.com | `ny_wolfscanbr_blogspot_com_pt` |
| 1587 | WorldManhwas | id | `madara` | https://worldmanhwas.zone | `ny_worldmanhwas_zone_id` |
| 1588 | Wurmz | id | `Declarative` | https://wurmz.net | `mh_wurmz_net_id` |
| 1589 | WuxiaWorld | en | `madara` | https://wuxiaworld.site | `mh_wuxiaworld_site_en` |
| 1590 | XArt Hunter | all | `masonry` | https://www.xarthunter.com | `mh_xarthunter_com_all` |
| 1591 | XBatCat | all | `batoto` | https://xcat.tv | `ny_xcat_tv_all` |
| 1592 | XCOMIC | el, es-419, ga, gl, he (+41) | `Declarative, xcomic` | https://xcomic.me | `mh_xcomic_me_el` (+45) |
| 1593 | Xiaoaitoon | tr | `Declarative` | https://xiaoaitoon.org.tr | `mh_xiaoaitoon_org_tr_tr` |
| 1594 | Xiutaku | all | `QuickJS` | https://xiutaku.com | `mh_xiutaku_com_all` |
| 1595 | xkcd | en | `QuickJS` | https://xkcd.com | `mh_xkcd_com_en` |
| 1596 | XlecX | en | `QuickJS` | https://xlecx.one | `ky_xlecx_one_en` |
| 1597 | XoManga | en | `Declarative` | https://www.xomanga.site | `ky_xomanga_site_en` |
| 1598 | XOXO Comics | en | `wp_comics` | https://xoxocomic.com | `mh_xoxocomic_com_en` |
| 1599 | XoxoComics | en | `wp_comics` | https://xoxocomic.com | `ny_xoxocomic_com_en` |
| 1600 | XSano Manga | ar | `zeist_manga` | https://www.xsano-manga.com | `mh_xsano_manga_com_ar` |
| 1601 | XsanoManga | ar | `zeist_manga` | https://www.xsano-manga.com | `ny_www_xsano_manga_com_ar` |
| 1602 | XToonhub | en | `Declarative` | https://xtoonhub1.com | `em_xtoonhub1_com_en` |
| 1603 | XYZ Comics | en | `QuickJS` | https://xyzcomics.com | `mh_xyzcomics_en` |
| 1604 | Yabai | all | `Declarative` | https://yabai.si | `ky_yabai_si_all` |
| 1605 | YakshaComics | en | `QuickJS` | https://yakshacomics.com | `mh_yakshacomics_com_en` |
| 1606 | Yaoi Fan Club | pt | `madara` | https://yaoifanclub.com | `mh_yaoifanclub_com_pt` |
| 1607 | Yaoi Haven Reborn | all | `QuickJS` | https://yaoihavenreborn.com | `ky_yaoihavenreborn_com_all` |
| 1608 | Yaoi Manga Online | all, en, es, ja, ko (+1) | `QuickJS` | https://yaoimangaonline.com | `mh_yaoimangaonline_com_all` (+5) |
| 1609 | yaoi.me | en | `Declarative` | https://yaoi.me | `emoe_yaoi_me_en` |
| 1610 | yaoiflix.nl | all | `QuickJS` | https://yaoiflix.nl | `mdl_yaoiflix_nl_all` |
| 1611 | YaoiHub | en | `madara` | https://yaoihub.com | `ny_yaoihub_com_en` |
| 1612 | YaoiMangaOku | tr | `madara` | https://yaoimangaoku.net | `ny_yaoimangaoku_net_tr` |
| 1613 | YaoiScan | en | `madara` | https://yaoiscan.com | `mh_yaoiscan_com_en` |
| 1614 | YesPornPics | all | `porn_pics` | https://yespornpics.com | `mh_yespornpics_com_all` |
| 1615 | Yokai | ar | `QuickJS` | https://yokai-team.blogspot.com | `mh_yokai_team_blogspot_com_ar` |
| 1616 | Yomu Comics | pt-BR | `Declarative` | https://yomu.com.br | `ky_yomu_com_br_pt_br` |
| 1617 | Yona Bar | ar | `madara` | https://yonaber.com | `ky_yonaber_com_ar` |
| 1618 | Young Animal | ja | `comici_viewer` | https://younganimal.com | `mh_younganimal_com_ja` |
| 1619 | Young Champion | ja | `comici_viewer` | https://youngchampion.jp | `mh_youngchampion_jp_ja` |
| 1620 | YSK Comics | ar, en | `QuickJS` | https://www.ysk-comics.com | `mh_ysk_comics_com_ar` (+1) |
| 1621 | Yupmanga | es | `Declarative` | https://www.yupmanga.com | `ky_yupmanga_com_es` |
| 1622 | Yurei Scan | fr | `Declarative` | https://yurei-scan.fr | `ky_yurei_scan_fr_fr` |
| 1623 | Yuri Moon Sub | ar | `zeist_manga` | https://yurimoonsub.blogspot.com | `ky_yurimoonsub_blogspot_com_ar` |
| 1624 | Yuri on Air | pt, pt-BR | `madara` | https://yurionair.top | `ky_yurionair_top_pt` (+1) |
| 1625 | Yuri-Online | es | `madara` | https://yuri-online.com | `mh_yuri_online_com_es` |
| 1626 | YuriGarden | vi | `Declarative` | https://yurigarden.moe | `ky_yurigarden_moe_vi` |
| 1627 | YuriNeko | vi | `QuickJS` | https://yurinekoz.com | `mh_yurineko_vi` |
| 1628 | Zahard | en | `manga_themesia` | https://zahard.xyz | `ny_zahard_xyz_en` |
| 1629 | Zazamanga | en | `madara` | https://www.zazamanga.com | `mh_zazamanga_com_en` |
| 1630 | Zazhimi | zh | `QuickJS` | https://www.zazhimi.net | `mh_zazhimi_zh` |
| 1631 | Zebrack | ja | `Declarative` | https://zebrack-comic.shueisha.co.jp | `ky_zebrack_comic_shueisha_co_jp_ja` |
| 1632 | Zenith Scans | tr | `manga_themesia` | https://zenithscans.com | `ky_zenithscans_com_tr` |
| 1633 | Zenko | uk | `QuickJS` | https://zenko.online | `ky_zenko_uk` |
| 1634 | Zenon | ja | `giga_viewer` | https://comic-zenon.com | `mh_comic_zenon_com_ja` |
| 1635 | ZettaHQ | pt | `QuickJS` | https://zettahq.com | `mh_zettahq_pt` |
| 1636 | ZetTruyen | vi | `Declarative` | https://www.zettruyen6.com | `ky_zettruyen6_com_vi` |
| 1637 | ZinchanManga.mobi | en | `madara` | https://www.zinmanga.net | `ny_zinmanga_net_en` |
| 1638 | ZinManga.art | en | `zin_manga_art` | https://www.zinmanga.art | `mh_zinmanga_art_en` |
| 1639 | Zinmanga.net | en | `zin_manga_art` | https://www.zinmanga.net | `mh_zinmanga_net_en` |
| 1640 | ZipComic | en | `Declarative` | https://www.zipcomic.com | `ky_zipcomic_com_en` |
| 1641 | ZonaTMO.org (unoriginal) | es | `QuickJS` | https://zonatmo.org | `mh_zonatmoorgunoriginal_es` |
| 1642 | ZScanlation | pt | `zeist_manga` | https://zscanlation.blogspot.com | `ny_zscanlation_blogspot_com_pt` |
| 1643 | Ücra Çizgi Roman | tr | `QuickJS` | https://www.ucracizgiroman.com | `mh_ucracizgiroman_tr` |
| 1644 | Ưng Tỷ Comics | vi | `QuickJS` | https://ungtycomics.net | `ky_ungtycomics_net_vi` |
| 1645 | آر هنتاي | ar | `madara` | https://arhentai.net | `mh_arhentai_net_ar` |
| 1646 | أريا مانجا | ar | `manga_themesia` | https://ar.kenmanga.com | `mh_ar_kenmanga_com_ar` |
| 1647 | شبكة كونان العربية | ar | `madara` | https://manga.detectiveconanar.com | `mh_manga_detectiveconanar_com_ar` |
| 1648 | مانجا العاشق | ar | `madara` | https://3asq.online | `mh_3asq_online_ar` |
| 1649 | مانجا اون لاين | ar | `mmrcms` | https://www.onma.me | `mh_onma_me_ar` |
| 1650 | مانجا ليك | ar | `madara` | https://mangalik.net | `mh_mangalik_net_ar` |
| 1651 | مانجا لينك | ar | `madara` | https://link-manga.net | `mh_link_manga_net_ar` |
| 1652 | สดใสเมะ | th | `manga_themesia` | https://www.xn--l3c0azab5a2gta.com | `mh_xn_l3c0azab5a2gta_com_th` |
| 1653 | カドコミ | ja | `Declarative` | https://comic-walker.com | `mh_comic_walker_com_ja` |
| 1654 | 巴卡漫画 | zh | `madara` | https://miwumh.com | `mh_miwumh_com_zh` |
| 1655 | 我爱漫画 | zh | `Declarative` | https://www.woimh.com | `mh_woimh_com_zh` |
| 1656 | 泰拉记事社 | zh | `QuickJS` | https://comic.hypergryph.com | `mh_comic_hypergryph_com_zh` |
| 1657 | 漫小肆韓漫 | zh | `Declarative` | https://ikanmh.xyz | `mh_ikanmh_xyz_zh` |
| 1658 | 漫蛙 | zh | `Declarative` | https://manwa.me | `mh_manwa_me_zh` |
| 1659 | 瓜子漫画 | zh | `QuickJS` | https://www.guazimanhua.com | `mh_guazimanhua_com_zh` |
| 1660 | 鸟鸟韩漫 | zh | `Declarative` | https://nnhanman.xyz | `mh_nnhanman_xyz_zh` |
| 1661 | 망가24 | ko | `madara` | https://ko.manga24.net | `mh_ko_manga24_net_ko` |
