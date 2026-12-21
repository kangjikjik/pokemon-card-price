"""
한국 공식 발매 기준 확장팩 마스터
- 발매일: pokemoncard.co.kr / 사용자 확인 한국 공식 일정
- 한글명·박스: collectory set_code_ko / pokemonkorea.co.kr
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone


@dataclass(frozen=True)
class KrSet:
    code: str
    name_kr: str
    released_at: str
    box_image_kr: str = ""
    bs_code: str = ""
    collectory_id: str = ""
    msrp_pack_kr: int = 0
    msrp_box_kr: int = 0
    pokemoncard_page: int = 0
    presale_at: str = ""  # 카드샵 선행 발매일 (정식 발매보다 먼저 팔 때만)


# featured 80 — 한국 발매일 최신순 (pokemoncard.co.kr 검증)
KR_SETS: list[KrSet] = [
    KrSet("MG8", "파동시커", "2026-12-23",
          "/set-boxes/MG8.png",
          "", "", 1500, 45000, 1004, presale_at="2026-12-18"),
    KrSet("MG7", "스톰에메랄다", "2026-08-21",
          "/set-boxes/MG7.png",
          "BS2026005", "4b9ecd94-4ac4-4fb0-a93a-d7d8b0771ed1", 1500, 45000, 938),
    KrSet("MG6", "어비스아이", "2026-06-26",
          "/set-boxes/MG6.png",
          "BS2026004", "111a2e55-8991-414b-a5da-009b3553e6cd", 1500, 45000, 907),
    KrSet("MG5a", "닌자스피너", "2026-05-01",
          "/set-boxes/MG5a.png",
          "BS2026003", "bc61e985-47aa-4517-9c42-13dc16d3cc1f", 1000, 30000, 887),
    KrSet("MG5", "니힐제로", "2026-03-13",
          "/set-boxes/MG5.png",
          "BS2026002", "779b97e1-9d5e-4528-8a74-b3aefd223997", 1000, 30000, 869),
    KrSet("MG4a", "MEGA 드림 ex", "2026-01-23",
          "/set-boxes/MG4a.png",
          "BS2025015", "ede55e39-375f-43ba-b325-5a8d3d46cd29", 5000, 50000, 859),
    KrSet("MG4", "인페르노X", "2025-11-28",
          "/set-boxes/MG4.png",
          "BS2025014", "0c45e861-b485-4e7c-a8a7-ed0648871155", 1000, 30000, 838),
    KrSet("MG3a", "메가심포니아", "2025-09-26",
          "/set-boxes/MG3a.png",
          "BS2025010", "15763fb1-bd5b-4796-95a6-fd108d2eb63a", 1000, 30000, 815),
    KrSet("MG3", "메가브레이브", "2025-09-26",
          "/set-boxes/MG3.png",
          "BS2025009", "18f1f6e3-0e92-41b6-9ad9-9636dae7f96e", 1000, 30000, 816),
    KrSet("MG2a", "화이트플레어", "2025-08-01",
          "/set-boxes/MG2a.png",
          "BS2025008", "7dfcee5a-5e1a-4886-9694-44020932b47b", 2000, 40000, 796),
    KrSet("MG2", "블랙볼트", "2025-08-01",
          "/set-boxes/MG2.png",
          "BS2025007", "c27f3624-b3fc-4ad2-9e1c-e0763d10a5a7", 2000, 40000, 797),
    KrSet("MG1b", "로켓단의 영광", "2025-06-20",
          "/set-boxes/MG1b.png",
          "BS2025006", "40147c73-4a1e-412c-aa48-ee697f9c3e14", 1000, 30000, 785),
    KrSet("MG1a", "열풍의 아레나", "2025-05-16",
          "/set-boxes/MG1a.png",
          "BS2025005", "484c50a2-3074-4289-bd13-22adcb984030", 1000, 30000, 772),
    KrSet("SV8a", "배틀파트너즈", "2025-03-21",
          "/set-boxes/SV8a.png",
          "BS2025001", "931578b6-e8a8-4159-88a1-3c8a2ddb62b4", 1000, 30000, 731),
    KrSet("SV8", "테라스탈 페스타 ex", "2025-01-22",
          "/set-boxes/SV8.png",
          "BS2024019", "9aa6463d-4e40-4117-bea2-2faa891b8843", 5000, 50000, 708),
    KrSet("SV7", "초전브레이커", "2024-11-27",
          "/set-boxes/SV7.png",
          "BS2024017", "44ed33eb-c792-421f-8525-4510c91c109d", 1000, 30000, 675),
    KrSet("SV6a", "낙원드래고나", "2024-10-30",
          "/set-boxes/SV6a.png",
          "BS2024016", "bc61bb32-0fa4-4e1a-b1c0-69b33c41a36f", 1000, 30000, 668),
    KrSet("SV6", "스텔라미라클", "2024-09-06",
          "/set-boxes/SV6.png",
          "BS2024012", "9873622e-5c12-4c7e-b0a0-e3936644325c", 1000, 30000, 659),
    KrSet("SV5a", "나이트원더러", "2024-08-09",
          "/set-boxes/SV5a.png",
          "BS2024011", "bbee3837-55ea-4980-8ee1-e8e0cc545163", 1000, 30000, 650),
    KrSet("SV5K", "변환의 가면", "2024-06-21",
          "/set-boxes/SV5K.png",
          "BS2024008", "d78b78c0-7a4a-453a-a00d-410f7e513e5c", 1000, 30000, 642),
    KrSet("SV5M", "크림슨헤이즈", "2024-05-24",
          "/set-boxes/SV5M.png",
          "BS2024007", "6e1478e0-1136-4891-b306-9fd15af573b3", 1000, 30000, 636),
    KrSet("SV4x", "사이버저지", "2024-03-06",
          "/set-boxes/SV4x.png",
          "BS2024005", "41ef4da6-36d9-473f-8098-d09a6f4f1a18", 1000, 30000, 616),
    KrSet("SV4", "와일드포스", "2024-03-06",
          "/set-boxes/SV4.png",
          "BS2024004", "4cfdf0c9-3712-450a-9b94-dfec8bdf03ef", 1000, 30000, 617),
    KrSet("SV4a", "샤이니 트레저 ex", "2024-01-26",
          "/set-boxes/SV4a.png",
          "BS2024001", "43856548-fd3a-4ef2-bf29-56a7f1f2ca47", 5000, 50000, 601),
    KrSet("SV4K", "고대의 포효", "2023-11-30",
          "/set-boxes/SV4K.png",
          "BS2023021", "30f2f093-166a-4a52-98f7-54986d22716a", 1000, 30000, 579),
    KrSet("SV4M", "미래의 일섬", "2023-11-30",
          "/set-boxes/SV4M.png",
          "BS2023022", "c4588968-e2f7-4e00-89ea-738e078ab28c", 1000, 30000, 578),
    KrSet("SV3a", "레이징서프", "2023-10-20",
          "/set-boxes/SV3a.png",
          "BS2023020", "486d2edc-97ef-4dcc-a228-f3eac8047f7f", 1000, 30000, 573),
    KrSet("SV3", "흑염의 지배자", "2023-08-25",
          "/set-boxes/SV3.png",
          "BS2023015", "75e1549c-efd4-470a-bb12-2340868e450e", 1000, 30000, 558),
    KrSet("SV2a", "포켓몬 카드 151", "2023-07-28",
          "/set-boxes/SV2a.png",
          "BS2023014", "1d7e469a-95d9-4710-a9c3-09ad381b40cc", 2500, 50000, 551),
    KrSet("SV2D", "클레이버스트", "2023-06-14",
          "/set-boxes/SV2D.png",
          "BS2023012", "c5727254-a617-495d-ac80-d58c76280bef", 1000, 30000, 545),
    KrSet("SV2P", "스노해저드", "2023-06-14",
          "/set-boxes/SV2P.png",
          "BS2023011", "86241e84-73af-4c01-88e8-6d4f642473e2", 1000, 30000, 546),
    KrSet("SV1a", "트리플렛 비트", "2023-05-03",
          "/set-boxes/SV1a.png",
          "BS2023010", "c4bd1ec1-4c8d-473f-893a-3a2e47d51b24", 1000, 30000, 536),
    KrSet("SV1V", "바이올렛 ex", "2023-03-15",
          "/set-boxes/SV1V.png",
          "BS2023007", "323520fd-b42a-426a-8755-efb6f4ffba6d", 1000, 30000, 522),
    KrSet("SV1S", "스칼렛 ex", "2023-03-15",
          "/set-boxes/SV1S.png",
          "BS2023006", "84db79c4-277d-4011-bab5-9a04e16b9682", 1000, 30000, 523),
    KrSet("S12a", "VSTAR 유니버스", "2023-01-13",
          "/set-boxes/S12a.png",
          "BS2023001", "e3b441d6-9f5b-4850-8ce9-63628473dd72", 5000, 50000, 506),
    KrSet("S12", "패러다임 트리거", "2022-11-30",
          "/set-boxes/S12.png",
          "BS2022017", "a03b2497-8f0f-40f9-a04c-e0e2eef397c6", 1000, 30000, 499),
    KrSet("S11a", "백열의 아르카나", "2022-10-14",
          "/set-boxes/S11a.png",
          "BS2022016", "9ec2d6c0-4655-4b0b-97b5-5d6173a891a7", 2000, 40000, 479),
    KrSet("S11", "로스트 어비스", "2022-09-02",
          "/set-boxes/S11.png",
          "BS2022014", "0e7c338d-f57b-4192-9eb8-0ad39310ed14", 1000, 30000, 468),
    KrSet("S10b", "다크 판타스마", "2022-07-22",
          "/set-boxes/S10b.png",
          "BS2022011-kr", "88ac53de-70d1-4c3b-aac1-b01b9524dd49", 2000, 40000, 447),
    KrSet("S10a", "Pokémon GO", "2022-06-17",
          "/set-boxes/S10a.png",
          "BS2022010", "9e7a8cb5-19bb-4dec-8c49-ccb7b0a6fad0", 2500, 50000, 439),
    KrSet("S9a", "타임 게이저", "2022-05-20",
          "/set-boxes/S9a.png",
          "BS2022007-kr", "f6d152c2-29c1-49ec-91ff-ce94750558e8", 1000, 30000, 430),
    KrSet("S9", "스페이스 저글러", "2022-05-20",
          "/set-boxes/S9.png",
          "BS2022008", "30f1b581-7ab2-4199-af6d-a763747fa4e3", 1000, 30000, 429),
    KrSet("S8", "배틀 리전", "2022-04-27",
          "/set-boxes/S8.png",
          "BS2022004", "eec8bb3b-a3ee-41be-a896-a69bbed3aab6", 2000, 40000, 417),
    KrSet("S8a", "스타버스", "2022-02-23",
          "/set-boxes/S8a.png",
          "BS2022002", "ce9b9cd2-c674-41fc-9019-3f04334629e9", 1000, 30000, 407),
    KrSet("S8b", "VMAX 클라이맥스", "2022-01-26",
          "/set-boxes/S8b.png",
          "BS2022001", "51f13a13-04ab-4b9b-a277-c12887a9a453", 5000, 50000, 401),
    KrSet("S7F", "퓨전아츠", "2021-12-01",
          "/set-boxes/S7F.png",
          "BS2021018", "d4e370fe-533d-4dfb-aac3-ad8aee5a25ab", 1000, 30000, 392),
    KrSet("CEL", "25주년 기념", "2021-10-22",
          "/set-boxes/CEL.png",
          "BS2021015", "1331f663-aaa7-4a73-b371-4193edad37bf", 2500, 40000, 387),
    KrSet("CEL30", "30주년 기념", "2026-09-16",
          "/set-boxes/CEL30.png",
          "", "bfc5bc98-87f1-46b2-b68d-e82152e744d4", 3500, 70000, 0),
    KrSet("CEL25PK", "25주년 기념 프로모팩", "2021-10-22",
          "/set-boxes/CEL25PK.png",
          "", "50e15946-2779-44eb-82c3-2446ddbaf9ac", 3300, 0, 0),
    KrSet("S7R", "창공스트림", "2021-09-08",
          "/set-boxes/S7R.png",
          "BS2021012", "34e421b1-6596-4b38-b7c1-f21847d6b5fb", 1000, 30000, 379),
    KrSet("S7D", "마천퍼펙트", "2021-09-08",
          "/set-boxes/S7D.png",
          "BS2021011", "f0c3efc5-e7fb-4c14-bfa5-abbf062101a4", 1000, 30000, 380),
    KrSet("S6H", "이브이 히어로즈", "2021-08-11",
          "/set-boxes/S6H.png",
          "BS2021007", "def98ed9-e26e-46bf-b516-b2496d6991cf", 1000, 30000, 376),
    KrSet("S6G", "칠흑의 가이스트", "2021-06-04",
          "/set-boxes/S6G.png",
          "BS2021005-kr", "9a4e302d-fed9-4ca5-9370-786b72150099", 1000, 30000, 364),
    KrSet("S6L", "백은의 랜스", "2021-06-04",
          "/set-boxes/S6L.png",
          "BS2021004", "b4d866a2-34b8-4a86-9556-a47920afb5e6", 1000, 30000, 365),
    KrSet("S5F", "쌍벽의 파이터", "2021-04-21",
          "/set-boxes/S5F.png",
          "BS2021003", "1ec93be9-c0e7-46c3-9ab9-faa79a180ed3", 1000, 30000, 360),
    KrSet("S5S", "일격마스터", "2021-02-24",
          "/set-boxes/S5S.png",
          "BS2021001", "5f36330a-67b5-468b-b8f1-23a58817705e", 1000, 30000, 350),
    KrSet("S5P", "연격마스터", "2021-02-24",
          "/set-boxes/S5P.png",
          "BS2021002", "00cacf92-f2c6-49e9-a3a6-fc97473aee19", 1000, 30000, 349),
    KrSet("S4SV", "샤이니스타 V", "2020-12-18",
          "/set-boxes/S4SV.png",
          "BS2020016", "05273182-6ced-4135-95ad-57070ce7c8e5", 5000, 50000, 343),
    KrSet("S4B", "앙천의 볼트태클", "2020-10-21",
          "/set-boxes/S4B.png",
          "BS2020014", "17ebdf5d-3926-4a5b-9782-97e4f2fa15d2", 1000, 30000, 333),
    KrSet("S3H", "전설의 고동", "2020-09-16",
          "/set-boxes/S3H.png",
          "BS2020012", "49f5ab81-05f8-440d-ad0e-95ad18047a95", 1500, 30000, 320),
    KrSet("S3Z", "무한존", "2020-07-22",
          "/set-boxes/S3Z.png",
          "BS2020011", "5390bef2-f4cf-47bd-a7db-958413420a88", 1000, 30000, 317),
    KrSet("S2R", "폭염워커", "2020-06-16",
          "/set-boxes/S2R.png",
          "BS2020010", "e269c01e-c490-4cc4-8a2e-477988dfc536", 1000, 30000, 313),
    KrSet("S2", "반역크래시", "2020-04-16",
          "/set-boxes/S2.png",
          "BS2020005-kr", "f2764878-6073-4691-8252-36a5feda61a6", 1000, 30000, 297),
    KrSet("S1a", "VMAX라이징", "2020-03-26",
          "/set-boxes/S1a.png",
          "BS2020004-kr", "68d9fa83-0786-4141-8e47-8eb2c4f31e99", 1000, 30000, 291),
    KrSet("S1W", "소드", "2020-02-07",
          "/set-boxes/S1W.png",
          "BS2020002", "17de57f7-83ed-44ef-8a8c-c532407ab394", 1000, 30000, 286),
    KrSet("S1H", "실드", "2020-02-07",
          "/set-boxes/S1H.png",
          "BS2020003", "5ddc68ce-514c-490b-846e-3c9dfca1bfd4", 1000, 30000, 286),
    KrSet("SM12a", "TAG TEAM GX 태그올스타즈", "2019-12-06",
          "/set-boxes/SM12a.png",
          "BS2019017", "885b7cb1-7a47-4718-a8dd-eb2f929e881b", 2000, 30000, 271),
    KrSet("SM12", "얼터제네시스", "2019-11-14",
          "/set-boxes/SM12.png",
          "BS2019016-kr", "4391a84d-4cf6-494e-aaed-b32e4e78a60b", 500, 15000, 261),
    KrSet("SM11b", "드림리그", "2019-10-11",
          "/set-boxes/SM11b.png",
          "BS2019015", "28af28cd-edcb-4234-8291-aabb5bc11593", 1000, 20000, 257),
    KrSet("SM11a", "미라클트윈", "2019-08-07",
          "/set-boxes/SM11a.png",
          "BS2019013-kr", "8b6beb3d-422f-47a1-bf3d-d27f0ebbc489", 500, 15000, 211),
    KrSet("SM10", "더블블레이즈", "2019-05-10",
          "/set-boxes/SM10.png",
          "BS2019007-kr", "4702f8bc-f4c6-4a18-8c3d-ab60b1fb893d", 500, 15000, 180),
    KrSet("SM9", "나이트유니슨", "2019-03-20",
          "/set-boxes/SM9.png",
          "BS2019003-kr", "e73363cb-6e58-464b-b5e4-1eed097866cf", 1000, 20000, 166),
    KrSet("SM8b", "GX 울트라샤이니", "2019-02-28",
          "/set-boxes/SM8b.png",
          "BS2019002", "1758a1f2-dca4-4956-8e8e-49468c486163", 2000, 30000, 163),
    KrSet("SM9a", "태그볼트", "2019-01-16",
          "/set-boxes/SM9a.png",
          "BS2019001-kr", "ee356460-f869-4d0a-a611-b506b15c7048", 500, 15000, 156),
    KrSet("SM8", "플라스마 스파크", "2018-11-15",
          "/set-boxes/SM8.png",
          "BS2018012-kr", "d9a8e5c0-8fe5-4651-9d2a-f88fcd92fb90", 1000, 20000, 152),
    KrSet("SM7", "버스트임팩트", "2018-10-16",
          "/set-boxes/SM7.png",
          "BS2018010-kr", "cea23066-004d-4e9b-bb85-81ffe66cd644", 500, 15000, 149),
    KrSet("SM6b", "창공의 카리스마", "2018-07-24",
          "/set-boxes/SM6b.png",
          "BS2018007-kr", "1f9f7fe1-34e3-4a35-afe9-b5d8ad7b0eba", 500, 15000, 140),
    KrSet("SM6a", "챔피언로드", "2018-07-02",
          "/set-boxes/SM6a.png",
          "BS2018006-kr", "8175597b-51c4-4539-8486-cecb02327c68", 1000, 20000, 137),
    KrSet("SM6", "드래곤스톰", "2018-06-01",
          "/set-boxes/SM6.png",
          "BS2018005", "4f6f3f53-a199-4b71-bb40-177fad8d67a4", 1000, 20000, 132),
    KrSet("SM5+", "금단의 빛", "2018-04-06",
          "/set-boxes/SM5plus.png",
          "BS2018004-kr", "f034798c-ec54-4f52-8c43-a870a9fd6e68", 500, 15000, 130),
    KrSet("SM5", "울트라포스", "2018-03-08",
          "/set-boxes/SM5.png",
          "BS2018003", "b236bc3d-dcc2-42e5-80eb-a2f11d08e989", 1000, 20000, 128),
    KrSet("SM4+", "울트라문", "2018-01-17",
          "/set-boxes/SM4plus.png",
          "BS2018002-kr", "47b92c00-62b4-4368-b1db-a11571af0264", 500, 15000, 124),
    KrSet("SM4", "울트라썬", "2018-01-17",
          "/set-boxes/SM4.png",
          "BS2018001-kr", "02accc63-f4f0-4e0f-bc9e-565b9e83271d", 500, 15000, 124),
]

# 전체 참조용 (featured 외 포함)
KR_SETS_ALL: list[KrSet] = KR_SETS

KR_BY_CODE: dict[str, KrSet] = {s.code: s for s in KR_SETS_ALL}



def kr_crawl_days(code: str, days: list[date] | None) -> list[date] | None:
    """한국판 수집 일자에서 판매 시작 전 날짜를 뺀다. 그 전 거래는 예약·일본판이다.

    판매 시작 전이면 [] (수집할 날 없음). 제한이 필요 없으면 days 그대로.
    """
    meta = KR_BY_CODE.get(code)
    if not meta:
        return days
    start = date.fromisoformat(meta.presale_at or meta.released_at)
    today = datetime.now(timezone(timedelta(hours=9))).date()
    if start > today:
        return []
    if days is not None:
        return [d for d in days if d >= start]
    if meta.presale_at:
        return [start + timedelta(days=i) for i in range((today - start).days + 1)]
    return None


FEATURED_SET_CODES: list[str] = [s.code for s in KR_SETS]
FEATURED_SET_COUNT = len(KR_SETS)

RELEASE_DATES: dict[str, str] = {s.code: s.released_at for s in KR_SETS_ALL}
NAME_KR: dict[str, str] = {s.code: s.name_kr for s in KR_SETS_ALL}
KR_BOX_IMAGES: dict[str, str] = {s.code: s.box_image_kr for s in KR_SETS_ALL if s.box_image_kr}

COLLECTORY_IDS: dict[str, str] = {
    s.code: s.collectory_id for s in KR_SETS_ALL if s.collectory_id
}

MSRP_KR: dict[str, tuple[int, int]] = {
    s.code: (s.msrp_pack_kr, s.msrp_box_kr) for s in KR_SETS_ALL if s.msrp_pack_kr
}
POKEMONCARD_PAGE: dict[str, int] = {
    s.code: s.pokemoncard_page for s in KR_SETS_ALL if s.pokemoncard_page
}