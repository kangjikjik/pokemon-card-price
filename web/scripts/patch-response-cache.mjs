// Next의 ResponseCache는 렌더링 중인 페이지의 promise를 다른 요청과 공유한다.
// Workers에서는 먼저 시작한 요청이 취소되면 그 promise가 영원히 끝나지 않아,
// 같은 isolate에서 그 페이지가 계속 500이 되거나 옛 내용으로 남는다.
// 요청마다 따로 렌더링하도록 빌드 결과(.next/standalone)만 고친다. node_modules는 건드리지 않는다.
// https://github.com/opennextjs/opennextjs-cloudflare/issues/1550
// 이 이슈의 수정이 @opennextjs/cloudflare에 배포되면 이 파일과 build 스크립트의 호출을 지운다.
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const ROOT = '.next/standalone';
const BATCH =
  /(async batch\([\s\S]{0,900}?\b(?:let|const)\s+([\w$]+)\s*=\s*)this\.pending\.get\([\w$]+\)(\s*;\s*if\s*\(\2\)\s*return \2\b)/g;

// standalone은 OpenNext 빌드에서만 만들어진다.
if (!existsSync(ROOT)) {
  console.log('[patch-response-cache] no standalone output, skipped');
  process.exit(0);
}

let patched = 0;
let runtimePatched = false;
for (const entry of readdirSync(ROOT, { recursive: true, withFileTypes: true })) {
  if (!entry.isFile() || !entry.name.endsWith('.js')) continue;
  const file = join(entry.parentPath, entry.name);
  const source = readFileSync(file, 'utf8');
  if (!source.includes('async batch(')) continue;
  const result = source.replace(BATCH, '$1void 0$3');
  if (result === source) continue;
  writeFileSync(file, result);
  patched++;
  if (/^app-page.*\.runtime\.prod\.js$/.test(entry.name)) runtimePatched = true;
}

console.log(`[patch-response-cache] patched ${patched} files`);
if (!runtimePatched) {
  console.error('[patch-response-cache] app-page runtime was not patched; Next.js code may have changed');
  process.exit(1);
}
