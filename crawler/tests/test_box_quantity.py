"""박스 묶음 판매의 1박스 단가 계산.  실행: python -m unittest tests.test_box_quantity (crawler 폴더)"""
import unittest

from lib.box_price_search import VerifiedBoxQuote, _box_unit_price, parse_box_quantity, resolve_bunjang_box_price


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


if __name__ == "__main__":
    unittest.main()
