"""마지막 크롤 다음날 ~ 어제(KST)를 'YYYY-MM-DD YYYY-MM-DD'로 출력한다. 모을 날이 없으면 빈 줄.

오늘은 아직 끝나지 않았으므로 넣지 않는다. 오늘 거래는 다음 실행이 모은다.
"""
from __future__ import annotations

import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.crawl_incremental import compute_catch_up_days, kst_today  # noqa: E402
from utils.db import get_supabase  # noqa: E402

days = compute_catch_up_days(get_supabase(), today=kst_today() - timedelta(days=1))
print(f"{days[0].isoformat()} {days[-1].isoformat()}" if days else "")
