import { cache } from 'react';
import type { Metadata } from 'next';
import { getSupabaseServer } from '@/lib/supabase';
import { formatKRW, type SetData } from '@/lib/data';
import { isViewableSetCode } from '@/lib/constants';
import { mapRawSet } from '@/lib/set-map';
import { fetchRecentBoxPricesBySet } from '@/lib/fetch-recent-box-prices';

/** 세트 정보와 박스 시세. 제목(metadata)과 본문이 같이 쓰므로 요청당 한 번만 조회한다. */
export const fetchSetDetailById = cache(async (numericId: number): Promise<SetData> => {
  const supabase = getSupabaseServer();
  const [setResult, boxMap] = await Promise.all([
    supabase
      .from('card_sets')
      .select(`id, set_code, name_kr, name_jp, name_en, released_at, image_url`)
      .eq('id', numericId)
      .single(),
    fetchRecentBoxPricesBySet(supabase, [numericId]),
  ]);
  if (setResult.error) throw setResult.error;
  if (!setResult.data || !isViewableSetCode(setResult.data.set_code)) throw new Error('not found');
  return mapRawSet({ ...setResult.data, prices_box: boxMap.get(numericId) ?? [] });
});

export function buildSetMetadata(set: SetData): Metadata {
  const hasBox = [set.boxPriceKR, set.boxPriceJP, set.msrpBoxKR, set.msrpBoxJP].some(p => (p ?? 0) > 0);
  const title = `${set.name} ${hasBox ? '박스 시세' : '카드 시세'} · 한국판/일본판`;
  const description = [
    `포켓몬 카드 ${set.name} ${hasBox ? '박스와 수록 카드 시세' : '수록 카드 시세'}.`,
    set.boxPriceKR > 0 && `한국판 박스 ${formatKRW(set.boxPriceKR)}.`,
    set.boxPriceJP > 0 && `일본판 박스 ${formatKRW(set.boxPriceJP)}.`,
    '번개장터 거래·호가 기준 최근 시세와 카드별 가격을 카도리에서 확인하세요.',
  ].filter(Boolean).join(' ');
  return buildPageMetadata({
    title,
    description,
    path: `/sets/${set.id}`,
    image: set.imageUrl ? { url: set.imageUrl, alt: set.name } : undefined,
  });
}

/** 상대 경로는 layout의 metadataBase(사이트 주소)에 붙는다. */
export function buildPageMetadata({ title, description, path, image }: {
  title: string;
  description: string;
  path: string;
  image?: { url: string; alt: string };
}): Metadata {
  return {
    title,
    description,
    alternates: { canonical: path },
    openGraph: {
      title,
      description,
      url: path,
      type: 'website',
      locale: 'ko_KR',
      ...(image ? { images: [image] } : {}),
    },
    twitter: { card: 'summary', title, description, ...(image ? { images: [image.url] } : {}) },
  };
}
