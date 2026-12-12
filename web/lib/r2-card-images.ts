export const CARD_IMAGE_ORIGIN = 'https://img.cardory.cc';

/** 원본 주소 → R2 키. `<원본 호스트>/<원본 경로>` (크롤러가 주소 속 호스트·경로로 출처를 판별한다) */
export function r2KeyForImageUrl(imageUrl: string): string {
  const url = new URL(imageUrl);
  url.searchParams.delete('w'); // 크기 지정은 같은 그림
  let path = url.pathname;
  try {
    path = decodeURIComponent(path);
  } catch {
    // 잘못된 % 표기는 그대로 둔다
  }
  return `${url.hostname}${path}${url.search}`.replace(/[^A-Za-z0-9._/-]/g, '_');
}

/** 서버 헤더 대신 실제 파일 앞부분으로 이미지 종류를 판별한다 */
export function sniffImageType(head: Uint8Array): string | null {
  const ascii = String.fromCharCode(...head);
  if (head[0] === 0xff && head[1] === 0xd8 && head[2] === 0xff) return 'image/jpeg';
  if (ascii.startsWith('\x89PNG')) return 'image/png';
  if (ascii.startsWith('RIFF') && ascii.slice(8, 12) === 'WEBP') return 'image/webp';
  if (ascii.startsWith('GIF8')) return 'image/gif';
  if (ascii.slice(4, 12) === 'ftypavif') return 'image/avif';
  return null;
}

/** 서비스 키 자체를 보내지 않도록 키에서 만든 전용 토큰. sync_images_to_r2.py 와 같은 계산 */
export async function syncToken(serviceKey: string): Promise<string> {
  const bytes = new TextEncoder().encode(`card-image-sync:${serviceKey}`);
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest), b => b.toString(16).padStart(2, '0')).join('');
}
