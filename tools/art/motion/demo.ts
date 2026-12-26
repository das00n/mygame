// 먹선 잔상 시연 — 포수가 달려들어 쏘고 물러난다. 잔상은 게임 코드(web/slice/src/stage/inkTrail.ts)를 그대로 쓴다.
// 그림은 내부 검토용 AI 시안이라 이 시연 밖(web/ · data/)에서는 쓰지 않는다.
import { Application, Container, Geometry, Graphics, Mesh, Shader, Sprite, Texture, UniformGroup } from 'pixi.js';
import 'pixi.js/unsafe-eval';
import { type P, brush, sheet, softDisc } from '../../../web/slice/src/art/paint.ts';
import { InkStroke, InkTrail } from '../../../web/slice/src/stage/inkTrail.ts';
import stageUrl from '../../../docs/design/ai-lab/ink/cut/stage.jpg';
import stanceUrl from '../../../docs/design/ai-lab/ink/cut/posu-stance.webp';
import stanceLine from '../../../docs/design/ai-lab/ink/cut/posu-stance-line.png';
import dashUrl from '../../../docs/design/ai-lab/ink/cut/posu-dash.webp';
import dashLine from '../../../docs/design/ai-lab/ink/cut/posu-dash-line.png';
import shootUrl from '../../../docs/design/ai-lab/ink/cut/posu-shoot.webp';
import shootLine from '../../../docs/design/ai-lab/ink/cut/posu-shoot-line.png';
import neokUrl from '../../../docs/design/ai-lab/ink/cut/nakseon.webp';
import neokLine from '../../../docs/design/ai-lab/ink/cut/nakseon-line.png';

const [SW, SH] = [1920, 1080];
const K = 0.56; // 인물 그림(1600×900) → 무대
const TALL = 804 * K;
const FLOOR = 925;
const HOME = 350;
const NEAR = 800;
const NEOK = 1500;
const LOOP = 4.4;

const line = new UniformGroup({ uT: { value: 14, type: 'f32' } });
let weight = 1;

const load = async (url: string) => {
  const im = new Image();
  im.src = url;
  await im.decode();
  return Texture.from(im);
};

/** 인물 한 자세 = 바깥 먹선(거리 지도에서 굵기만큼) + 그림 */
async function pose(url: string, lineUrl: string, pivot: [number, number]): Promise<Container> {
  const [tex, map] = await Promise.all([load(url), load(lineUrl)]);
  const c = new Container();
  const geometry = new Geometry({
    attributes: { aPosition: { buffer: new Float32Array([0, 0, 1600, 0, 1600, 900, 0, 900]), format: 'float32x2' }, aUV: { buffer: new Float32Array([0, 0, 1, 0, 1, 1, 0, 1]), format: 'float32x2' } },
    indexBuffer: new Uint32Array([0, 1, 2, 0, 2, 3]),
  });
  const shader = Shader.from({
    gl: {
      vertex: `in vec2 aPosition; in vec2 aUV; out vec2 vUV; uniform mat3 uProjectionMatrix; uniform mat3 uWorldTransformMatrix; uniform mat3 uTransformMatrix;
void main(void) { vUV = aUV; gl_Position = vec4((uProjectionMatrix * uWorldTransformMatrix * uTransformMatrix * vec3(aPosition, 1.0)).xy, 0.0, 1.0); }`,
      fragment: `in vec2 vUV; out vec4 finalColor; uniform sampler2D uMap; uniform float uT;
void main(void) { float a = 1.0 - smoothstep(uT - 1.2, uT + 1.2, texture(uMap, vUV).r * 40.0); a *= step(0.01, uT); finalColor = vec4(vec3(0.02, 0.02, 0.026) * a, a); }`,
    },
    resources: { line, uMap: map.source, uSampler: map.source.style },
  });
  c.addChild(new Mesh({ geometry, shader }), new Sprite(tex));
  c.pivot.set(...pivot);
  c.scale.set(K);
  return c;
}

/** 총구 불꽃: 먹이 번진 자리에 주홍 붓을 툭툭 뺀다 */
function flashTexture(): Texture {
  const s = sheet([-60, -170, 380, 170], 2);
  const flick = (an: number, far: number, w: number, color: string, seed: number) => {
    const [c, n] = [Math.cos(an), Math.sin(an)];
    brush(s.ctx, [[c * 6, n * 6], [c * far * 0.4 - n * 8, n * far * 0.4 + c * 8], [c * far, n * far]] as P[], { w, color, seed, dry: 0.9, taper: [0.5, 0], wobble: 0.22 });
  };
  [[-0.3, 170, 16], [0.05, 320, 22], [0.32, 150, 13]].forEach(([an, far, w], i) => flick(an, far, w, '#0b0b0e', 40 + i));
  [[-0.26, 100, 11], [-0.03, 210, 20], [0.24, 105, 11]].forEach(([an, far, w], i) => flick(an, far, w, '#cf4a22', 60 + i));
  flick(0, 105, 15, '#ffe2ae', 80);
  return Texture.from(s.canvas);
}

const clamp = (x: number) => Math.min(1, Math.max(0, x));
const span = (t: number, a: number, b: number) => clamp((t - a) / (b - a));
const outExpo = (x: number) => (x >= 1 ? 1 : 1 - 2 ** (-9 * x));
const inOut = (x: number) => x * x * (3 - 2 * x);

async function main() {
  const host = document.getElementById('stage')!;
  const app = new Application();
  await app.init({ width: host.clientWidth, height: (host.clientWidth * SH) / SW, preference: 'webgl', antialias: true, background: '#0b1018', resolution: Math.min(2, devicePixelRatio || 1), autoDensity: true });
  host.appendChild(app.canvas);
  app.canvas.setAttribute('role', 'img');
  app.canvas.setAttribute('aria-label', '달빛 안개 나루에서 포수가 원귀에게 달려들어 총을 쏘고 물러난다. 지나간 길에 흘려 쓴 먹 획이 남았다가 마른다');
  const world = new Container();
  app.stage.addChild(world);
  const fit = () => {
    const w = host.clientWidth;
    app.renderer.resize(w, (w * SH) / SW);
    step(0);
  };

  const foot: [number, number] = [767, 838];
  const [bg, stance, dash, shoot, neok] = await Promise.all([load(stageUrl), pose(stanceUrl, stanceLine, foot), pose(dashUrl, dashLine, foot), pose(shootUrl, shootLine, foot), pose(neokUrl, neokLine, [858, 862])]);
  const back = new Sprite(bg);
  const trail = new InkTrail();
  const posu = new Container();
  posu.addChild(stance, dash, shoot);
  const shade = new Graphics().ellipse(0, 0, 1, 1).fill({ color: 0x05070b, alpha: 0.5 });
  const shadeN = new Graphics().ellipse(0, 0, 200, 20).fill({ color: 0x05070b, alpha: 0.4 });
  const fx = new Graphics();
  const flash = new Sprite(flashTexture());
  flash.anchor.set(60 / 440, 0.5);
  // 흑색 화약의 흰 연기
  const puff = Texture.from(softDisc(128, '#ced6de'));
  const smoke = Array.from({ length: 12 }, (_, i) => {
    const sp = new Sprite(puff);
    sp.anchor.set(0.5);
    return { sp, far: 30 + i * 21, off: Math.sin(i * 4.7) * 26, size: 0.7 + 0.5 * Math.abs(Math.sin(i * 2.3)) };
  });
  world.addChild(back, shadeN, neok, shade, trail.back, posu, trail.front, ...smoke.map((q) => q.sp), flash, fx);

  type Drop = { x: number; y: number; vx: number; vy: number; r: number; t: number };
  let drops: Drop[] = [];
  const splash = (x: number, y: number, n: number, dir: number) => {
    for (let i = 0; i < n; i++) drops.push({ x: x + (Math.random() - 0.5) * 50, y: y + (Math.random() - 0.5) * 60, vx: dir * (80 + Math.random() * 620), vy: -Math.random() * 420, r: 2 + Math.random() ** 3 * 9, t: 0 });
  };

  let t = 0;
  let speed = 1;
  let go: InkStroke | null = null;
  let ret: InkStroke | null = null;
  let fired = false;
  let landed = false;
  let left = false;
  let seed = 3;

  const restart = () => {
    t = 0.25;
    go = ret = null;
    fired = landed = left = false;
  };

  // 때: 웅크림 .7 → 달려듦 .95~1.25 → 겨눔 → 쏨 1.75 → 물러남 2.35~2.7 → 획이 마름
  const step = (real: number) => {
    // 맞는 순간 잠깐 멈춘다
    const dt = real * (t > 1.75 && t < 1.79 ? 0.25 : 1);
    t += dt;
    if (t >= LOOP) {
      t -= LOOP;
      go = ret = null;
      fired = landed = left = false;
    }
    const crouch = inOut(span(t, 0.7, 0.93)) * (1 - span(t, 0.95, 1));
    const run = outExpo(span(t, 0.95, 1.3));
    const home = inOut(span(t, 2.35, 2.72));
    if (t >= 0.95 && !go) go = trail.write({ from: [HOME, FLOOR], to: [NEAR, FLOOR], height: TALL, weight, seed: seed++, life: 1.8 });
    if (t >= 0.95 && !left) {
      left = true;
      splash(HOME - 150, FLOOR - TALL * 0.3, 12, -0.7);
    }
    if (go && go.head < 1) go.head = Math.min(1, run * 1.02);
    if (t >= 1.24 && !landed) {
      landed = true;
      splash(NEAR + 60, FLOOR - 8, 12, 0.8);
    }
    if (t >= 2.35 && !ret) ret = trail.write({ from: [NEAR, FLOOR], to: [HOME, FLOOR], height: TALL * 0.62, weight: weight * 0.85, seed: seed++, life: 1.8 });
    if (ret && ret.head < 1) ret.head = Math.min(1, home * 1.02);

    const kick = t >= 1.75 && t < 2.35 ? 1 - outExpo(span(t, 1.75, 1.8)) + outExpo(span(t, 1.75, 1.85)) * (1 - inOut(span(t, 1.9, 2.3))) * 0.9 : 0;
    posu.x = HOME + (NEAR - HOME) * (run - home) - crouch * 46 - (t >= 1.75 ? kick * 42 : 0);
    posu.y = FLOOR - Math.sin(Math.PI * home) * 70;
    const mode = t >= 0.95 && t < 1.2 ? dash : t >= 1.2 && t < 2.3 ? shoot : stance;
    for (const p of [stance, dash, shoot]) p.visible = p === mode;
    const breath = mode === stance ? Math.sin(t * 2.6) * 0.006 : 0;
    posu.scale.set(1 + crouch * 0.05 + (mode === dash ? 0.05 : 0), 1 - crouch * 0.09 + breath - (mode === dash ? 0.03 : 0));
    posu.rotation = mode === dash ? 0.13 : t >= 1.75 && t < 2.3 ? -0.035 * kick : -crouch * 0.05 - Math.sin(Math.PI * home) * 0.08;
    shade.position.set(posu.x + 10, FLOOR + 6);
    shade.scale.set(250 - Math.sin(Math.PI * home) * 60, 20);

    const mx = posu.x + 725 * K;
    const my = posu.y - 688 * K;
    if (t >= 1.75 && !fired) {
      fired = true;
      splash(NEOK - 40, my + 50, 26, 1);
    }
    const hit = fired && t < 2.6 ? 1 - span(t, 1.75, 2.45) : 0;
    neok.x = NEOK + Math.sin(t * 1.3) * 5 + hit * hit * 80 + (hit > 0.6 ? Math.sin(t * 160) * 9 : 0);
    neok.y = FLOOR + 6;
    neok.rotation = Math.sin(t * 1.1) * 0.012 + hit * hit * 0.17;
    shadeN.position.set(neok.x, FLOOR + 6);

    fx.clear();
    const f = span(t, 1.75, 1.92);
    flash.visible = fired && f < 1;
    flash.position.set(mx - 4, my);
    flash.scale.set(0.45 + outExpo(f) * 0.45);
    flash.alpha = 1 - f * f;
    for (const q of smoke) {
      const age = span(t, 1.76, 2.9);
      q.sp.visible = fired && age < 1;
      q.sp.position.set(mx + q.far * outExpo(age) + age * 46, my + q.off * (0.4 + age) - age * 66);
      q.sp.scale.set(q.size * (0.35 + outExpo(age) * 1.25));
      q.sp.alpha = 0.34 * Math.min(1, age * 14) * (1 - age) ** 1.3;
    }
    if (fired && f < 1) {
      const end = NEOK - 70;
      const w = 9 * (1 - f);
      fx.poly([mx, my - w * 0.3, (mx + end) / 2, my + 8 - w, end, my + 26, (mx + end) / 2, my + 10 + w]).fill({ color: 0x07080a, alpha: 0.95 });
    }
    drops = drops.filter((d) => {
      d.t += dt;
      if (d.y < FLOOR + 14 || d.vy < 0) {
        d.vy += 1500 * dt;
        d.x += d.vx * dt;
        d.y += d.vy * dt;
      }
      const paint = { color: 0x07080a, alpha: 1 - span(d.t, 0.8, 1.5) };
      if (d.y >= FLOOR + 14) fx.ellipse(d.x, d.y, d.r * 1.5, d.r * 0.4).fill(paint);
      else {
        // 날아가는 방향으로 꼬리를 끈 먹방울
        const v = Math.hypot(d.vx, d.vy) || 1;
        const [c, n] = [d.vx / v, d.vy / v];
        const tail = d.r * (1 + v / 130);
        fx.circle(d.x, d.y, d.r * 0.8).poly([d.x - n * d.r * 0.8, d.y + c * d.r * 0.8, d.x - c * tail, d.y - n * tail, d.x + n * d.r * 0.8, d.y - c * d.r * 0.8]).fill(paint);
      }
      return d.t < 1.5;
    });
    trail.tick(dt);

    // 다가가는 카메라
    const z = 1 + 0.13 * (inOut(span(t, 0.9, 1.3)) - inOut(span(t, 2.3, 2.9)));
    const base = app.screen.width / SW;
    const s = base * z;
    const [cx, cy] = [1130, 640];
    const jolt = fired && t < 1.95 ? (1 - span(t, 1.75, 1.95)) * 9 : 0;
    world.scale.set(s);
    world.position.set(cx * base - cx * s + Math.sin(t * 210) * jolt * base, cy * base - cy * s + Math.cos(t * 170) * jolt * base);
  };

  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let playing = !calm && location.hash !== '#rec';
  app.ticker.add((k) => playing && step(Math.min(0.05, k.deltaMS / 1000) * speed));
  step(0);
  new ResizeObserver(fit).observe(host);

  const hold = document.getElementById('hold')!;
  const play = (yes: boolean) => {
    playing = yes;
    hold.textContent = yes ? '멈춤' : '이어 보기';
  };
  play(playing);
  const on = (id: string, ev: string, f: (e: HTMLInputElement) => void) => {
    const e = document.getElementById(id) as HTMLInputElement;
    e.addEventListener(ev, () => f(e));
  };
  on('again', 'click', () => {
    play(true);
    restart();
  });
  on('slow', 'click', (e) => {
    speed = speed === 1 ? 0.25 : 1;
    e.setAttribute('aria-pressed', String(speed !== 1));
  });
  on('hold', 'click', () => play(!playing));
  on('line', 'input', (e) => {
    line.uniforms.uT = +e.value;
    line.update();
  });
  on('brush', 'input', (e) => {
    weight = +e.value;
    if (t > 2.9 || t < 0.9) restart();
  });
  Object.assign(globalThis, { motion: { step, restart, render: () => app.render() } }); // 영상 녹화용
  document.body.dataset.ready = '1';
}
main();
