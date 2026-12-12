"""
파동시커(MG8 / JP: M7) 시드 — 사이트에 노출하는 RR 이상 44장.

- 기본 78장 중 RR 8장 + 시크릿 36장 (AR 12 / SR 17 / SAR 6 / MUR 1)
- 발매일: KR 2026-12-23 (카드샵 선행 12-18), JP 2026-11-27
- 한글판 발매 전이라 그림은 일본판이다. RR: pokemon-card.com, 079~114: R2에 올려 둔 사본
- 한글명: pokemoncard.co.kr/card/1004 와 공식 카드검색의 같은 이름 카드.
  UNCONFIRMED 3장은 공식 한글명이 아직 없어 번역한 이름 → 발매 후 확인

이미 있는 카드는 건드리지 않고 없는 번호만 추가한다.

  python seed_hadou_seeker.py --apply
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.stdout.reconfigure(encoding="utf-8")

from kr_sets import KR_BY_CODE  # noqa: E402
from lib.rarity_rank import rank_for_rarity  # noqa: E402
from utils.db import get_supabase  # noqa: E402

SET_CODE = "MG8"
UNCONFIRMED = {100, 103, 104}

JP = "https://www.pokemon-card.com/assets/images/card_images/large/M7/"
R2 = "https://img.cardory.cc/bills-archive.nyc3.cdn.digitaloceanspaces.com/assets/products/aura-seeker/cards/"

RR_IMAGES = {
    8: "050863_P_JIXYUKAINIEKKUSU.jpg",
    20: "050875_P_FUROZERUIEKKUSU.jpg",
    30: "050885_P_MABUSORUZETTOIEKKUSU.jpg",
    31: "050886_P_SHINBORAIEKKUSU.jpg",
    54: "050909_P_MKIRAFURORUIEKKUSU.jpg",
    57: "050912_P_MRUKARIOZETTOIEKKUSU.jpg",
    59: "050914_P_TOGEDEMARUIEKKUSU.jpg",
    67: "050922_P_MGABURIASUZETTOIEKKUSU.jpg",
}

SCEPTILE = ("나무킹 ex", "ジュカインex", "Sceptile ex")
FLOATZEL = ("플로젤 ex", "フローゼルex", "Floatzel ex")
ABSOL = ("메가앱솔Z ex", "メガアブソルZex", "Mega Absol Z ex")
SIGILYPH = ("심보러 ex", "シンボラーex", "Sigilyph ex")
GLIMMORA = ("메가킬라플로르 ex", "メガキラフロルex", "Mega Glimmora ex")
LUCARIO = ("메가루카리오Z ex", "メガルカリオZex", "Mega Lucario Z ex")
TOGEDEMARU = ("토게데마루 ex", "トゲデマルex", "Togedemaru ex")
GARCHOMP = ("메가한카리아스Z ex", "メガガブリアスZex", "Mega Garchomp Z ex")
KORRINA = ("코르니의 진심", "コルニの本気", "")
WAKE = ("맥실러의 열혈", "マキシの熱血", "")

# 번호, 등급, (한글명, 일본어명, 영문명)
CARDS: list[tuple[int, str, tuple[str, str, str]]] = [
    (8, "RR", SCEPTILE),
    (20, "RR", FLOATZEL),
    (30, "RR", ABSOL),
    (31, "RR", SIGILYPH),
    (54, "RR", GLIMMORA),
    (57, "RR", LUCARIO),
    (59, "RR", TOGEDEMARU),
    (67, "RR", GARCHOMP),
    (79, "AR", ("모다피", "マダツボミ", "Bellsprout")),
    (80, "AR", ("나인테일", "キュウコン", "Ninetales")),
    (81, "AR", ("거북왕", "カメックス", "Blastoise")),
    (82, "AR", ("브이젤", "ブイゼル", "Buizel")),
    (83, "AR", ("하랑우탄", "ヤレユータン", "Oranguru")),
    (84, "AR", ("브리무음", "ブリムオン", "Hatterene")),
    (85, "AR", ("리오르", "リオル", "Riolu")),
    (86, "AR", ("루차불", "ルチャブル", "Hawlucha")),
    (87, "AR", ("대여르", "タイレーツ", "Falinks")),
    (88, "AR", ("초롱순", "キラーメ", "Glimmet")),
    (89, "AR", ("페르시온", "ペルシアン", "Persian")),
    (90, "AR", ("레지기가스", "レジギガス", "Regigigas")),
    (91, "SR", SCEPTILE),
    (92, "SR", FLOATZEL),
    (93, "SR", ABSOL),
    (94, "SR", SIGILYPH),
    (95, "SR", GLIMMORA),
    (96, "SR", LUCARIO),
    (97, "SR", TOGEDEMARU),
    (98, "SR", GARCHOMP),
    (99, "SR", ("포켓기어3.0", "ポケギア3.0", "Pokégear 3.0")),
    (100, "SR", ("인연의 어깨띠", "きずなのタスキ", "")),
    (101, "SR", KORRINA),
    (102, "SR", WAKE),
    (103, "SR", ("리포터", "レポーター", "")),
    (104, "SR", ("파이트 아레나", "ファイトアリーナ", "")),
    (105, "SR", ("텔레패스 초 에너지", "テレパス超エネルギー", "")),
    (106, "SR", ("섀도 악 에너지", "シャドー悪エネルギー", "")),
    (107, "SR", ("마그넷 강철 에너지", "マグネット鋼エネルギー", "")),
    (108, "SAR", ABSOL),
    (109, "SAR", SIGILYPH),
    (110, "SAR", LUCARIO),
    (111, "SAR", GARCHOMP),
    (112, "SAR", KORRINA),
    (113, "SAR", WAKE),
    (114, "MUR", LUCARIO),
]


def image_url(num: int) -> str:
    return JP + RR_IMAGES[num] if num in RR_IMAGES else f"{R2}{SECRET_FILES[num]}"


SECRET_FILES: dict[int, str] = {
    79: "m7-079_bellsprout-ar.webp",
    80: "m7-080_ninetales-ar.webp",
    81: "m7-081_blastoise-ar-cropped.webp",
    82: "m7-082_buizel-ar.webp",
    83: "m7-083_oranguru-ar.webp",
    84: "m7-084_hatterene-ar-cropped.webp",
    85: "m7-085_riolu-ar.webp",
    86: "m7-086_hawlucha-ar-cropped.webp",
    87: "m7-087_falinks-ar.webp",
    88: "m7-088_glimmet-ar.webp",
    89: "m7-089_persian-ar.webp",
    90: "m7-090_regigigas-ar.webp",
    91: "m7-091_sceptile-ex-sr.webp",
    92: "m7-092_floatzel-ex-sr.webp",
    93: "m7-093_mega-absol-z-ex-sr.webp",
    94: "m7-094_sigilyph-ex-sr.webp",
    95: "m7-095_mega-glimmora-ex-sr.webp",
    96: "m7-096_mega-lucario-z-ex-sr.webp",
    97: "m7-097_togedemaru-ex-sr.webp",
    98: "m7-098_mega-garchomp-z-ex-sr.webp",
    99: "m7-099_pokegear-3-0-sr.webp",
    100: "m7-100_bond-sash-sr.webp",
    101: "m7-101_korrinas-full-force-sr.webp",
    102: "m7-102_crasher-wakes-fervor-sr.webp",
    103: "m7-103_reporter-sr.webp",
    104: "m7-104_fight-arena-sr.webp",
    105: "m7-105_telepathic-psychic-energy-sr.webp",
    106: "m7-106_shadowy-darkness-energy-sr.webp",
    107: "m7-107_magnetic-metal-energy-sr.webp",
    108: "m7-108_mega-absol-z-ex-sar.webp",
    109: "m7-109_sigilyph-ex-sar.webp",
    110: "m7-110_mega-lucario-z-ex-sar-cropped.webp",
    111: "m7-111_mega-garchomp-z-ex-sar.webp",
    112: "m7-112_korrinas-full-force-sar.webp",
    113: "m7-113_crasher-wakes-fervor-sar-straight.webp",
    114: "m7-114_mega-lucario-z-ex-mur.webp",
}


def main() -> None:
    meta = KR_BY_CODE[SET_CODE]
    sb = get_supabase()
    found = sb.table("card_sets").select("id").eq("set_code", SET_CODE).execute().data
    have: set[str] = set()
    if found:
        rows = sb.table("cards").select("card_number").eq("set_id", found[0]["id"]).execute().data
        have = {r["card_number"] for r in rows or []}
    new = [c for c in CARDS if f"{c[0]:03d}/078" not in have]
    print(f"{meta.name_kr}({SET_CODE}): 이미 있음 {len(have)}장, 추가 {len(new)}장")
    if "--apply" not in sys.argv:
        print("시험 모드 — 저장하려면 --apply")
        return

    if found:
        set_id = found[0]["id"]
    else:
        set_id = sb.table("card_sets").insert({
            "set_code": SET_CODE,
            "name_kr": meta.name_kr,
            "name_jp": "ハドウシーカー",
            "name_en": "Hadou Seeker",
            "released_at": meta.released_at,
            "image_url": meta.box_image_kr,
        }).execute().data[0]["id"]
    if new:
        sb.table("cards").insert([{
            "set_id": set_id,
            "card_number": f"{num:03d}/078",
            "name_kr": kr,
            "name_jp": jp,
            "name_en": en or kr,
            "rarity": rarity,
            "rarity_rank": rank_for_rarity(rarity),
            "image_url": image_url(num),
            "image_color": "from-slate-600 via-slate-700 to-slate-800",
        } for num, rarity, (kr, jp, en) in new]).execute()
    print(f"저장 완료 set_id={set_id}")


if __name__ == "__main__":
    main()
