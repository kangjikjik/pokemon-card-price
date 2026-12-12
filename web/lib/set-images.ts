/** PRM-MISC 대표 이미지 — 잉어킹 프로모 카드 */
export const PRM_MISC_CARD_IMAGE =
  'https://img.cardory.cc/cdn.collectory.cc/cards/kr/M-P/040_M-P.webp';

/** 확장팩 박스 — 한국 공식 박스만 (crawler/seeds/kr_sets.py 와 동기화) */
export const SET_BOX_IMAGES: Record<string, string> = {
  MG8: '/set-boxes/MG8.png',
  MG7: '/set-boxes/MG7.png',
  MG6: '/set-boxes/MG6.png',
  MG5a: '/set-boxes/MG5a.png',
  MG5: '/set-boxes/MG5.png',
  MG4a: '/set-boxes/MG4a.png',
  MG4: '/set-boxes/MG4.png',
  MG3a: '/set-boxes/MG3a.png',
  MG3: '/set-boxes/MG3.png',
  MG2a: '/set-boxes/MG2a.png',
  MG2: '/set-boxes/MG2.png',
  MG1b: '/set-boxes/MG1b.png',
  MG1a: '/set-boxes/MG1a.png',
  SV8a: '/set-boxes/SV8a.png',
  SV8: '/set-boxes/SV8.png',
  SV7: '/set-boxes/SV7.png',
  SV6a: '/set-boxes/SV6a.png',
  SV6: '/set-boxes/SV6.png',
  SV5a: '/set-boxes/SV5a.png',
  SV5K: '/set-boxes/SV5K.png',
  SV5M: '/set-boxes/SV5M.png',
  SV4x: '/set-boxes/SV4x.png',
  SV4: '/set-boxes/SV4.png',
  SV4a: '/set-boxes/SV4a.png',
  SV4K: '/set-boxes/SV4K.png',
  SV4M: '/set-boxes/SV4M.png',
  SV3a: '/set-boxes/SV3a.png',
  SV3: '/set-boxes/SV3.png',
  SV2a: '/set-boxes/SV2a.png',
  SV2D: '/set-boxes/SV2D.png',
  SV2P: '/set-boxes/SV2P.png',
  SV1a: '/set-boxes/SV1a.png',
  SV1V: '/set-boxes/SV1V.png',
  SV1S: '/set-boxes/SV1S.png',
  S12a: '/set-boxes/S12a.png',
  S12: '/set-boxes/S12.png',
  S11a: '/set-boxes/S11a.png',
  S11: '/set-boxes/S11.png',
  S10b: '/set-boxes/S10b.png',
  S10a: '/set-boxes/S10a.png',
  S9a: '/set-boxes/S9a.png',
  S9: '/set-boxes/S9.png',
  S8: '/set-boxes/S8.png',
  S8a: '/set-boxes/S8a.png',
  S8b: '/set-boxes/S8b.png',
  S7F: '/set-boxes/S7F.png',
  CEL: '/set-boxes/CEL.png',
  CEL25PK: '/set-boxes/CEL25PK.png',
  CEL30: '/set-boxes/CEL30.png',
  S7R: '/set-boxes/S7R.png',
  S7D: '/set-boxes/S7D.png',
  S6H: '/set-boxes/S6H.png',
  S6G: '/set-boxes/S6G.png',
  S6L: '/set-boxes/S6L.png',
  S5F: '/set-boxes/S5F.png',
  S5S: '/set-boxes/S5S.png',
  S5P: '/set-boxes/S5P.png',
  S4SV: '/set-boxes/S4SV.png',
  S4B: '/set-boxes/S4B.png',
  S3H: '/set-boxes/S3H.png',
  S3Z: '/set-boxes/S3Z.png',
  S2R: '/set-boxes/S2R.png',
  S2: '/set-boxes/S2.png',
  S1a: '/set-boxes/S1a.png',
  S1W: '/set-boxes/S1W.png',
  S1H: '/set-boxes/S1H.png',
  SM12a: '/set-boxes/SM12a.png',
  SM12: '/set-boxes/SM12.png',
  SM11b: '/set-boxes/SM11b.png',
  SM11a: '/set-boxes/SM11a.png',
  SM10: '/set-boxes/SM10.png',
  SM9: '/set-boxes/SM9.png',
  SM8b: '/set-boxes/SM8b.png',
  SM9a: '/set-boxes/SM9a.png',
  SM8: '/set-boxes/SM8.png',
  SM7: '/set-boxes/SM7.png',
  SM6b: '/set-boxes/SM6b.png',
  SM6a: '/set-boxes/SM6a.png',
  SM6: '/set-boxes/SM6.png',
  'SM5+': '/set-boxes/SM5plus.png',
  SM5: '/set-boxes/SM5.png',
  'SM4+': '/set-boxes/SM4plus.png',
  SM4: '/set-boxes/SM4.png',
};

const BLOCKED = ['pokemontcg.io', '/cards/sets/', 'pokemon-card.com'];

function isBadBoxUrl(url: string): boolean {
  const u = url.toLowerCase();
  if (BLOCKED.some(h => u.includes(h))) return true;
  // 개별 카드 이미지는 박스/팩 썸네일로 쓰지 않음
  if (u.includes('cdn.collectory.cc/cards/') && !u.includes('/set-logo')) return true;
  return false;
}

export function getSetBoxImageUrl(code: string, dbUrl?: string | null): string {
  if (code === 'PRM-MISC') return PRM_MISC_CARD_IMAGE;

  const preset = SET_BOX_IMAGES[code];
  if (preset) return preset;
  if (dbUrl && !isBadBoxUrl(dbUrl)) {
    if (
      dbUrl.startsWith('/set-boxes/') ||
      dbUrl.includes('pokemonkorea.co.kr') ||
      dbUrl.includes('cdn.collectory.cc/sets/')
    ) {
      return dbUrl;
    }
  }
  return '';
}
