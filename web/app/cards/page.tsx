import { CardsPage } from '@/components/cards-page';
import { buildPageMetadata } from '@/lib/set-detail';

export const metadata = buildPageMetadata({
  title: '포켓몬 카드 전체 목록 · 등급별 시세',
  description: '포켓몬 카드 한국판·일본판 시세를 레어도, 가격, 인기순으로 찾아보세요. 번개장터 거래·호가 기준 최근 시세입니다.',
  path: '/cards',
});

export default function Page() {
  return <CardsPage />;
}
