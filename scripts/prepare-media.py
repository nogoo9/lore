"""Prepare web-optimized media for Lore from local source archives (stdlib + Pillow + ffmpeg).

Reads full-resolution masters from:
  - lore/sources/ai-art/ (junction -> H:\\My Drive\\Collections\\AI-art)
  - optional sibling archive: ../eterna2/assets/061227_eterna_pencil2.jpg

Outputs organized, web-ready files (gitignored) into:
  - apps/web/public/media/
      novels/desires-fool/page-01.webp ... page-24.webp (+ thumb-01.webp ...)
      novels/desires-fool/bonus-01.webp, bonus-02.webp (+ thumbs)
      novels/not-alone/page-01.webp ... page-06.webp (+ thumbs)
      novels/not-alone/bonus-01.webp, bonus-02.webp (+ thumbs)
      novels/flaw-in-the-heart/page-01.webp ... page-12.webp, bonus-01.webp ... bonus-04.webp (+ thumbs)
      novels/bittersweet/page-01.webp ... page-06.webp (+ thumbs)
      novels/never-forgotten-always/page-01.webp, page-02.webp (+ thumbs)
      novels/night-view/page-01.webp ... page-04.webp (+ thumbs)
      novels/natures-daughters/page-01.webp ... page-05.webp (+ thumbs)
      fiction/dream-not-alone-cover.webp (+ thumb), dream-not-alone-00..04.webp
      characters/<slug>.webp (+ dramatis-personae.webp, paz-eterna-2006-pencil.webp)
      films/desires-fool-act-01.mp4, desires-fool-act-02.mp4, desires-fool-teaser.mp4 (+ posters)
      films/not-alone.mp4 + not-alone-poster.webp (final 0:41 cut; scenes 01-04 kept in archive as WIP)
      films/bittersweet.mp4 + bittersweet-poster.webp (0:15 short musical)
      films/bittersweet-monochrome.mp4 + bittersweet-monochrome-poster.webp (0:15 monochrome duet perspective)
      films/a-hug.mp4 + a-hug-poster.webp (0:15 narrated short film)
      films/a-crack-a-seam.mp4 + a-crack-a-seam-poster.webp (0:15 9:16 vertical short film)
      epubs/Desires-Fool_eterna2.epub, Not-Alone_eterna2.epub
      media-manifest.json
"""

from __future__ import annotations

import json
import mimetypes
import shutil
import subprocess
from pathlib import Path

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
AI_ART = REPO_ROOT / "sources" / "ai-art"
ETERNA2_PENCIL = REPO_ROOT.parent / "eterna2" / "assets" / "061227_eterna_pencil2.jpg"
OUT_ROOT = REPO_ROOT / "apps" / "web" / "public" / "media"

DF_SB = AI_ART / "2026-12-23_Desires-Fool" / "storyboard"
DF_NOVELLA_PLATES = AI_ART / "2026-12-23_Desires-Fool" / "novella-plates"
DF_FILMS = AI_ART / "2026-12-23_Desires-Fool" / "films"
CONCEPT_ROOT = AI_ART / "concept-art"
WORLD_CODEX_DIR = CONCEPT_ROOT / "world-codex"
POEM_PLATES_DIR = CONCEPT_ROOT / "poems"
NA_GN = AI_ART / "2026-12-23_Not-Alone" / "graphic-novel"
NA_VID = AI_ART / "2026-12-23_Not-Alone" / "videos"
BT_GN = AI_ART / "2026-12-23_Bittersweet" / "graphic-novel"
BT_VID = AI_ART / "2026-12-23_Bittersweet" / "videos"
NFA_GN = AI_ART / "2026-12-23_Never-Forgotten-Always" / "graphic-novel"
NFA_VID = AI_ART / "2026-12-23_Never-Forgotten-Always" / "videos"
NV_GN = AI_ART / "2026-12-23_Night-View" / "graphic-novel"
ND_GN = AI_ART / "2026-12-24_Natures-Daughters" / "graphic-novel"
NN_GN = AI_ART / "2026-12-26_Nightmare-In-Nyctophobia" / "graphic-novel"
FLAW_DIR = AI_ART / "2026-12-23_Flaw-In-The-Heart-And-Echoes"
FLAW_GN = FLAW_DIR / "graphic-novel"
FLAW_VID = FLAW_DIR / "videos"
MONDAY_DIR = CONCEPT_ROOT / "monday"
MONDAY_VID = MONDAY_DIR / "videos"
MONDAY_WALLPAPERS = MONDAY_DIR / "wallpapers"
MONDAY_CURFEW = MONDAY_DIR / "curfew"

# Exact latest pages matching the compiled EPUB 3s
DF_PAGES = [
    "2026-12-23_desires-fool_t13_cover-rev-v3.jpeg",
    "2026-12-23_desires-fool_t02_p02.jpeg",
    "2026-12-23_desires-fool_t02_p03.jpeg",
    "2026-12-23_desires-fool_t02_p04.jpeg",
    "2026-12-23_desires-fool_t02_p05_rev-2arms.jpg",
    "2026-12-23_desires-fool_t02_p06.jpeg",
    "2026-12-23_desires-fool_t03_p07.jpeg",
    "2026-12-23_desires-fool_t03_p08.jpeg",
    "2026-12-23_desires-fool_t03_p09.jpeg",
    "2026-12-23_desires-fool_t03_p10.jpeg",
    "2026-12-23_desires-fool_t03_p11.jpeg",
    "2026-12-23_desires-fool_t03_p12.jpeg",
    "2026-12-23_desires-fool_t03_p13.jpeg",
    "2026-12-23_desires-fool_t03_p14.jpeg",
    "2026-12-23_desires-fool_t03_p15.jpeg",
    "2026-12-23_desires-fool_t03_p16.jpeg",
    "2026-12-23_desires-fool_t04_p17.jpeg",
    "2026-12-23_desires-fool_t04_p18.jpeg",
    "2026-12-23_desires-fool_t04_p19.jpeg",
    "2026-12-23_desires-fool_t04_p20.jpeg",
    "2026-12-23_desires-fool_t05_anatomy-edit.jpeg",
    "2026-12-23_desires-fool_t04_p22.jpeg",
    "2026-12-23_desires-fool_t04_p23.jpeg",
    "2026-12-23_desires-fool_t04_p24-final.jpeg",
]

DF_BONUS = [
    "2026-12-23_desires-fool_t10_finale-v5.jpeg",
    "2026-12-23_desires-fool_t09_finale-v4.jpeg",
]

NA_PAGES = [
    "2026-12-23_not-alone_t08_p01-cover.png",
    "2026-12-23_not-alone_t08_p02.png",
    "2026-12-23_not-alone_t08_p03.png",
    "2026-12-23_not-alone_t08_p04.png",
    "2026-12-23_not-alone_t08_p05.png",
    "2026-12-23_not-alone_t08_p06-final.png",
]

NA_BONUS = [
    "2026-12-23_not-alone_bonus-special-edition-v2-framed.jpg",
    "2004-08-15_not-alone_bonus-original-art.jpg",
]

FLAW_PAGES = [
    "2026-12-24_a-flaw_p01-cover.jpeg",
    "2026-12-24_a-flaw_p02-character-profiles.jpeg",
    "2026-12-24_a-flaw_p03.jpeg",
    "2026-12-24_a-flaw_p04.jpeg",
    "2026-12-24_a-flaw_p05.jpeg",
    "2026-12-24_a-flaw_p06.jpeg",
    "2026-12-24_a-flaw_p07.jpeg",
    "2026-12-24_a-flaw_p08.jpeg",
    "2026-12-24_a-flaw_p09.jpeg",
    "2026-12-24_a-flaw_p10.jpeg",
    "2026-12-24_a-flaw_p11.jpeg",
    "2026-12-24_a-flaw_p12-end.jpeg",
]

FLAW_BONUS = [
    "2026-12-24_a-flaw_bonus-01-beholder-trio-poster.jpeg",
    "2026-12-24_a-flaw_bonus-02-canyon-eye-poster.jpeg",
    "2026-12-23_shattered-desert-utopia_alt-draft-02.jpeg",
    "2026-12-23_shattered-desert-utopia_alt-draft-01.jpeg",
]

BT_PAGES = [
    "2026-12-24_bittersweet_p01-cover-v2-2x3-fullbleed.jpg",
    "2026-12-23_bittersweet_p02.jpg",
    "2026-12-23_bittersweet_p03.jpg",
    "2026-12-23_bittersweet_p04.jpg",
    "2026-12-23_bittersweet_p05.jpg",
    "2026-12-23_bittersweet_p06-end.jpg",
]

NFA_PAGES = [
    "2026-12-23_never-forgotten-always_p01-cover.jpg",
    "2026-12-23_never-forgotten-always_p02-comic.jpg",
]

NV_PAGES = [
    "2026-12-24_night-view_p01-cover.jpg",
    "2026-12-24_night-view_p02.jpg",
    "2026-12-24_night-view_p03.jpg",
    "2026-12-24_night-view_p04-end.jpg",
]

ND_PAGES = [
    "2026-12-24_natures-daughters_p01-cover.jpg",
    "2026-12-24_natures-daughters_p02.jpg",
    "2026-12-24_natures-daughters_p03.jpg",
    "2026-12-24_natures-daughters_p04.jpg",
    "2026-12-24_natures-daughters_p05-end.jpg",
]

NN_PAGES = [
    "2026-12-26_nightmare-in-nyctophobia_p01-cover.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p02-character-profiles-v4.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p03-page-01-infiltration.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p04-page-02-unexpected-ally.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p05-page-03-the-alarm.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p06-page-04-the-escape.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p07-page-05-horlicks-rage-v2.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p08-page-06-purple-inferno.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p09-page-07-the-sky-splits.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p10-page-08-the-wish.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p11-page-09-the-collapse.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p12-page-10-the-awakening-v3.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p13-page-11-shocking-revelation.jpeg",
    "2026-12-26_nightmare-in-nyctophobia_p14-page-12-lingering-doubt.jpeg",
]

# Character concept art & turnaround sheets -> characters/concept/<name>.webp
CONCEPT_SHEETS = {
    "act0-anorien-and-tree-sprite": CONCEPT_ROOT / "group-sheets" / "2026-12-23_desires-fool_act0-backgrounds_anorien-and-tree-sprite.jpg",
    "character-appendix": CONCEPT_ROOT / "group-sheets" / "2026-12-23_desires-fool_character-appendix_players-and-master.jpg",
    "puppeteer-act0": CONCEPT_ROOT / "desires-puppeteer" / "2026-12-23_desires-fool_act0-concept_puppeteer-thousand-year-fool.jpg",
    "puppeteer-turnaround-v1-chained": CONCEPT_ROOT / "desires-puppeteer" / "2026-12-23_desires-fool_turnaround_puppeteer-v1-chained.jpg",
    "puppeteer-turnaround-v2-armored-mono": CONCEPT_ROOT / "desires-puppeteer" / "2026-12-23_desires-fool_turnaround_puppeteer-v2-armored-mono.jpg",
    "puppeteer-turnaround-v3-armored-gold-crimson": CONCEPT_ROOT / "desires-puppeteer" / "2026-12-23_desires-fool_turnaround_puppeteer-v3-armored-gold-crimson.jpg",
    "puppeteer-turnaround-v4-jester-courtier": CONCEPT_ROOT / "desires-puppeteer" / "2026-12-23_desires-fool_turnaround_puppeteer-v4-jester-courtier.jpg",
    "tree-sprite-01-elder-sentinel": CONCEPT_ROOT / "tree-sprites" / "2026-12-23_tree-sprite_01_the-elder-sentinel_turnaround.jpg",
    "tree-sprite-02-forest-weaver": CONCEPT_ROOT / "tree-sprites" / "2026-12-23_tree-sprite_02_the-forest-weaver_turnaround.jpg",
    "tree-sprite-03-sapling-sprite": CONCEPT_ROOT / "tree-sprites" / "2026-12-23_tree-sprite_03_the-sapling-sprite_turnaround.jpg",
    "tree-sprites-trio-lineup": CONCEPT_ROOT / "tree-sprites" / "2026-12-23_tree-sprites_trio-lineup_adult-teen-child.jpg",
    "tree-sprite-01-elder-sentinel-bark": CONCEPT_ROOT / "tree-sprites" / "2026-12-23_tree-sprite_01_the-elder-sentinel_adult-woodland-sprite.jpg",
    "tree-sprite-02-forest-weaver-bark": CONCEPT_ROOT / "tree-sprites" / "2026-12-23_tree-sprite_02_the-forest-weaver_teen-woodland-sprite.jpg",
    "tree-sprite-03-sapling-sprite-bark": CONCEPT_ROOT / "tree-sprites" / "2026-12-23_tree-sprite_03_the-sapling-sprite_child-woodland-sprite.jpg",
    "faerie-piper-v1": CONCEPT_ROOT / "faerie-piper" / "2026-12-23_echoes_faerie-piper_turnaround-v1b-pauldron.jpg",
    "faerie-piper-v2-wrapped": CONCEPT_ROOT / "faerie-piper" / "2026-12-23_echoes_faerie-piper_turnaround-v2-wrapped.jpg",
    "anorien-turnaround-v1-spiral-2k": CONCEPT_ROOT / "anorien" / "2026-12-26_anorien_turnaround-v1-spiral-halter_2k.jpg",
    "anorien-turnaround-v2-corset": CONCEPT_ROOT / "anorien" / "2026-12-23_anorien_turnaround-v2-striped-corset.jpg",
    "dark-knight-turnaround": CONCEPT_ROOT / "dark-knight" / "2026-12-23_dark-knight_turnaround-v2-clean-title.jpg",
    "paz-eterna-turnaround-v1-3d": CONCEPT_ROOT / "paz-eterna" / "2026-12-23_paz-eterna_turnaround-v1-3d-braid.jpg",
    "paz-eterna-turnaround-v2-ponytail": CONCEPT_ROOT / "paz-eterna" / "2026-12-23_paz-eterna_turnaround-v2-ink-ponytail.jpg",
    "paz-eterna-turnaround-v3-hooded": CONCEPT_ROOT / "paz-eterna" / "2026-12-23_paz-eterna_turnaround-v3-ink-hooded.jpg",
    "thelandria-megan-and-lance": CONCEPT_ROOT / "thelandria" / "2026-12-23_thelandria_megan-and-lance_key-art.jpg",
    "thelandria-megan-turnaround": CONCEPT_ROOT / "thelandria" / "2026-12-23_thelandria_megan-priestess_turnaround.jpg",
    "thelandria-lance-turnaround": CONCEPT_ROOT / "thelandria" / "2026-12-23_thelandria_lance-cleric_turnaround.jpg",
    "princess-xia-turnaround": CONCEPT_ROOT / "princess-xia" / "2026-12-25_princess-xia_turnaround-sheet.jpg",
    "princess-xia-key-art": CONCEPT_ROOT / "princess-xia" / "2026-12-25_princess-xia_summer-phoenix-key-art.jpg",
    "e2bi-turnaround": CONCEPT_ROOT / "e2bi" / "2026-12-25_e2bi_turnaround-sheet.jpg",
    "novel-turnaround": CONCEPT_ROOT / "novel" / "2026-12-25_novel_turnaround-sheet.jpg",
    "e2bi-and-novel-together": CONCEPT_ROOT / "e2bi" / "2026-12-25_e2bi-and-novel_dynamic-together.jpg",
    "monday-turnaround-v4-2k": MONDAY_DIR / "2026-12-27_monday_turnaround-sheet-v4-2k.png",
    "monday-turnaround-lookdev-pale-2k": MONDAY_DIR / "2026-12-26_monday_turnaround-lookdev-pale-2k.jpg",
    "giant-horlicks-turnaround-2k": MONDAY_DIR / "2026-12-28_giant-horlicks_turnaround-sheet-2k.png",
    "kopi-turnaround-v3-2k": MONDAY_DIR / "2026-12-28_kopi_turnaround-sheet-v3-2k.png",
    "monday-bmc-anchor-2k": MONDAY_DIR / "2026-12-29_monday_bmc-castlevania_model-sheet-v9-ANCHOR-2k.png",
    "monday-simplified-battle-v4-2k": MONDAY_DIR / "2026-12-31_monday_simplified-battle_turnaround-v4-2k.png",
    "monday-sig-crescent-arc-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-01-crescent-arc_2row-v4-2k.jpeg",
    "monday-sig-twilight-roundhouse-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-02-twilight-roundhouse_2row-v11-2k.jpeg",
    "monday-sig-inverted-moonflip-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-03-inverted-moonflip_2row-v3-2k.jpeg",
    "monday-sig-starlight-vault-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-04-starlight-vault_2row-v1-2k.jpeg",
    "monday-sig-midnight-cyclone-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-05-midnight-cyclone_2row-v1-2k.jpeg",
    "monday-sig-moonrise-cleave-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-06-moonrise-cleave_2row-v2-2k.jpeg",
    "monday-sig-petal-tempest-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-07-petal-tempest_2row-v2-2k.jpeg",
    "monday-sig-daylight-gather-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-08-daylight-gather_2row-v3-2k.jpeg",
    "monday-sig-noonbreak-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-noonbreak_2row-turnaround-v5-2k.jpeg",
    "monday-sig-daylight-guard-2row-2k": MONDAY_DIR / "2026-12-31_monday_sig-10-daylight-guard_2row-v1-2k.jpeg",
    "horlicks-bmc-anchor-2k": MONDAY_DIR / "2026-12-29_horlicks_bmc-castlevania_model-sheet-v11-CLEAN-ANCHOR-2k.jpg",
    "kopi-bmc-anchor-2k": MONDAY_DIR / "2026-12-29_kopi_bmc-castlevania_model-sheet-2k.png",
    "wererat-bmc-anchor-2k": MONDAY_DIR / "2026-12-29_wererat_bmc-castlevania_model-sheet-v1-2k.jpg",
    "rat-ogre-turnaround-v2-2k": MONDAY_DIR / "2026-12-28_rat-ogre_turnaround-sheet-v2-2k.png",
    "monday-riding-horlicks-kopi-4.5m-v2-2k": MONDAY_DIR / "2026-12-28_monday-riding-horlicks-kopi_4.5m-colossal_turnaround-v2-2k.png",
    "monday-alt-red-plaid-v3": MONDAY_DIR / "2026-12-26_monday_alt-costume-red-plaid_turnaround-v3.jpg",
    "monday-alt-red-plaid-lookdev-pale-2k": MONDAY_DIR / "2026-12-26_monday_alt-costume-red-plaid_lookdev-pale-2k.jpg",
    "monday-alt-red-plaid-key-art-v2": MONDAY_DIR / "2026-12-26_monday_alt-costume-red-plaid_key-art-v2.jpg",
    "monday-riding-horlicks-v2": MONDAY_DIR / "2026-12-26_monday_riding-colossal-horlicks_turnaround-v2.jpg",
    "monday-riding-horlicks-lookdev-pale-2k-v2": MONDAY_DIR / "2026-12-26_monday_riding-colossal-horlicks_lookdev-pale-2k.jpg",
    "monday-ambush-key-art": MONDAY_DIR / "2026-12-26_monday_ambush-blood-moon_key-art.jpg",
    "monday-and-paz-eterna": MONDAY_DIR / "2026-12-26_monday-and-paz-eterna_rainy-ruins.jpg",
    "monday-and-anorien-starlight-dragon-v2": MONDAY_DIR / "2026-12-27_monday-and-anorien_starlight-dragon_key-art-v2.png",
    "monday-and-anorien-starlight-dragon-manga": MONDAY_DIR / "2026-12-26_monday-and-anorien_starlight-dragon_manga-ink-2k.jpg",
    "monday-and-anorien-starlight-dragon-froud": MONDAY_DIR / "2026-12-26_monday-and-anorien_starlight-dragon_brian-froud-2k.jpg",
    "monday-wallpaper-deadpan-high-tea-2k": MONDAY_WALLPAPERS / "2026-12-27_monday_deadpan-high-tea_watercolor-2k.png",
    "monday-wallpaper-late-for-curfew-2k": MONDAY_WALLPAPERS / "2026-12-27_monday_late-for-curfew_watercolor-2k.png",
    "monday-wallpaper-no-fishing-after-midnight-2k": MONDAY_WALLPAPERS / "2026-12-27_monday_no-fishing-after-midnight_watercolor-2k.png",
    "monday-dreams-in-dark-2k": MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_2k.jpg",
    "monday-dreams-in-dark-parapet-2k": MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_parapet-2k.jpg",
    "monday-dreams-in-dark-veils-portrait-2k": MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_veils-portrait-2k.jpg",
    "monday-dreams-in-dark-freeborn-plains-2k": MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_freeborn-plains-2k.jpg",
    "monday-dreams-in-dark-moonless-2k": MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_moonless-2k.jpg",
}

# World Codex standalone 4:3 key-art scenes -> lore/<slug>.webp (+ -thumb.webp)
WORLD_CODEX_SCENES = {
    "chimera-woods": "2026-12-26_world-codex_chimera-woods.jpg",
    "the-ancient-theater": "2026-12-24_world-codex_the-ancient-theater.jpg",
    "architecture-of-hunger": "2026-12-24_world-codex_architecture-of-hunger.jpg",
    "first-spark-and-lantern-watch": "2026-12-24_world-codex_first-spark-and-lantern-watch.jpg",
    "the-timberline-and-root-rigging": "2026-12-24_world-codex_the-timberline-and-root-rigging.jpg",
    "city-beyond-the-eclipse": "2026-12-24_world-codex_city-beyond-the-eclipse.jpg",
    "the-flawed-utopia": "2026-12-24_world-codex_the-flawed-utopia.jpg",
    "sun-gorge-and-vermilion-peaks": "2026-12-25_world-codex_sun-gorge-and-vermilion-peaks.jpg",
    "forgotten-playground-and-bubbly-spring": "2026-12-25_world-codex_forgotten-playground-and-bubbly-spring.jpg",
    "sunken-colonnade": "2026-12-30_world-codex_sunken-colonnade-aerial.jpg",
    "mist-plains": "2026-12-30_world-codex_mist-plains.jpg",
    "lightless-plains": "2026-12-30_world-codex_lightless-wheat-plains.jpg",
}

# Poems standalone 3:4 full-bleed text-free fine-art plates -> poems/<slug>-plate.webp (+ -thumb.webp)
POEM_PLATES = {
    "desires-fool-refrain": "2026-12-24_poem-plate_01_desires-fool-refrain.jpg",
    "a-crack-a-seam": "2026-12-24_poem-plate_02_a-crack-a-seam.jpg",
    "not-alone-epitaph": "2026-12-24_poem-plate_03_not-alone-epitaph.jpg",
    "bittersweet": "2026-12-24_poem-plate_04_bittersweet.jpg",
    "a-hug": "2026-12-24_poem-plate_05_a-hug.jpg",
    "night-view": "2026-12-24_poem-plate_06_night-view.jpg",
    "natures-daughter": "2026-12-24_poem-plate_07_natures-daughter.jpg",
    "silent-autumn-love": "2026-12-24_poem-plate_08_silent-autumn-love.jpg",
    "love-sonnet-only": "2026-12-24_poem-plate_09_love-sonnet-only.jpg",
    "one-shot-i": "2026-12-24_poem-plate_10_one-shot-i.jpg",
    "one-shot-ii": "2026-12-24_poem-plate_11_one-shot-ii.jpg",
    "was-battlefield": "2026-12-25_poem-plate_12_was-v3-battlefield.jpg",
    "blood-in-snow": "2026-12-25_poem-plate_13_blood-in-snow.jpg",
    "sun-chaser-terminator": "2026-12-25_poem-plate_14_sun-chaser-v2-terminator.jpg",
    "words": "2026-12-25_poem-plate_15_words.jpg",
    "not-tonight": "2026-12-25_poem-plate_16_not-tonight.jpg",
    "love-and-fate": "2026-12-25_poem-plate_17_love-and-fate.jpg",
    "her-pepper-tree": "2026-12-25_poem-plate_18_her-pepper-tree.jpg",
    "as-you-sow": "2026-12-25_poem-plate_15_as-you-sow_novel-v2.jpg",
    "valentine-winter-song": "2026-12-25_poem-plate_20_valentine-winter-song.jpg",
    "i-heard-i": "2026-12-25_poem-plate_21_i-heard-i.jpg",
    "i-heard-ii": "2026-12-25_poem-plate_22_i-heard-ii.jpg",
    "no-more": "2026-12-25_poem-plate_23_no-more.jpg",
    "thursday-night": "2026-12-25_poem-plate_24_thursday-night.jpg",
    "thursday-night-ii": "2026-12-25_poem-plate_25_thursday-night-ii.jpg",
    "thursday-night-iii": "2026-12-25_poem-plate_26_thursday-night-iii.jpg",
    "cannot": "2026-12-25_poem-plate_27_cannot.jpg",
    "a-dozen-of-red-roses": "2026-12-25_poem-plate_28_a-dozen-of-red-roses.jpg",
    "valentine": "2026-12-25_poem-plate_29_valentine.jpg",
    "haku": "2026-12-25_poem-plate_30_haku.jpg",
    "eternity": "2026-12-25_poem-plate_31_eternity.jpg",
    "i-wanna-cry": "2026-12-25_poem-plate_28_i-wanna-cry_e2bi-v2.jpg",
    "remembered-pain": "2026-12-25_poem-plate_33_remembered-pain.jpg",
    "where": "2026-12-25_poem-plate_34_where.jpg",
    "rhymes-thread": "2026-12-25_poem-plate_35_rhymes-thread.jpg",
    "come-true": "2026-12-25_poem-plate_36_come-true.jpg",
    "truly": "2026-12-25_poem-plate_37_truly.jpg",
    "sad-things-in-life-ii": "2026-12-25_poem-plate_38_sad-things-in-life-ii.jpg",
    "sad-things-in-life-i": "2026-12-25_poem-plate_39_sad-things-in-life-i.jpg",
    "couple-of-words": "2026-12-25_poem-plate_36_couple-of-words_e2bi-v2.jpg",
    "hanging-on": "2026-12-25_poem-plate_41_hanging-on.jpg",
    "the-price-for-a-forlorn-love": "2026-12-25_poem-plate_42_the-price-for-a-forlorn-love.jpg",
    "lacedons-revenge": "2026-12-25_poem-plate_43_lacedons-revenge.jpg",
    "lucidity": "2026-12-25_poem-plate_44_lucidity.jpg",
    "of-my-soul": "2026-12-25_poem-plate_41_of-my-soul_duo-v2.jpg",
    "soaring": "2026-12-25_poem-plate_46_soaring.jpg",
    "why-do-i-do-art": "2026-12-25_poem-plate_47_why-do-i-do-art.jpg",
    "lost-within-and-without": "2026-12-25_poem-plate_48_lost-within-and-without.jpg",
    "the-knights-of-camelot": "2026-12-25_poem-plate_49_the-knights-of-camelot.jpg",
    "twisting-emotions": "2026-12-25_poem-plate_50_twisting-emotions.jpg",
    "738": "2026-12-25_poem-plate_51_738.jpg",
    "not-enough": "2026-12-25_poem-plate_52_not-enough.jpg",
    "away-away": "2026-12-25_poem-plate_53_away-away.jpg",
    "borne-in-upon": "2026-12-25_poem-plate_54_borne-in-upon.jpg",
    "woodling-borne": "2026-12-25_poem-plate_55_woodling-borne.jpg",
    "still-as-river": "2026-12-25_poem-plate_56_still-as-river.jpg",
    "hinderland": "2026-12-25_poem-plate_57_hinderland.jpg",
    "gone-home-red": "2026-12-25_poem-plate_58_gone-home-red.jpg",
    "dreams-in-dark": "2026-12-25_poem-plate_55_dreams-in-dark_novel-v2.jpg",
    "dreams-in-dark-monday": "2026-12-30_poem-plate_55b_dreams-in-dark_monday-v2.jpg",
    "fairies-o-grave": "2026-12-25_poem-plate_60_fairies-o-grave.jpg",
    "whispering-tears": "2026-12-25_poem-plate_61_whispering-tears.jpg",
    "silent-night": "2026-12-25_poem-plate_62_silent-night.jpg",
    "blood-tides": "2026-12-25_poem-plate_63_blood-tides.jpg",
    "november": "2026-12-25_poem-plate_64_november.jpg",
    "velvet-rain": "2026-12-25_poem-plate_65_velvet-rain.jpg",
    "madness-in-me": "2026-12-25_poem-plate_66_madness-in-me.jpg",
    "rain-in-the-soul": "2026-12-25_poem-plate_67_rain-in-the-soul.jpg",
    "weeping-wound": "2026-12-25_poem-plate_68_weeping-wound.jpg",
    "moth": "2026-12-25_poem-plate_69_moth.jpg",
    "paz-eterna": "2026-12-25_poem-plate_70_paz-eterna.jpg",
    "year-long-pain": "2026-12-25_poem-plate_71_year-long-pain.jpg",
    "karma-round-and-round": "2026-12-25_poem-plate_72_karma-round-and-round.jpg",
    "parting-song": "2026-12-25_poem-plate_73_parting-song.jpg",
    "i-wish": "2026-12-25_poem-plate_74_i-wish.jpg",
    "far-away": "2026-12-25_poem-plate_75_far-away.jpg",
    "no-war": "2026-12-25_poem-plate_76_no-war.jpg",
    "sad": "2026-12-25_poem-plate_77_sad.jpg",
    "raining-valentine": "2026-12-25_poem-plate_78_raining-valentine.jpg",
    "true-and-truth": "2026-12-25_poem-plate_79_true-and-truth.jpg",
    "old-mans-song": "2026-12-25_poem-plate_80_old-mans-song.jpg",
    "rain-rain": "2026-12-25_poem-plate_81_rain-rain.jpg",
    "again-i-love-u": "2026-12-25_poem-plate_82_again-i-love-u.jpg",
    "boredom": "2026-12-25_poem-plate_83_boredom.jpg",
    "hope-will-only-kill-my-heart": "2026-12-25_poem-plate_84_hope-will-only-kill-my-heart.jpg",
    "no-recollections": "2026-12-25_poem-plate_85_no-recollections.jpg",
    "skipping-rope": "2026-12-25_poem-plate_86_skipping-rope.jpg",
    "riddle-101": "2026-12-25_poem-plate_87_riddle-101.jpg",
    "forgotten": "2026-12-27_poem-plate_88_forgotten.jpg",
    "riddles-answer-i": "2026-12-27_poem-plate_89_riddles-answer-i.jpg",
    "riddles-answer-ii": "2026-12-27_poem-plate_90_riddles-answer-ii.jpg",
    "my-ladys-grace": "2026-12-27_poem-plate_91_my-ladys-grace.jpg",
    "oscar-ocarina": "2026-12-27_poem-plate_92_oscar-ocarina.jpg",
    "puppy-love": "2026-12-27_poem-plate_93_puppy-love.jpg",
    "zhengis": "2026-12-27_poem-plate_94_zhengis.jpg",
    "the-day-we-broke-up": "2026-12-27_poem-plate_95_the-day-we-broke-up.jpg",
    "alone-i-wept": "2026-12-27_poem-plate_96_alone-i-wept.jpg",
    "my-love-for-you": "2026-12-27_poem-plate_97_my-love-for-you.jpg",
    "again": "2026-12-27_poem-plate_98_again.jpg",
    "sweets-dreams": "2026-12-27_poem-plate_99_sweets-dreams.jpg",
    "life-and-death-i": "2026-12-27_poem-plate_100_life-and-death-i.jpg",
    "rythm-of-life": "2026-12-27_poem-plate_101_rythm-of-life.jpg",
    "a-pocketful-of-dreams": "2026-12-27_poem-plate_102_a-pocketful-of-dreams.jpg",
    "a-hundred-years": "2026-12-27_poem-plate_103_a-hundred-years.jpg",
    "gone-tanka": "2026-12-27_poem-plate_104_gone-tanka.jpg",
    "chains": "2026-12-27_poem-plate_105_chains.jpg",
    "to-chase-the-sun": "2026-12-27_poem-plate_106_to-chase-the-sun.jpg",
    "strangers": "2026-12-27_poem-plate_107_strangers.jpg",
    "first-day": "2026-12-27_poem-plate_108_first-day.jpg",
    "my-song": "2026-12-27_poem-plate_109_my-song.jpg",
    "last-prayers": "2026-12-27_poem-plate_110_last-prayers.jpg",
    "i-love-you-not": "2026-12-27_poem-plate_111_i-love-you-not.jpg",
    "a-satans-night": "2026-12-27_poem-plate_112_a-satans-night.jpg",
    "deaths-prayer": "2026-12-27_poem-plate_113_deaths-prayer.jpg",
    "life-and-death-ii": "2026-12-27_poem-plate_114_life-and-death-ii.jpg",
    "tears-from-heaven": "2026-12-27_poem-plate_115_tears-from-heaven.jpg",
    "summer-song": "2026-12-27_poem-plate_116_summer-song.jpg",
    "sparkling-eyes": "2026-12-27_poem-plate_117_sparkling-eyes.jpg",
    "tearstained-eyes": "2026-12-27_poem-plate_118_tearstained-eyes.jpg",
    "merry-xmas": "2026-12-27_poem-plate_119_merry-xmas.jpg",
    "this-night": "2026-12-27_poem-plate_120_this-night.jpg",
    "curse": "2026-12-27_poem-plate_121_curse.jpg",
    "beauty-among-the-stars": "2026-12-27_poem-plate_122_beauty-among-the-stars.jpg",
    "valentine-2001": "2026-12-27_poem-plate_123_valentine-2001.jpg",
    "my-heart": "2026-12-27_poem-plate_124_my-heart.jpg",
    "looking": "2026-12-27_poem-plate_125_looking.jpg",
    "a-mages-chant": "2026-12-27_poem-plate_126_a-mages-chant.jpg",
    "dusk-till-dawn": "2026-12-27_poem-plate_127_dusk-till-dawn.jpg",
    "directions": "2026-12-27_poem-plate_128_directions.jpg",
    "alone": "2026-12-27_poem-plate_129_alone.jpg",
    "heart-of-ace": "2026-12-27_poem-plate_130_heart-of-ace.jpg",
    "looney-tune": "2026-12-27_poem-plate_131_looney-tune.jpg",
    "crossing-the-line": "2026-12-27_poem-plate_132_crossing-the-line.jpg",
    "my-love-unknown": "2026-12-27_poem-plate_133_my-love-unknown.jpg",
    "mountain-tune": "2026-12-27_poem-plate_134_mountain-tune.jpg",
    "angst-me": "2026-12-27_poem-plate_135_angst-me.jpg",
    "i-found-myself": "2026-12-27_poem-plate_136_i-found-myself.jpg",
    "aura-of-silence": "2026-12-27_poem-plate_137_aura-of-silence.jpg",
    "fire": "2026-12-27_poem-plate_138_fire.jpg",
    "in-this-cold-hard-bed": "2026-12-27_poem-plate_139_in-this-cold-hard-bed.jpg",
    "eternal-peace": "2026-12-27_poem-plate_140_eternal-peace.jpg",
    "a-man-of-peace": "2026-12-27_poem-plate_141_a-man-of-peace.jpg",
    "art-weavers": "2026-12-27_poem-plate_142_art-weavers.jpg",
    "time-scribes": "2026-12-27_poem-plate_143_time-scribes.jpg",
    "wordsmiths": "2026-12-27_poem-plate_144_wordsmiths.jpg",
    "at-last": "2026-12-27_poem-plate_145_at-last.jpg",
    "darkest-day": "2026-12-27_poem-plate_146_darkest-day.jpg",
    "life-is-a-journey": "2026-12-27_poem-plate_147_life-is-a-journey.jpg",
    "tommorrow": "2026-12-27_poem-plate_148_tommorrow.jpg",
    "my-love-my-curse": "2026-12-27_poem-plate_149_my-love-my-curse.jpg",
    "questions": "2026-12-27_poem-plate_150_questions.jpg",
    "love-of-an-vampire": "2026-12-27_poem-plate_151_love-of-an-vampire.jpg",
    "doom": "2026-12-27_poem-plate_152_doom.jpg",
    "soul-less": "2026-12-27_poem-plate_153_soul-less.jpg",
    "arise": "2026-12-27_poem-plate_154_arise.jpg",
    "simple-healing": "2026-12-27_poem-plate_155_simple-healing.jpg",
    "love-grown-cold": "2026-12-27_poem-plate_156_love-grown-cold.jpg",
    "death": "2026-12-27_poem-plate_157_death.jpg",
    "marry-me": "2026-12-27_poem-plate_158_marry-me.jpg",
    "a-single-tear": "2026-12-27_poem-plate_159_a-single-tear.jpg",
    "eternas-song": "2026-12-27_poem-plate_160_eternas-song.jpg",
    "time-to-leave": "2026-12-27_poem-plate_161_time-to-leave.jpg",
    "sandaras-tune": "2026-12-27_poem-plate_162_sandaras-tune.jpg",
    "sandaras-lament": "2026-12-27_poem-plate_163_sandaras-lament.jpg",
    "a-fresh-new-day": "2026-12-27_poem-plate_164_a-fresh-new-day.jpg",
    "confession": "2026-12-27_poem-plate_165_confession.jpg",
    "sorrow-ends": "2026-12-27_poem-plate_166_sorrow-ends.jpg",
    "i-miss-you": "2026-12-27_poem-plate_167_i-miss-you-v2.jpg",
    "choices": "2026-12-27_poem-plate_168_choices.jpg",
    "star-light-star-bright": "2026-12-27_poem-plate_169_star-light-star-bright.jpg",
    "crimson-tides": "2026-12-27_poem-plate_170_crimson-tides.jpg",
}

# Standalone Dramatis Personae-style profile avatars (3:4 masters -> uncropped dossier + 4:5 card)
PROFILE_AVATARS = {
    "faerie-piper": CONCEPT_ROOT / "faerie-piper" / "2026-12-24_echoes-faerie-piper_profile-avatar.jpg",
    "dark-knight": CONCEPT_ROOT / "dark-knight" / "2026-12-24_dark-knight_profile-avatar.jpg",
    "megan": CONCEPT_ROOT / "thelandria" / "2026-12-24_thelandria_megan_profile-avatar.jpg",
    "lance": CONCEPT_ROOT / "thelandria" / "2026-12-24_thelandria_lance_profile-avatar.jpg",
    "princess-xia": CONCEPT_ROOT / "princess-xia" / "2026-12-25_princess-xia_profile-avatar.jpg",
    "e2bi": CONCEPT_ROOT / "e2bi" / "2026-12-25_e2bi_profile-avatar.jpg",
    "novel": CONCEPT_ROOT / "novel" / "2026-12-25_novel_profile-avatar.jpg",
    "monday": MONDAY_DIR / "2026-12-26_monday_profile-avatar-v3.jpg",
}
PROFILE_AVATAR_SUFFIX = {
    "princess-xia": "-v2",
    "monday": "-v3",
}

# Normalized portrait crop boxes on Dramatis Personae (t02_p02.jpeg, 1512x2688)
# (left, top, right, bottom)
CHAR_CROPS = {
    "desires-puppeteer": (0.04, 0.095, 0.495, 0.495),
    "anorien": (0.505, 0.095, 0.96, 0.495),
    "forest-weaver": (0.04, 0.505, 0.495, 0.948),
    "paz-eterna": (0.505, 0.505, 0.96, 0.948),
}

# Art-only subcrops relative to each character plate (excludes top title & bottom bio text; keeps full familiar label)
CHAR_CARD_SUBCROPS = {
    "desires-puppeteer": (0.025, 0.110, 0.975, 0.815),
    "anorien": (0.025, 0.110, 0.975, 0.815),
    "forest-weaver": (0.025, 0.132, 0.975, 0.824),
    "paz-eterna": (0.025, 0.132, 0.975, 0.824),
}

MIME_MAP = {
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
    ".epub": "application/epub+zip",
}


def save_webp(im: Image.Image, dest: Path, max_w: int, quality: int = 84) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGB")
    w, h = im.size
    if w > max_w:
        new_h = round(h * max_w / w)
        resized = im.resize((max_w, new_h), Image.Resampling.LANCZOS)
    else:
        resized = im
    resized.save(dest, "WEBP", quality=quality, method=6)


def export_pair(src: Path, full_dest: Path, thumb_dest: Path, full_w: int = 1280, thumb_w: int = 640) -> None:
    if not src.is_file():
        raise FileNotFoundError(f"Missing source: {src}")
    with Image.open(src) as im:
        save_webp(im, full_dest, max_w=full_w, quality=84)
        save_webp(im, thumb_dest, max_w=thumb_w, quality=78)


def extract_poster(video_path: Path, poster_dest: Path, seek_sec: float = 3.0) -> None:
    poster_dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_png = poster_dest.with_suffix(".tmp.png")
    cmd = [
        "ffmpeg",
        "-y",
        "-loglevel",
        "error",
        "-i",
        str(video_path),
        "-ss",
        f"{seek_sec:.2f}",
        "-frames:v",
        "1",
        str(tmp_png),
    ]
    subprocess.run(cmd, check=True)
    with Image.open(tmp_png) as im:
        save_webp(im, poster_dest, max_w=960, quality=82)
    tmp_png.unlink(missing_ok=True)


def main() -> None:
    if not AI_ART.exists():
        raise FileNotFoundError(
            f"Source archive not found at {AI_ART}. "
            "Create junction to H:\\My Drive\\Collections\\AI-art first."
        )

    # 1. Desire's Fool (24 story pages + 2 bonus plates)
    for i, fn in enumerate(DF_PAGES, start=1):
        export_pair(
            DF_SB / fn,
            OUT_ROOT / "novels" / "desires-fool" / f"page-{i:02d}.webp",
            OUT_ROOT / "novels" / "desires-fool" / f"thumb-{i:02d}.webp",
        )
    for i, fn in enumerate(DF_BONUS, start=1):
        export_pair(
            DF_SB / fn,
            OUT_ROOT / "novels" / "desires-fool" / f"bonus-{i:02d}.webp",
            OUT_ROOT / "novels" / "desires-fool" / f"bonus-thumb-{i:02d}.webp",
        )

    # 2. Not Alone (6 2K PNG pages + 2 bonus plates)
    for i, fn in enumerate(NA_PAGES, start=1):
        export_pair(
            NA_GN / fn,
            OUT_ROOT / "novels" / "not-alone" / f"page-{i:02d}.webp",
            OUT_ROOT / "novels" / "not-alone" / f"thumb-{i:02d}.webp",
        )
    for i, fn in enumerate(NA_BONUS, start=1):
        export_pair(
            NA_GN / fn,
            OUT_ROOT / "novels" / "not-alone" / f"bonus-{i:02d}.webp",
            OUT_ROOT / "novels" / "not-alone" / f"bonus-thumb-{i:02d}.webp",
        )

    # 3. A Flaw — All It Takes Is Only a Crack (12 story pages + 4 bonus plates)
    for i, fn in enumerate(FLAW_PAGES, start=1):
        export_pair(
            FLAW_GN / fn,
            OUT_ROOT / "novels" / "flaw-in-the-heart" / f"page-{i:02d}.webp",
            OUT_ROOT / "novels" / "flaw-in-the-heart" / f"thumb-{i:02d}.webp",
        )
    for i, fn in enumerate(FLAW_BONUS, start=1):
        export_pair(
            FLAW_GN / fn,
            OUT_ROOT / "novels" / "flaw-in-the-heart" / f"bonus-{i:02d}.webp",
            OUT_ROOT / "novels" / "flaw-in-the-heart" / f"bonus-thumb-{i:02d}.webp",
        )

    # 3b. Bittersweet (6 comic pages)
    for i, fn in enumerate(BT_PAGES, start=1):
        export_pair(
            BT_GN / fn,
            OUT_ROOT / "novels" / "bittersweet" / f"page-{i:02d}.webp",
            OUT_ROOT / "novels" / "bittersweet" / f"thumb-{i:02d}.webp",
        )

    # 3c. Never Forgotten, Always — A Hug (2 comic pages)
    for i, fn in enumerate(NFA_PAGES, start=1):
        export_pair(
            NFA_GN / fn,
            OUT_ROOT / "novels" / "never-forgotten-always" / f"page-{i:02d}.webp",
            OUT_ROOT / "novels" / "never-forgotten-always" / f"thumb-{i:02d}.webp",
        )

    # 3c-ii. Night View (4 comic pages)
    for i, fn in enumerate(NV_PAGES, start=1):
        export_pair(
            NV_GN / fn,
            OUT_ROOT / "novels" / "night-view" / f"page-{i:02d}.webp",
            OUT_ROOT / "novels" / "night-view" / f"thumb-{i:02d}.webp",
        )

    # 3c-iii. Nature's Daughters (5 comic pages)
    for i, fn in enumerate(ND_PAGES, start=1):
        export_pair(
            ND_GN / fn,
            OUT_ROOT / "novels" / "natures-daughters" / f"page-{i:02d}.webp",
            OUT_ROOT / "novels" / "natures-daughters" / f"thumb-{i:02d}.webp",
        )

    # 3c-2. Nightmare in Nyctophobia (14 pages: cover + cast sheet + 12 comic pages)
    nn_suffix = {2: "-v4", 7: "-v2", 12: "-v3"}
    for i, fn in enumerate(NN_PAGES, start=1):
        sfx = nn_suffix.get(i, "")
        export_pair(
            NN_GN / fn,
            OUT_ROOT / "novels" / "nightmare-in-nyctophobia" / f"page-{i:02d}{sfx}.webp",
            OUT_ROOT / "novels" / "nightmare-in-nyctophobia" / f"thumb-{i:02d}{sfx}.webp",
        )
    export_pair(
        NN_GN / "2026-12-26_nightmare-in-nyctophobia_bonus-01-witchcraft-magazine.jpg",
        OUT_ROOT / "novels" / "nightmare-in-nyctophobia" / "bonus-01.webp",
        OUT_ROOT / "novels" / "nightmare-in-nyctophobia" / "bonus-thumb-01.webp",
    )

    # 3d. Short story dedicated cover art & inline illustrations
    na_ss = AI_ART / "2026-12-23_Not-Alone" / "short-story"
    export_pair(
        na_ss / "2026-12-26_dream-not-alone_cover-sun-moon_3x4.jpg",
        OUT_ROOT / "fiction" / "dream-not-alone-cover-v3.webp",
        OUT_ROOT / "fiction" / "dream-not-alone-cover-thumb-v3.webp",
    )
    story_inserts = [
        (na_ss / "2026-12-23_dream-not-alone_00_candlelit-embrace_16x9.jpeg", "dream-not-alone-00-candlelit-embrace-still.webp", 1920),
        (na_ss / "2026-12-23_dream-not-alone_01_taking-hands-in-the-ruins_16x9.jpeg", "dream-not-alone-01-taking-hands.webp", 1600),
        (na_ss / "2026-12-23_dream-not-alone_02_cliffside-walk_4x5.jpeg", "dream-not-alone-02-cliffside-walk.webp", 1280),
        (na_ss / "2026-12-23_dream-not-alone_03_sunrise-over-the-city_21x9.jpeg", "dream-not-alone-03-sunrise-city.webp", 1920),
        (na_ss / "2026-12-24_dream-not-alone_04_bonus-alternate-reality_32x9.jpg", "dream-not-alone-04-bonus-ending.webp", 1920),
    ]
    for src_img, out_name, max_w in story_inserts:
        if not src_img.is_file():
            raise FileNotFoundError(f"Missing story illustration: {src_img}")
        with Image.open(src_img) as im:
            save_webp(im, OUT_ROOT / "fiction" / out_name, max_w=max_w, quality=86)

    # 3e. Desire's Fool novella bespoke inline plates (Option C)
    df_novella_inserts = [
        ("2026-12-25_desires-fool-novella_00_empty-stage_16x9.jpg", "00-empty-stage-banner.webp", 1920),
        ("2026-12-25_desires-fool-novella_01_cartographer-map_16x9.jpg", "01-cartographer-map.webp", 1600),
        ("2026-12-25_desires-fool-novella_02_root-rigging_4x3.jpg", "02-root-rigging.webp", 1280),
        ("2026-12-25_desires-fool-novella_03_threshold-arch_16x9.jpg", "03-threshold-arch-banner.webp", 1920),
        ("2026-12-25_desires-fool-novella_04a_puppeteer-descent_3x4.jpg", "04a-puppeteer-descent.webp", 1200),
        ("2026-12-25_desires-fool-novella_04b_twin-visions_16x9.jpg", "04b-twin-visions.webp", 1600),
        ("2026-12-25_desires-fool-novella_05_fools-finale_16x9.jpg", "05-fools-finale-banner.webp", 1920),
        ("2026-12-25_desires-fool-novella_06_necromancers-cue_3x4.jpg", "06-necromancers-cue.webp", 1200),
    ]
    for src_name, out_name, max_w in df_novella_inserts:
        src_img = DF_NOVELLA_PLATES / src_name
        if not src_img.is_file():
            raise FileNotFoundError(f"Missing novella plate: {src_img}")
        with Image.open(src_img) as im:
            save_webp(im, OUT_ROOT / "fiction" / "desires-fool" / out_name, max_w=max_w, quality=86)
    export_pair(
        DF_NOVELLA_PLATES / "2026-12-26_desires-fool-novella_cover-text-free_3x4.jpg",
        OUT_ROOT / "fiction" / "desires-fool-novella-cover.webp",
        OUT_ROOT / "fiction" / "desires-fool-novella-cover-thumb.webp",
    )

    # 3f. The Whispering Hand short story cover & inline plates (dark polluted steampunk set)
    wh_ss = AI_ART / "2026-12-26_The-Whispering-Hand" / "short-story"
    export_pair(
        wh_ss / "2026-12-26_the-whispering-hand_cover-v2-steampunk_3x4.jpg",
        OUT_ROOT / "fiction" / "the-whispering-hand-cover-v2.webp",
        OUT_ROOT / "fiction" / "the-whispering-hand-cover-thumb-v2.webp",
    )
    wh_inserts = [
        ("2026-12-26_the-whispering-hand_01_shack-and-easel-v2-steampunk_16x9.jpg", "01-shack-and-easel-v2.webp", 1920),
        ("2026-12-26_the-whispering-hand_02_ivory-arm-tabletop-v2-steampunk_4x3.jpg", "02-ivory-arm-tabletop-v2.webp", 1600),
        ("2026-12-26_the-whispering-hand_03_single-shadow-v4-steampunk_16x9.jpg", "03-single-shadow-v4.webp", 1920),
    ]
    for src_name, out_name, max_w in wh_inserts:
        src_img = wh_ss / src_name
        if not src_img.is_file():
            raise FileNotFoundError(f"Missing Whispering Hand plate: {src_img}")
        with Image.open(src_img) as im:
            save_webp(im, OUT_ROOT / "fiction" / "whispering-hand" / out_name, max_w=max_w, quality=86)

    # 3g. Small Little Lake short story cover (trimmed full-bleed 3:4) & inline plates
    sll_ss = AI_ART / "2026-12-26_Small-Little-Lake" / "short-story"
    sll_cover = sll_ss / "2026-12-26_small-little-lake_cover_3x4.jpg"
    if not sll_cover.is_file():
        raise FileNotFoundError(f"Missing Small Little Lake cover: {sll_cover}")
    with Image.open(sll_cover) as im:
        cropped = im.crop((47, 47, 817, 1074))
        save_webp(cropped, OUT_ROOT / "fiction" / "small-little-lake-cover.webp", max_w=1280, quality=84)
        save_webp(cropped, OUT_ROOT / "fiction" / "small-little-lake-cover-thumb.webp", max_w=640, quality=78)
    sll_inserts = [
        ("2026-12-26_small-little-lake_01_moon-and-waterfall_16x9.jpg", "01-moon-and-waterfall.webp", 1280),
        ("2026-12-26_small-little-lake_02_girl-painting-by-the-shore_4x3.jpg", "02-girl-painting-by-the-shore.webp", 1280),
        ("2026-12-26_small-little-lake_03_dead-flowers-and-still-water_16x9.jpg", "03-dead-flowers-and-still-water.webp", 1280),
    ]
    for src_name, out_name, max_w in sll_inserts:
        src_img = sll_ss / src_name
        if not src_img.is_file():
            raise FileNotFoundError(f"Missing Small Little Lake plate: {src_img}")
        with Image.open(src_img) as im:
            save_webp(im, OUT_ROOT / "fiction" / "small-little-lake" / out_name, max_w=max_w, quality=84)

    # 3h. Curfew on Cobblestone Street short story cover & continuation plates (Scene 1 reuses wallpaper-late-for-curfew-2k)
    curfew_cover = MONDAY_WALLPAPERS / "2026-12-27_monday_late-for-curfew_watercolor-2k.png"
    export_pair(
        curfew_cover,
        OUT_ROOT / "fiction" / "curfew-on-cobblestone-street-cover.webp",
        OUT_ROOT / "fiction" / "curfew-on-cobblestone-street-cover-thumb.webp",
        full_w=1280,
        thumb_w=640,
    )
    curfew_inserts = [
        ("2026-12-27_curfew_02_pocket-watch.jpeg", "02-pocket-watch.webp", 1920),
        ("2026-12-27_curfew_03_alley-ambush.jpeg", "03-alley-ambush.webp", 1920),
        ("2026-12-27_curfew_04_study-confrontation.jpeg", "04-study-confrontation.webp", 1920),
        ("2026-12-27_curfew_05_harbor-dawn.jpeg", "05-harbor-dawn.webp", 1920),
    ]
    for src_name, out_name, max_w in curfew_inserts:
        src_img = MONDAY_CURFEW / src_name
        if not src_img.is_file():
            raise FileNotFoundError(f"Missing Curfew plate: {src_img}")
        with Image.open(src_img) as im:
            save_webp(im, OUT_ROOT / "fiction" / "curfew-on-cobblestone-street" / out_name, max_w=max_w, quality=86)

    # 3i. Nothing of Life short story cover & inline plates (standalone 2005 story)
    nol_ss = AI_ART / "2026-12-27_Nothing-Of-Life" / "short-story"
    export_pair(
        nol_ss / "2026-12-27_nothing-of-life_cover_3x4.jpg",
        OUT_ROOT / "fiction" / "nothing-of-life-cover.webp",
        OUT_ROOT / "fiction" / "nothing-of-life-cover-thumb.webp",
        full_w=1280,
        thumb_w=640,
    )
    nol_inserts = [
        ("2026-12-27_nothing-of-life_01_cliff-and-frost_16x9.jpg", "01-cliff-and-frost.webp", 1920),
        ("2026-12-27_nothing-of-life_02_the-waiting-figure_4x3.jpg", "02-the-waiting-figure.webp", 1600),
        ("2026-12-27_nothing-of-life_03_warm-sun-and-release_16x9.jpg", "03-warm-sun-and-release.webp", 1920),
    ]
    for src_name, out_name, max_w in nol_inserts:
        src_img = nol_ss / src_name
        if not src_img.is_file():
            raise FileNotFoundError(f"Missing Nothing of Life plate: {src_img}")
        with Image.open(src_img) as im:
            save_webp(im, OUT_ROOT / "fiction" / "nothing-of-life" / out_name, max_w=max_w, quality=86)

    # 4. Character portraits from Dramatis Personae (t02_p02.jpeg)
    dp_src = DF_SB / "2026-12-23_desires-fool_t02_p02.jpeg"
    with Image.open(dp_src) as im:
        save_webp(im, OUT_ROOT / "characters" / "dramatis-personae.webp", max_w=1400, quality=86)
        w, h = im.size
        for slug, (l, t, r, b) in CHAR_CROPS.items():
            crop = im.crop((round(l * w), round(t * h), round(r * w), round(b * h)))
            save_webp(crop, OUT_ROOT / "characters" / f"{slug}.webp", max_w=900, quality=86)
            cl, ct, cr, cb = CHAR_CARD_SUBCROPS[slug]
            cw, ch = crop.size
            card_crop = crop.crop((round(cl * cw), round(ct * ch), round(cr * cw), round(cb * ch)))
            save_webp(card_crop, OUT_ROOT / "characters" / f"{slug}-card.webp", max_w=720, quality=84)

    # Original 2006 Paz Eterna pencil illustration (optional sibling repo)
    if ETERNA2_PENCIL.is_file():
        with Image.open(ETERNA2_PENCIL) as im:
            save_webp(im, OUT_ROOT / "characters" / "paz-eterna-2006-pencil.webp", max_w=1312, quality=86)

    # Character concept art & turnaround sheets (preserve 2K detail on *-2k sheets)
    for out_name, src_path in CONCEPT_SHEETS.items():
        if src_path.is_file():
            with Image.open(src_path) as im:
                max_w = 2048 if out_name.endswith("-2k") else 1280
                save_webp(im, OUT_ROOT / "characters" / "concept" / f"{out_name}.webp", max_w=max_w, quality=88)

    # Standalone Dramatis Personae-style profile avatars (full 3:4 portrait + 4:5 edge-padded card)
    for slug, src_path in PROFILE_AVATARS.items():
        if src_path.is_file():
            suffix = PROFILE_AVATAR_SUFFIX.get(slug, "")
            with Image.open(src_path) as im:
                rgb = im.convert("RGB")
                save_webp(rgb, OUT_ROOT / "characters" / f"{slug}-avatar{suffix}.webp", max_w=900, quality=88)
                w, h = rgb.size
                canvas_w = max(w, round(h * 4 / 5))
                if canvas_w > w:
                    canvas = Image.new("RGB", (canvas_w, h))
                    pad_l = (canvas_w - w) // 2
                    pad_r = canvas_w - w - pad_l
                    canvas.paste(rgb.crop((0, 0, 1, h)).resize((pad_l, h), Image.Resampling.NEAREST), (0, 0))
                    canvas.paste(rgb, (pad_l, 0))
                    canvas.paste(rgb.crop((w - 1, 0, w, h)).resize((pad_r, h), Image.Resampling.NEAREST), (pad_l + w, 0))
                    save_webp(canvas, OUT_ROOT / "characters" / f"{slug}-avatar-card{suffix}.webp", max_w=720, quality=86)
                else:
                    save_webp(rgb, OUT_ROOT / "characters" / f"{slug}-avatar-card{suffix}.webp", max_w=720, quality=86)

    # 4b. World Codex standalone 4:3 key-art scenes
    for slug, fn in WORLD_CODEX_SCENES.items():
        export_pair(
            WORLD_CODEX_DIR / fn,
            OUT_ROOT / "lore" / f"{slug}.webp",
            OUT_ROOT / "lore" / f"{slug}-thumb.webp",
        )

    # 4c. Poems standalone 3:4 full-bleed plates
    poem_plate_suffix = {
        "as-you-sow": "-v2",
        "couple-of-words": "-v2",
        "i-wanna-cry": "-v2",
        "dreams-in-dark": "-v2",
        "dreams-in-dark-monday": "-v2",
        "of-my-soul": "-v2",
        "i-miss-you": "-v2",
    }
    for slug, fn in POEM_PLATES.items():
        suffix = poem_plate_suffix.get(slug, "")
        export_pair(
            POEM_PLATES_DIR / fn,
            OUT_ROOT / "poems" / f"{slug}-plate{suffix}.webp",
            OUT_ROOT / "poems" / f"{slug}-plate-thumb{suffix}.webp",
            full_w=1200,
            thumb_w=720,
        )

    # 4d. Haiku section wide 16:9 ink-and-watercolor scroll header
    haiku_scroll = AI_ART / "2002-2009_Haiku" / "2026-12-24_haiku-header-scroll.jpg"
    if haiku_scroll.is_file():
        export_pair(
            haiku_scroll,
            OUT_ROOT / "poems" / "haiku-scroll-banner.webp",
            OUT_ROOT / "poems" / "haiku-scroll-banner-thumb.webp",
            full_w=1344,
            thumb_w=1280,
        )

    # 5. Short Film (final 0:41 cut; earlier scenes 01-04 in source archive are WIP)
    src_mp4 = NA_VID / "2026-12-23_not-alone_scene-05.mp4"
    if not src_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {src_mp4}")
    dst_mp4 = OUT_ROOT / "films" / "not-alone.mp4"
    dst_mp4.parent.mkdir(parents=True, exist_ok=True)
    if not dst_mp4.exists() or dst_mp4.stat().st_size != src_mp4.stat().st_size:
        shutil.copy2(src_mp4, dst_mp4)
    extract_poster(dst_mp4, OUT_ROOT / "films" / "not-alone-poster.webp", seek_sec=22.0)

    # 5b. Bittersweet Short Musical (0:15)
    bt_mp4 = BT_VID / "2026-12-23_bittersweet_short-musical.mp4"
    if not bt_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {bt_mp4}")
    dst_bt = OUT_ROOT / "films" / "bittersweet.mp4"
    dst_bt.parent.mkdir(parents=True, exist_ok=True)
    if not dst_bt.exists() or dst_bt.stat().st_size != bt_mp4.stat().st_size:
        shutil.copy2(bt_mp4, dst_bt)
    extract_poster(dst_bt, OUT_ROOT / "films" / "bittersweet-poster.webp", seek_sec=7.5)

    # 5c. Bittersweet Monochrome Alternate Perspective (0:15)
    btm_mp4 = BT_VID / "2026-12-23_bittersweet_monochrome-alternate.mp4"
    if not btm_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {btm_mp4}")
    dst_btm = OUT_ROOT / "films" / "bittersweet-monochrome.mp4"
    dst_btm.parent.mkdir(parents=True, exist_ok=True)
    if not dst_btm.exists() or dst_btm.stat().st_size != btm_mp4.stat().st_size:
        shutil.copy2(btm_mp4, dst_btm)
    extract_poster(dst_btm, OUT_ROOT / "films" / "bittersweet-monochrome-poster.webp", seek_sec=13.0)

    # 5d. Desire's Fool Short Films (3 cuts)
    df_videos = [
        ("2026-12-23_desires-fool_act-01_where-the-tethers-meet.mp4", "desires-fool-act-01", 5.5),
        ("2026-12-23_desires-fool_act-02_the-fools-bargain.mp4", "desires-fool-act-02", 5.5),
        ("2026-12-23_desires-fool_teaser_illustrated-stage.mp4", "desires-fool-teaser", 6.0),
    ]
    for src_name, out_slug, seek in df_videos:
        src_v = DF_FILMS / src_name
        if not src_v.is_file():
            raise FileNotFoundError(f"Missing video: {src_v}")
        dst_v = OUT_ROOT / "films" / f"{out_slug}.mp4"
        dst_v.parent.mkdir(parents=True, exist_ok=True)
        if not dst_v.exists() or dst_v.stat().st_size != src_v.stat().st_size:
            shutil.copy2(src_v, dst_v)
        extract_poster(dst_v, OUT_ROOT / "films" / f"{out_slug}-poster.webp", seek_sec=seek)

    # 5e. A Hug — Never Forgotten, Always (0:15 narrated short film)
    ahug_mp4 = NFA_VID / "2026-12-23_a-hug_short-film.mp4"
    if not ahug_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {ahug_mp4}")
    dst_ahug = OUT_ROOT / "films" / "a-hug.mp4"
    dst_ahug.parent.mkdir(parents=True, exist_ok=True)
    if not dst_ahug.exists() or dst_ahug.stat().st_size != ahug_mp4.stat().st_size:
        shutil.copy2(ahug_mp4, dst_ahug)
    extract_poster(dst_ahug, OUT_ROOT / "films" / "a-hug-poster.webp", seek_sec=13.2)

    # 5f. A Crack, A Seam — A Flaw (0:15 9:16 vertical short film)
    flaw_mp4 = FLAW_VID / "2026-12-24_a-crack-a-seam_short-film.mp4"
    if not flaw_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {flaw_mp4}")
    dst_flaw = OUT_ROOT / "films" / "a-crack-a-seam.mp4"
    dst_flaw.parent.mkdir(parents=True, exist_ok=True)
    if not dst_flaw.exists() or dst_flaw.stat().st_size != flaw_mp4.stat().st_size:
        shutil.copy2(flaw_mp4, dst_flaw)
    extract_poster(dst_flaw, OUT_ROOT / "films" / "a-crack-a-seam-poster.webp", seek_sec=11.0)

    # 5g. A Flaw — Merry Xmas Special (0:15 16:9 seasonal short film)
    flaw_xmas_mp4 = FLAW_VID / "2026-12-24_a-flaw_xmas-special.mp4"
    if not flaw_xmas_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {flaw_xmas_mp4}")
    dst_flaw_xmas = OUT_ROOT / "films" / "a-flaw-xmas.mp4"
    dst_flaw_xmas.parent.mkdir(parents=True, exist_ok=True)
    if not dst_flaw_xmas.exists() or dst_flaw_xmas.stat().st_size != flaw_xmas_mp4.stat().st_size:
        shutil.copy2(flaw_xmas_mp4, dst_flaw_xmas)
    extract_poster(dst_flaw_xmas, OUT_ROOT / "films" / "a-flaw-xmas-poster.webp", seek_sec=12.0)

    # 5h. Monday — Blood Moon Ambush (0:15 9:16 vertical short film)
    monday_mp4 = MONDAY_VID / "2026-12-26_monday_ambush_short-film.mp4"
    if not monday_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {monday_mp4}")
    dst_monday = OUT_ROOT / "films" / "monday-blood-moon-ambush.mp4"
    dst_monday.parent.mkdir(parents=True, exist_ok=True)
    if not dst_monday.exists() or dst_monday.stat().st_size != monday_mp4.stat().st_size:
        shutil.copy2(monday_mp4, dst_monday)
    extract_poster(dst_monday, OUT_ROOT / "films" / "monday-blood-moon-ambush-poster.webp", seek_sec=0.3)

    # 5i. Demon Hunter — New Year 2027 Special (0:25 9:16 vertical short film)
    ny_mp4 = MONDAY_VID / "2026-12-26_monday-anorien_new-year-2027_short-film.mp4"
    if not ny_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {ny_mp4}")
    dst_ny = OUT_ROOT / "films" / "demon-hunter-new-year-2027.mp4"
    dst_ny.parent.mkdir(parents=True, exist_ok=True)
    if not dst_ny.exists() or dst_ny.stat().st_size != ny_mp4.stat().st_size:
        shutil.copy2(ny_mp4, dst_ny)
    extract_poster(dst_ny, OUT_ROOT / "films" / "demon-hunter-new-year-2027-fireworks-v2.webp", seek_sec=14.0)
    extract_poster(dst_ny, OUT_ROOT / "films" / "demon-hunter-new-year-2027-kopi-v2.webp", seek_sec=5.0)

    # 5j. Starlight & Dragon Flame — New Year 2027 Song (0:35 9:16 vertical short film)
    ny2_mp4 = MONDAY_VID / "2026-12-27_monday-anorien_froud-new-year-2027_short-film.mp4"
    if not ny2_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {ny2_mp4}")
    dst_ny2 = OUT_ROOT / "films" / "starlight-dragon-froud-new-year-2027.mp4"
    dst_ny2.parent.mkdir(parents=True, exist_ok=True)
    if not dst_ny2.exists() or dst_ny2.stat().st_size != ny2_mp4.stat().st_size:
        shutil.copy2(ny2_mp4, dst_ny2)
    extract_poster(dst_ny2, OUT_ROOT / "films" / "starlight-dragon-froud-new-year-2027-poster-v2.webp", seek_sec=11.2)

    # 5k. Curfew on Cobblestone Street (0:21 16:9 animated short film)
    curfew_mp4 = MONDAY_VID / "2026-12-27_monday_curfew-on-cobblestone-street_short-film.mp4"
    if not curfew_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {curfew_mp4}")
    dst_curfew = OUT_ROOT / "films" / "curfew-on-cobblestone-street.mp4"
    dst_curfew.parent.mkdir(parents=True, exist_ok=True)
    if not dst_curfew.exists() or dst_curfew.stat().st_size != curfew_mp4.stat().st_size:
        shutil.copy2(curfew_mp4, dst_curfew)
    extract_poster(dst_curfew, OUT_ROOT / "films" / "curfew-on-cobblestone-street-poster.webp", seek_sec=5.5)

    # 5l. Curfew on Cobblestone Street — Noir Short Film (0:54 1080p 16:9 narrated cut)
    curfew_noir_mp4 = MONDAY_DIR / "curfew2" / "render" / "curfew-on-cobblestone-street_master-1080p.mp4"
    curfew_noir_thumb = MONDAY_DIR / "curfew2" / "2026-12-27_curfew2_04_alley-ambush.jpeg"
    if not curfew_noir_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {curfew_noir_mp4}")
    dst_curfew_noir = OUT_ROOT / "films" / "curfew-on-cobblestone-street-noir.mp4"
    dst_curfew_noir.parent.mkdir(parents=True, exist_ok=True)
    if not dst_curfew_noir.exists() or dst_curfew_noir.stat().st_size != curfew_noir_mp4.stat().st_size:
        shutil.copy2(curfew_noir_mp4, dst_curfew_noir)
    if curfew_noir_thumb.is_file():
        with Image.open(curfew_noir_thumb) as im:
            rgb = im.convert("RGB")
            w, h = rgb.size
            tr = 16 / 9
            if abs(w / h - tr) > 0.01:
                if w / h > tr:
                    nw = round(h * tr)
                    rgb = rgb.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
                else:
                    nh = round(w / tr)
                    rgb = rgb.crop((0, (h - nh) // 2, w, (h + nh) // 2))
            save_webp(rgb, OUT_ROOT / "films" / "curfew-on-cobblestone-street-noir-poster.webp", max_w=960, quality=82)
    else:
        extract_poster(dst_curfew_noir, OUT_ROOT / "films" / "curfew-on-cobblestone-street-noir-poster.webp", seek_sec=22.0)

    # 5m. Curfew on Cobblestone Street v2 — film concept stills & impact montage frames
    # (S1, S3a, and S6 match SHA-256 of late-for-curfew, 02-pocket-watch, and 05-harbor-dawn; reused in gallery.ts)
    curfew2_dir = MONDAY_DIR / "curfew2"
    curfew2_stills = [
        (curfew2_dir / "2026-12-27_curfew2_02_watchers-in-the-brick.jpeg", "02-watchers-in-the-brick.webp"),
        (curfew2_dir / "2026-12-28_curfew2_03b_insert-watch-ecu.jpeg", "03b-watch-insert.webp"),
        (curfew2_dir / "2026-12-27_curfew2_04_alley-ambush.jpeg", "04-alley-ambush.webp"),
        (curfew2_dir / "2026-12-28_curfew2_04b_insert-horlicks-eyes-cu.jpeg", "04b-horlicks-eyes-insert.webp"),
        (curfew2_dir / "2026-12-27_curfew2_05_back-room-den.jpeg", "05-back-room-den-v11.webp"),
        (curfew2_dir / "2026-12-27_curfew2_07_archway-outro.jpeg", "07-archway-outro.webp"),
        (curfew2_dir / "video" / "impact_frames" / "IF1_lantern-paw-sweep.jpg", "if1-lantern-paw-sweep.webp"),
        (curfew2_dir / "video" / "impact_frames" / "IF2_wererat-tumble.jpg", "if2-wererat-tumble.webp"),
        (curfew2_dir / "video" / "impact_frames" / "IF3_puddle-shockwave.jpg", "if3-puddle-shockwave.webp"),
    ]
    for src_img, out_name in curfew2_stills:
        if src_img.is_file():
            with Image.open(src_img) as im:
                save_webp(im, OUT_ROOT / "gallery" / "curfew-v2" / out_name, max_w=1920, quality=86)

    # 5n. Dreams in Dark — Visual Poem (0:54 1080p 16:9 narrated short film)
    did_mp4 = MONDAY_VID / "2026-12-30_monday_dreams-in-dark_short-film-1080p.mp4"
    did_poster_src = MONDAY_VID / "2026-12-30_monday_dreams-in-dark_poster.jpg"
    if not did_mp4.is_file():
        raise FileNotFoundError(f"Missing video: {did_mp4}")
    dst_did = OUT_ROOT / "films" / "dreams-in-dark.mp4"
    dst_did.parent.mkdir(parents=True, exist_ok=True)
    if not dst_did.exists() or dst_did.stat().st_size != did_mp4.stat().st_size:
        shutil.copy2(did_mp4, dst_did)
    if did_poster_src.is_file():
        with Image.open(did_poster_src) as im:
            save_webp(im, OUT_ROOT / "films" / "dreams-in-dark-poster.webp", max_w=960, quality=82)
    else:
        extract_poster(dst_did, OUT_ROOT / "films" / "dreams-in-dark-poster.webp", seek_sec=30.0)

    # 5o. Dreams in Dark — Mandarin Edition (暗夜之梦, 0:54 1080p 16:9, youqing score)
    did_zh_mp4 = MONDAY_VID / "2026-12-30_monday_dreams-in-dark_zh-short-film-1080p-v11.mp4"
    if did_zh_mp4.is_file():
        dst_did_zh = OUT_ROOT / "films" / "dreams-in-dark-zh.mp4"
        dst_did_zh.parent.mkdir(parents=True, exist_ok=True)
        if not dst_did_zh.exists() or dst_did_zh.stat().st_size != did_zh_mp4.stat().st_size:
            shutil.copy2(did_zh_mp4, dst_did_zh)

    # 6. EPUB 3 downloadable editions
    epubs = [
        (DF_SB / "Desires-Fool_eterna2.epub", OUT_ROOT / "epubs" / "Desires-Fool_eterna2.epub"),
        (NA_GN / "Not-Alone_eterna2.epub", OUT_ROOT / "epubs" / "Not-Alone_eterna2.epub"),
        (BT_GN / "Bittersweet_eterna2.epub", OUT_ROOT / "epubs" / "Bittersweet_eterna2.epub"),
    ]
    for src_epub, dst_epub in epubs:
        if src_epub.is_file():
            dst_epub.parent.mkdir(parents=True, exist_ok=True)
            if not dst_epub.exists() or dst_epub.stat().st_size != src_epub.stat().st_size:
                shutil.copy2(src_epub, dst_epub)

    # 6b. Downloadable 4K wallpaper JPEG masters (gallery/wallpapers/)
    wallpaper_4k = [
        (MONDAY_WALLPAPERS / "2026-12-27_monday_deadpan-high-tea_watercolor-4k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-deadpan-high-tea-4k.jpg"),
        (MONDAY_WALLPAPERS / "2026-12-27_monday_late-for-curfew_watercolor-4k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-late-for-curfew-4k.jpg"),
        (MONDAY_WALLPAPERS / "2026-12-27_monday_no-fishing-after-midnight_watercolor-4k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-no-fishing-after-midnight-4k.jpg"),
        (MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_2k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-dreams-in-dark-2k.jpg"),
        (MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_parapet-2k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-dreams-in-dark-parapet-2k.jpg"),
        (MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_veils-portrait-2k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-dreams-in-dark-veils-portrait-2k.jpg"),
        (MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_freeborn-plains-2k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-dreams-in-dark-freeborn-plains-2k.jpg"),
        (MONDAY_WALLPAPERS / "2026-12-30_monday_dreams-in-dark_moonless-2k.jpg", OUT_ROOT / "gallery" / "wallpapers" / "monday-dreams-in-dark-moonless-2k.jpg"),
    ]
    for src_jpg, dst_jpg in wallpaper_4k:
        if src_jpg.is_file():
            dst_jpg.parent.mkdir(parents=True, exist_ok=True)
            if not dst_jpg.exists() or dst_jpg.stat().st_size != src_jpg.stat().st_size:
                shutil.copy2(src_jpg, dst_jpg)

    # 6c. Blog making-of process plates (blog/curfew-on-cobblestone-street/)
    blog_proc = MONDAY_CURFEW / "process"
    blog_out = OUT_ROOT / "blog" / "curfew-on-cobblestone-street"
    blog_plates = [
        ("2026-12-27_curfew_process_01_stage1-concept.jpg", "stage1-concept.webp", 1280, 82),
        ("2026-12-27_curfew_process_02_stage2a-ink-layout.png", "stage2a-ink-layout.webp", 1280, 82),
        ("2026-12-27_curfew_process_03_stage3-burton-70-30.png", "stage3-burton-70-30.webp", 1280, 82),
        ("2026-12-27_horlicks_watercolor-paintbrush-vignette-2k.png", "horlicks-paintbrush.webp", 960, 84),
    ]
    for src_name, dst_name, max_w, q in blog_plates:
        src_img = blog_proc / src_name
        if src_img.is_file():
            blog_out.mkdir(parents=True, exist_ok=True)
            with Image.open(src_img) as im:
                save_webp(im, blog_out / dst_name, max_w=max_w, quality=q)

    # 6d. About page creator avatar (about/eterna2-island.webp)
    about_src = CONCEPT_ROOT / "eterna2" / "2026-12-27_eterna2_about-island-avatar.jpg"
    if about_src.is_file():
        with Image.open(about_src) as im:
            save_webp(im, OUT_ROOT / "about" / "eterna2-island.webp", max_w=960, quality=86)

    # 6e. Making-of v2 blog post S5 before/after plates (v5 reuses gallery/curfew-v2/05-back-room-den.webp)
    s5_blog_out = OUT_ROOT / "blog" / "the-making-of-curfew-on-cobblestone-street"
    s5_archive = MONDAY_DIR / "curfew2" / "archive"
    s5_before_plates = [
        (s5_archive / "2026-12-27_curfew2_05_back-room-den_v1.jpeg", "s5-v1-original.webp"),
        (s5_archive / "2026-12-27_curfew2_05_back-room-den_v2.jpeg", "s5-v2-before-pillow.webp"),
    ]
    # Note: zoomed Before/After cutout cards (s5-cut-monday, s5-cut-ledger, s5-cut-crate) are generated
    # by a dedicated split-crop step (kept intact in OUT_ROOT/blog/the-making-of-curfew-on-cobblestone-street/).
    for src_img, dst_name in s5_before_plates:
        if src_img.is_file():
            s5_blog_out.mkdir(parents=True, exist_ok=True)
            with Image.open(src_img) as im:
                save_webp(im, s5_blog_out / dst_name, max_w=1280, quality=84)

    # 7. Write R2 upload manifest
    manifest_entries = []
    total_bytes = 0
    for file_path in sorted(OUT_ROOT.rglob("*")):
        if not file_path.is_file() or file_path.name == "media-manifest.json":
            continue
        rel = file_path.relative_to(OUT_ROOT).as_posix()
        size = file_path.stat().st_size
        total_bytes += size
        mime = MIME_MAP.get(file_path.suffix.lower()) or mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
        manifest_entries.append({"key": rel, "bytes": size, "contentType": mime})

    manifest_path = OUT_ROOT / "media-manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "count": len(manifest_entries),
                "totalBytes": total_bytes,
                "assets": manifest_entries,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Prepared {len(manifest_entries)} files ({total_bytes / (1024 * 1024):.2f} MB) -> {OUT_ROOT}")


if __name__ == "__main__":
    main()
