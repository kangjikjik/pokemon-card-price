'use client';

import { useRouter } from 'next/navigation';
import type { ReactNode } from 'react';
import { saveScrollPosition } from '@/lib/scroll-restore';

type Props = {
  href: string;
  className?: string;
  children: ReactNode;
};

/** 행 어디를 눌러도 이동한다. 키보드·검색엔진용 링크는 행 안에 따로 둔다. */
export function ClickableTableRow({ href, className = '', children }: Props) {
  const router = useRouter();

  const navigate = () => {
    saveScrollPosition();
    router.push(href);
  };

  return (
    <tr
      onClick={navigate}
      className={`cursor-pointer hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors group ${className}`}
    >
      {children}
    </tr>
  );
}
