import { NextRequest, NextResponse } from 'next/server';
import { getCloudflareContext } from '@opennextjs/cloudflare';
import { getSupabaseServer } from '@/lib/supabase';
import { normalizeCardImageUrl } from '@/lib/card-image-url';
import { CARD_IMAGE_ORIGIN, r2KeyForImageUrl, sniffImageType, syncToken } from '@/lib/r2-card-images';

/**
 * 외부 주소로 저장된 카드·세트 이미지를 R2(cardory-images)로 옮기고 DB 주소를 바꾼다.
 * 호출: crawler/seeds/sync_images_to_r2.py (GitHub Actions에서 매일 실행)
 *
 * 내려받을 주소는 요청이 아니라 DB에서만 읽는다.
 */

const TABLES = ['cards', 'card_sets'] as const;
// Workers 무료 플랜은 요청당 외부 호출이 50회까지다 (장당 다운로드 + R2 저장 + DB 수정)
const BATCH_SIZE = 10;
const MAX_BYTES = 15 * 1024 * 1024;
const FETCH_TIMEOUT_MS = 15000;

type ImageBucket = {
  put(key: string, value: ArrayBuffer, options: { httpMetadata: Record<string, string> }): Promise<unknown>;
};

async function isAuthorized(request: NextRequest): Promise<boolean> {
  const serviceKey = process.env.SUPABASE_SERVICE_KEY;
  if (!serviceKey) return false;
  const given = request.headers.get('authorization') ?? '';
  const expected = `Bearer ${await syncToken(serviceKey)}`;
  if (given.length !== expected.length) return false;
  let diff = 0;
  for (let i = 0; i < expected.length; i += 1) diff |= given.charCodeAt(i) ^ expected.charCodeAt(i);
  return diff === 0;
}

export async function POST(request: NextRequest) {
  if (!(await isAuthorized(request))) {
    return NextResponse.json({ error: 'unauthorized' }, { status: 401 });
  }

  const table = TABLES.find(t => t === request.nextUrl.searchParams.get('table'));
  const after = Number(request.nextUrl.searchParams.get('after') ?? '0');
  if (!table || !Number.isInteger(after) || after < 0) {
    return NextResponse.json({ error: 'invalid table or after' }, { status: 400 });
  }

  const { env } = getCloudflareContext();
  const bucket = (env as unknown as { CARD_IMAGES_BUCKET?: ImageBucket }).CARD_IMAGES_BUCKET;
  if (!bucket) return NextResponse.json({ error: 'CARD_IMAGES_BUCKET missing' }, { status: 500 });

  const supabase = getSupabaseServer();
  const { data, error } = await supabase
    .from(table)
    .select('id, image_url')
    .gt('id', after)
    .like('image_url', 'http%')
    .not('image_url', 'like', `${CARD_IMAGE_ORIGIN}/%`)
    .order('id')
    .limit(BATCH_SIZE);
  if (error) return NextResponse.json({ error: error.message }, { status: 500 });

  const rows = (data ?? []) as { id: number; image_url: string }[];
  const moved: number[] = [];
  const failed: { id: number; reason: string }[] = [];

  for (const row of rows) {
    try {
      const source = normalizeCardImageUrl(row.image_url) ?? row.image_url;
      const res = await fetch(source, {
        headers: { 'User-Agent': 'Mozilla/5.0', Accept: 'image/*' },
        signal: AbortSignal.timeout(FETCH_TIMEOUT_MS),
      });
      if (!res.ok) throw new Error(`source HTTP ${res.status}`);
      const body = await res.arrayBuffer();
      if (body.byteLength > MAX_BYTES) throw new Error('image too large');
      const contentType = sniffImageType(new Uint8Array(body, 0, Math.min(16, body.byteLength)));
      if (!contentType) throw new Error('not an image');

      const key = r2KeyForImageUrl(row.image_url);
      await bucket.put(key, body, {
        httpMetadata: { contentType, cacheControl: 'public, max-age=31536000' },
      });

      // 그 사이 다른 작업이 주소를 바꿨다면 덮어쓰지 않는다
      const { data: updated, error: updateError } = await supabase
        .from(table)
        .update({ image_url: `${CARD_IMAGE_ORIGIN}/${key}` })
        .eq('id', row.id)
        .eq('image_url', row.image_url)
        .select('id');
      if (updateError) throw new Error(updateError.message);
      if (!updated?.length) throw new Error('image_url changed meanwhile');
      moved.push(row.id);
    } catch (e) {
      failed.push({ id: row.id, reason: e instanceof Error ? e.message : String(e) });
    }
  }

  return NextResponse.json({
    moved,
    failed,
    next: rows.length === BATCH_SIZE ? rows[rows.length - 1].id : null,
  });
}
