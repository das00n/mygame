// 흘려쓴 먹선 잔상 — 인물이 움직인 길에 초서처럼 이어 쓴 획을 남긴다(디자이너 결정 2026-12-25).
// 획의 머리는 인물을 따라가며 써지고, 다 쓰면 쓴 순서대로 마르며 붓털 자국으로 갈라져 사라진다.
// 인물 그림을 흐리게 겹치는 보통의 잔상은 쓰지 않는다.

import { Container, Geometry, Mesh, Shader, UniformGroup } from 'pixi.js';
import { type P, rng, smooth } from '../art/paint.ts';

/** 한 획의 본: [길(0 출발 · 1 도착), 높이(0 발 · 1 머리), 누름(0~1)] */
type Gesture = { w: number; front?: boolean; pts: [number, number, number][] };

// 굵기 w 는 인물 키에 대한 비율. 허리의 굵은 획만 고리를 틀고, 나머지는 진행 방향으로 곧게 흘린다.
const GESTURES: Gesture[] = [
  { w: 0.17, pts: [[-0.08, 0.47, 0.35], [-0.22, 0.38, 1], [-0.12, 0.25, 0.95], [0.14, 0.24, 0.7], [0.42, 0.36, 0.7], [0.5, 0.5, 0.6], [0.36, 0.56, 0.35], [0.22, 0.46, 0.25], [0.34, 0.32, 0.45], [0.62, 0.31, 1], [0.86, 0.41, 0.6], [1.02, 0.46, 0.05]] },
  { w: 0.1, pts: [[-0.16, 0.8, 0.3], [-0.02, 0.86, 1], [0.28, 0.84, 0.75], [0.6, 0.77, 0.5], [1, 0.81, 0.05]] },
  { w: 0.075, pts: [[-0.06, 0.13, 0.2], [0.08, 0.1, 1], [0.4, 0.15, 0.7], [0.74, 0.2, 0.55], [1, 0.16, 0.05]] },
  { w: 0.045, front: true, pts: [[-0.04, 0.66, 0.3], [0.12, 0.58, 0.9], [0.36, 0.62, 0.45], [0.62, 0.54, 0.9], [1.03, 0.6, 0.05]] },
];

const vertex = `
in vec2 aPosition;
in vec2 aUV;
in vec3 aInk;
out vec2 vUV;
out vec3 vInk;
uniform mat3 uProjectionMatrix;
uniform mat3 uWorldTransformMatrix;
uniform mat3 uTransformMatrix;
void main(void) {
  vUV = aUV;
  vInk = aInk;
  gl_Position = vec4((uProjectionMatrix * uWorldTransformMatrix * uTransformMatrix * vec3(aPosition, 1.0)).xy, 0.0, 1.0);
}`;

const fragment = `
in vec2 vUV;   // 획을 따라간 길이(획 굵기의 배수) · 획을 가로지른 자리(-1.5~1.5, 획의 몸은 -1~1)
in vec3 vInk;  // 누름 · 획에서의 차례(0~1) · 인물이 지나간 때(0~1)
out vec4 finalColor;
uniform float uHead;
uniform float uAge;
uniform float uSeed;
float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
void main(void) {
  float side = abs(vUV.y);
  if (vUV.x < 1.0) side = length(vec2(side, 1.0 - vUV.x)); // 붓을 댄 첫머리는 둥글다
  // 붓털: 획을 따라 길게 늘어진 줄
  float hair = noise(vec2(vUV.x * 0.35 + uSeed, vUV.y * 14.0 + uSeed * 3.0)) * 0.42 + noise(vec2(vUV.x * 0.9 - uSeed, vUV.y * 37.0)) * 0.3 + noise(vec2(vUV.x * 0.8 + uSeed * 2.0, vUV.y * 2.5)) * 0.28;
  // 먹이 떨어질수록(획의 뒤) · 살살 눌렀을수록 갈라진다
  float dry = mix(0.1, 0.46, smoothstep(0.05, 0.8, vInk.y)) + (0.5 - vInk.x) * 0.24 + side * side * 0.2;
  // 먼저 쓴 곳부터 마른다
  float gone = clamp(uAge * 1.45 - vInk.y * 0.45, 0.0, 1.0);
  float need = dry + gone * 0.95;
  float body = smoothstep(need - 0.07, need + 0.07, hair);
  float rag = noise(vec2(vUV.x * 0.6 + uSeed * 7.0, sign(vUV.y) * 5.0)) * 0.3 + noise(vec2(vUV.x * 5.0, sign(vUV.y) * 9.0)) * 0.05;
  body *= 1.0 - smoothstep(0.93 - rag, 1.0 - rag, side);
  // 써지는 중인 앞머리는 붓털만큼 들쭉날쭉하다
  float lead = smoothstep(0.0, 0.05, uHead * 1.14 - vInk.z - hair * 0.09);
  // 종이에 번진 옅은 먹
  float wash = (1.0 - smoothstep(0.5, 1.5, side + rag * 0.6)) * 0.34 * (1.0 - gone * gone) * smoothstep(0.0, 0.3, vInk.x);
  float a = max(body * 0.97 * (1.0 - pow(gone, 4.0)), wash);
  vec3 ink = mix(vec3(0.13, 0.16, 0.2), vec3(0.022, 0.022, 0.028), body * smoothstep(need - 0.05, need + 0.35, hair)); // 먹의 농담
  a *= lead;
  finalColor = vec4(ink * a, a);
}`;

export interface TrailPath {
  from: P;
  to: P;
  /** 인물 키(px) — 획의 높이와 굵기가 여기에 맞는다 */
  height: number;
  /** 획 굵기 배수 */
  weight?: number;
  seed?: number;
  /** 마르는 시간(초) */
  life?: number;
}

function ribbon(g: Gesture, o: TrailPath, r: () => number): Geometry {
  const [dx, dy] = [o.to[0] - o.from[0], o.to[1] - o.from[1]];
  const at = g.pts.map(([u, v, p]) => ({ xy: [o.from[0] + dx * u, o.from[1] + dy * u - (v + (r() - 0.5) * 0.09) * o.height] as P, u, p }));
  const seg = 14;
  const line = smooth(at.map((q) => q.xy), seg);
  const n = line.length;
  const half = (g.w * o.height * (o.weight ?? 1)) / 2;
  const pos = new Float32Array(n * 4);
  const uv = new Float32Array(n * 4);
  const ink = new Float32Array(n * 6);
  const idx = new Uint32Array((n - 1) * 6);
  let len = 0;
  let far = 0;
  for (let i = 0; i < n; i++) {
    const a = line[Math.max(0, i - 1)];
    const b = line[Math.min(n - 1, i + 1)];
    const l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
    if (i) len += Math.hypot(line[i][0] - line[i - 1][0], line[i][1] - line[i - 1][1]);
    const k = Math.min(at.length - 1.001, (i / (n - 1)) * (at.length - 1));
    const f = k % 1;
    const s = f * f * (3 - 2 * f);
    const press = at[Math.floor(k)].p * (1 - s) + at[Math.floor(k) + 1].p * s;
    far = Math.max(far, at[Math.floor(k)].u * (1 - s) + at[Math.floor(k) + 1].u * s);
    const order = i / (n - 1);
    const when = far * 0.85 + order * 0.15; // 획의 머리가 인물 뒤에 붙어 간다
    const w = half * (0.12 + 0.88 * press) * 1.5; // 1.5 = 번짐까지 담는 띠
    const [nx, ny] = [(-(b[1] - a[1]) / l) * w, ((b[0] - a[0]) / l) * w];
    pos.set([line[i][0] + nx, line[i][1] + ny, line[i][0] - nx, line[i][1] - ny], i * 4);
    uv.set([len / half, 1.5, len / half, -1.5], i * 4);
    ink.set([press, order, when, press, order, when], i * 6);
    if (i) idx.set([i * 2 - 2, i * 2 - 1, i * 2, i * 2 - 1, i * 2 + 1, i * 2], (i - 1) * 6);
  }
  return new Geometry({ attributes: { aPosition: { buffer: pos, format: 'float32x2' }, aUV: { buffer: uv, format: 'float32x2' }, aInk: { buffer: ink, format: 'float32x3' } }, indexBuffer: idx });
}

/** 한 번의 움직임이 남기는 획 묶음. head 를 0→1 로 올리면 써지고, 0.35 를 넘기면 먼저 쓴 곳부터 마른다 */
export class InkStroke {
  head = 0;
  private age = 0;
  private parts: { mesh: Mesh<Geometry, Shader>; u: UniformGroup }[];
  private life: number;

  constructor(o: TrailPath, back: Container, front: Container) {
    const r = rng(o.seed ?? 1);
    this.life = o.life ?? 1.1;
    this.parts = GESTURES.map((g) => {
      const u = new UniformGroup({ uHead: { value: 0, type: 'f32' }, uAge: { value: 0, type: 'f32' }, uSeed: { value: r() * 40, type: 'f32' } });
      const mesh = new Mesh({ geometry: ribbon(g, o, r), shader: Shader.from({ gl: { vertex, fragment }, resources: { ink: u } }) });
      (g.front ? front : back).addChild(mesh);
      return { mesh, u };
    });
  }

  /** 다 말라 사라졌으면 false */
  tick(dt: number): boolean {
    if (this.head > 0.35) this.age += dt / this.life;
    for (const { u } of this.parts) {
      u.uniforms.uHead = this.head;
      u.uniforms.uAge = this.age;
    }
    if (this.age < 1) return true;
    for (const { mesh } of this.parts) {
      mesh.geometry.destroy(true);
      mesh.destroy();
    }
    return false;
  }
}

/** 무대에 하나 두고 쓴다: back 은 인물 뒤, front 는 인물 앞 겹 */
export class InkTrail {
  readonly back = new Container();
  readonly front = new Container();
  reduced = false;
  private strokes = new Set<InkStroke>();

  write(o: TrailPath): InkStroke | null {
    if (this.reduced) return null;
    const s = new InkStroke(o, this.back, this.front);
    this.strokes.add(s);
    return s;
  }

  tick(dt: number): void {
    for (const s of this.strokes) if (!s.tick(dt)) this.strokes.delete(s);
  }
}
