import { defineCloudflareConfig } from "@opennextjs/cloudflare";
import r2IncrementalCache from "@opennextjs/cloudflare/overrides/incremental-cache/r2-incremental-cache";
import doQueue from "@opennextjs/cloudflare/overrides/queue/do-queue";

// ISR(revalidate = 3600) 페이지 결과를 R2(cardory-cache)에 저장한다.
// 시간 기반 재검증에는 큐가 필요하므로 Durable Object 큐를 사용한다.
// revalidatePath/revalidateTag를 쓰지 않으므로 태그 캐시는 두지 않는다.
export default defineCloudflareConfig({
  incrementalCache: r2IncrementalCache,
  queue: doQueue,
  // 캐시된 ISR 페이지를 Next 서버를 거치지 않고 라우팅 단계에서 바로 응답한다.
  // Next 자체 판단은 /cards/123 같은 동적 경로의 revalidate 값을 isolate 메모리에만
  // 기억해서, 새 isolate에서는 기본 1초로 보고 매번 STALE + 재렌더링을 일으킨다.
  // 인터셉터는 캐시 항목에 저장된 revalidate(3600)를 사용한다. PPR 미사용이라 안전.
  enableCacheInterception: true,
});
