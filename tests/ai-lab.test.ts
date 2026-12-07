// AI 시안 격리(docs/14-graphics-pipeline-research.md §6.1): docs/design/ai-lab 의 그림은 내부 검토용이다.
// 게임 소스·데이터가 그 폴더를 가리키지 않고, 게임에 들어가는 래스터 그림은 모두 사람 출처 장부(data/art/provenance.json)에 있어야 한다.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, statSync, existsSync } from 'node:fs';
import { join, relative } from 'node:path';

const ROOT = join(import.meta.dirname, '..');
const SHIPPED = ['web/src', 'web/slice', 'web/index.html', 'src', 'data'];
const RASTER = /\.(png|jpe?g|webp|gif)$/i;

function walk(p: string): string[] {
  const abs = join(ROOT, p);
  if (!existsSync(abs)) return [];
  if (statSync(abs).isFile()) return [p];
  return readdirSync(abs).flatMap((n) => walk(join(p, n)));
}

test('게임 소스·데이터는 AI 시안 폴더(ai-lab)를 가리키지 않는다', () => {
  const hits = SHIPPED.flatMap(walk)
    .filter((f) => !RASTER.test(f))
    .filter((f) => readFileSync(join(ROOT, f), 'utf8').includes('ai-lab'));
  assert.deepEqual(hits, []);
});

test('게임에 들어가는 래스터 그림은 모두 사람 출처 장부에 있다', () => {
  const book = JSON.parse(readFileSync(join(ROOT, 'data/art/provenance.json'), 'utf8')) as { files: { path: string }[] };
  const listed = new Set(book.files.map((f) => f.path));
  const raster = ['web/src', 'web/slice'].flatMap(walk).filter((f) => RASTER.test(f)).map((f) => relative(ROOT, join(ROOT, f)));
  assert.deepEqual(raster.filter((f) => !listed.has(f)), []);
});
