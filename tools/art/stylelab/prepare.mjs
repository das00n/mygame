// 단계 0 화풍 실험실 — 입력 스케치 준비. lab.json 의 대상마다 코드 스케치(카드)나 슬라이스 화면 잘라 내기(영웅·보스)를 PNG 로 만든다.
// 실행: node --import tsx tools/art/stylelab/prepare.mjs   → docs/design/ai-lab/_input/<대상>.png
import { mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { spawnSync } from 'node:child_process';
import { lodFor, sketchSvg } from '../../../web/src/art/sketch.ts';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..', '..');
const OUT = join(ROOT, 'docs/design/ai-lab/_input');
mkdirSync(OUT, { recursive: true });
const lab = JSON.parse(readFileSync(join(ROOT, 'tools/art/stylelab/lab.json'), 'utf8'));
const css = readFileSync(join(ROOT, 'web/src/art/art.css'), 'utf8');

const W = 960;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W + 40, height: 700 } });
for (const t of lab.targets) {
  const out = join(OUT, `${t.id}.png`);
  if (t.card) {
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css} body{margin:0;background:#efe5ca}</style></head><body><div id="c" class="ca" style="width:${W}px;height:${(W * 10) / 16}px">${sketchSvg(t.card, lodFor(W))}</div></body></html>`;
    await page.setContent(html);
    await page.locator('#c').screenshot({ path: out });
  } else if (t.crop) {
    const [x0, y0, x1, y1] = t.crop.box;
    const r = spawnSync('python3', ['-I', '-c', `import sys\nfrom PIL import Image\nim=Image.open(sys.argv[1]).crop(tuple(map(int,sys.argv[3:7])))\nim=im.resize((im.width*2,im.height*2),Image.LANCZOS)\nim.save(sys.argv[2])`, join(ROOT, t.crop.src), out, String(x0), String(y0), String(x1), String(y1)], { stdio: 'inherit' });
    if (r.status !== 0) throw new Error(`crop failed: ${t.id}`);
  }
  console.log('입력', t.id, '→', out);
}
await browser.close();
