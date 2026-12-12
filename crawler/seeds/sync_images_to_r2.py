"""
외부 주소로 저장된 카드·세트 이미지를 R2(img.cardory.cc)로 옮긴다.

실제 복사·DB 수정은 사이트의 /api/internal/sync-card-images 가 한다.
이 스크립트는 끝날 때까지 그 API를 반복 호출한다. 옮길 것이 없으면 바로 끝난다.

  python sync_images_to_r2.py

자동 실행: .github/workflows/sync-card-images.yml (매일)
"""
from __future__ import annotations

import hashlib
import os
import sys

import httpx
from dotenv import load_dotenv

API = "https://cardory.cc/api/internal/sync-card-images"


def sync_images() -> int:
    """옮기지 못한 이미지 수를 돌려준다."""
    load_dotenv()
    key = (os.getenv("SUPABASE_SERVICE_KEY") or "").strip().strip("\"'")
    if not key:
        raise SystemExit("SUPABASE_SERVICE_KEY 가 없습니다.")
    # 서비스 키는 보내지 않는다 — web/lib/r2-card-images.ts syncToken 과 같은 계산
    token = hashlib.sha256(f"card-image-sync:{key}".encode()).hexdigest()

    moved = failed = 0
    with httpx.Client(timeout=180, headers={"Authorization": f"Bearer {token}"}) as client:
        for table in ("cards", "card_sets"):
            after: int | None = 0
            while after is not None:
                r = client.post(API, params={"table": table, "after": after})
                r.raise_for_status()
                data = r.json()
                moved += len(data["moved"])
                for f in data["failed"]:
                    failed += 1
                    print(f"  실패 {table} id={f['id']}: {f['reason']}")
                after = data["next"]
    print(f"R2로 옮김 {moved}장, 실패 {failed}장")
    return failed


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(1 if sync_images() else 0)
