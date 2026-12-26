"""박스 묶음 판매의 1박스 단가 계산과 세트 이름 판별.  실행: python -m unittest tests.test_box_quantity (crawler 폴더)"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seeds"))  # kr_sets

from lib.box_price_search import (  # noqa: E402
    VerifiedBoxQuote,
    _box_unit_price,
    _title_matches_set,
    is_jp_box_listing,
    parse_box_quantity,
    resolve_bunjang_box_price,
)


class BoxQuantityTest(unittest.TestCase):
    def test_quantity(self):
        cases = {
            "포켓몬카드 파동시커 한글판 미개봉박스 2개": 2,
            "파동시커 2박스": 2,
            "파동시커 2 BOX": 2,
            "파동시커 박스 x2": 2,
            "파동시커 박스x3 미개봉": 3,
            "파동시커 박스 2": 2,
            "파동시커 두박스": 2,
            "파동시커 미개봉 세 박스": 3,
            "파동시커 박스 두개": 2,
            "인페르노X 박스 (2개)": 2,
            "포켓몬카드151 2박스": 2,
            "포켓몬카드 한카톤(30박스) vstar 유니버스 판매합니다.": 30,
            "포켓몬카드 메가브레이브9박스351000원.슈링크완벽": 9,
            # 1박스로 봐야 하는 글
            "파동시커 미개봉 박스": 1,
            "파동시커 1박스": 1,
            "파동시커 박스 1개": 1,
            "포켓몬카드151 박스": 1,
            "포켓몬 25주년 기념 박스": 1,
            "파동시커 박스 30팩": 1,
            "파동시커 박스 (30개입)": 1,
            "파동시커 박스 모두 개봉 안함": 1,
            "파동시커 박스 + 프로모팩 2개": 1,
            "파동시커 박스 2개 (개당 가격)": 1,
            "파동시커 박스 재고 3개": 1,
            "메가드림 ex 박스": 1,
            "슈링크0.포켓몬카드 파동시커 1박스48500원.6박스있어요": 1,
            "인페르노x 포켓몬카드 슈링크0 두박스 있습니다": 1,
            "포켓몬 박스 2026년": 1,
        }
        for title, expected in cases.items():
            with self.subTest(title):
                self.assertEqual(parse_box_quantity(title), expected)

    def test_unit_price(self):
        self.assertEqual(_box_unit_price(110_000, "파동시커 한글판 미개봉박스 2개"), 55_000)
        self.assertIsNone(_box_unit_price(700_000, "파동시커 1카톤"))

    def test_one_bad_trade_does_not_move_the_price(self):
        quotes = [VerifiedBoxQuote(price=p, updated_at=0, pid=str(p)) for p in (50_000, 55_900, 110_000)]
        self.assertEqual(resolve_bunjang_box_price(quotes, [])[0], 55_900)

    def test_sword_and_shield_titles(self):
        sword = {
            "포켓몬카드게임 소드 확장팩 1박스": True,
            "포켓몬카드게임 소드 & 실드 소드 확장팩 박스(정품)": True,
            "자산어보 한국 영화 굿즈 메가박스 오리지널 티켓 에피소드 티켓": False,
            "rg 더블오 건담 세븐소드 인스펙션 미개봉": False,
            "박스손상 반프레스토 피규어 소드 아트 온라인 키리토": False,
            "포켓몬 카드 게임 소드&실드 프레셔스 컬렉터 박스/한글판": False,
            "포켓몬카드 박스 급처!!! (소드,실드,초전)": False,
        }
        shield = {
            "포켓몬카드 실드 확장팩 박스 미개봉": True,
            "포켓몬 카드 게임 소드&실드 실드 박스": True,
            "90s 크리스찬디올 일본판 실드 로고 케이블 니트 스웨터": False,
            "포켓몬 카드 게임 아비스아이 박스 + 냐옹데크 실드": False,
            "(미개봉) 포켓몬 TCG 소드&실드 25주년 골든 박스 (일어판)": False,
        }
        for name, code, cases in (("소드", "S1W", sword), ("실드", "S1H", shield)):
            for title, expected in cases.items():
                with self.subTest(title):
                    self.assertEqual(_title_matches_set(title, name, code), expected)

    def test_japanese_box_excludes_other_products(self):
        cases = [
            ("어비스아이 일판 박스", "어비스아이", "MG6", True),
            ("[영판/북미판] 포켓몬 pitch black ETB / 어비스아이 엘리트 트레이너 박스", "어비스아이", "MG6", False),
            ("유희왕 OCG 듀얼 몬스터즈 25주년 기념 박스 (일어판)", "25주년 기념", "CEL", False),
        ]
        for title, name, code, expected in cases:
            with self.subTest(title):
                self.assertEqual(is_jp_box_listing(title, name, code, 51_300, 90_000, 1_700), expected)


if __name__ == "__main__":
    unittest.main()
