// 먹선 잔상 시연을 한 파일로 묶는다: node tools/art/motion/build.mjs → web/dist/ink-motion.html (레포에 넣지 않는다)
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { build } from 'esbuild';

const at = (p) => fileURLToPath(new URL(p, import.meta.url));
const out = await build({ entryPoints: [at('demo.ts')], bundle: true, minify: true, write: false, format: 'esm', target: 'es2022', loader: { '.webp': 'dataurl', '.png': 'dataurl', '.jpg': 'dataurl' } });
const js = out.outputFiles[0].text.replace(/<\/script/gi, '<\\/script').replace(/<!--/g, '<\\!--');
mkdirSync(at('../../../web/dist'), { recursive: true });
writeFileSync(at('../../../web/dist/ink-motion.html'), readFileSync(at('page.html'), 'utf8').replace('/*SCRIPT*/', () => js));
