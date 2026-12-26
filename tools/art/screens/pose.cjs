// 자세 인형 — 그리는 방식이 없는 회색 3D 인형으로 자세 · 각도만 넘긴다(docs/17 §3.3).
// 실행: node tools/art/screens/pose.cjs <자세> <결과.png>
const { chromium } = require('playwright');
const { buildSync } = require('esbuild');

// 좌표(m): x 오른쪽(적 쪽) · y 위 · z 보는 쪽
const POSES = {
  'posu-stance': {
    cam: [1.75, 0.62, 3.0], look: [0.13, 0.80, 0.1], fov: 33,
    head: [0.45, 1.49, 0.10], neck: [0.36, 1.35, 0.08], chest: [0.27, 1.14, 0.07], pelvis: [0.10, 0.78, 0.04],
    armR: [[0.17, 1.24, 0.22], [-0.12, 1.07, 0.26], [0.10, 1.00, 0.32]],
    armL: [[0.44, 1.31, -0.04], [0.56, 1.10, 0.12], [0.50, 0.92, 0.36]],
    legL: [[0.17, 0.75, -0.06], [0.54, 0.52, 0.03], [0.48, 0.09, -0.05]],
    legR: [[0.03, 0.77, 0.12], [-0.27, 0.47, 0.30], [-0.56, 0.12, 0.24]],
    toeL: [0.68, 0.04, 0.02], toeR: [-0.42, 0.04, 0.40],
    gun: { grip: [0.10, 1.01, 0.33], dir: [0.95, -0.20, 0.17], front: 0.98, back: 0.20 },
  },
  'posu-dash': {
    cam: [1.9, 0.62, 3.2], look: [0.18, 0.72, 0.1], fov: 33,
    head: [0.58, 1.27, 0.12], neck: [0.46, 1.16, 0.10], chest: [0.30, 1.00, 0.08], pelvis: [0.00, 0.74, 0.04],
    armR: [[0.25, 1.08, 0.24], [-0.02, 0.97, 0.28], [0.16, 0.80, 0.32]],
    armL: [[0.50, 1.10, -0.02], [0.62, 0.92, 0.14], [0.57, 0.76, 0.38]],
    legL: [[0.07, 0.72, -0.06], [0.48, 0.66, 0.03], [0.62, 0.26, -0.02]],
    legR: [[-0.07, 0.72, 0.12], [-0.42, 0.45, 0.20], [-0.84, 0.30, 0.16]],
    toeL: [0.82, 0.22, 0.03], toeR: [-0.92, 0.12, 0.20],
    gun: { grip: [0.16, 0.81, 0.33], dir: [0.97, -0.10, 0.15], front: 0.98, back: 0.20 },
  },
  'posu-shoot': {
    cam: [1.75, 0.62, 3.2], look: [0.22, 0.80, 0.1], fov: 33,
    head: [0.28, 1.50, 0.09], neck: [0.17, 1.36, 0.07], chest: [0.10, 1.12, 0.06], pelvis: [0.02, 0.80, 0.04],
    armR: [[0.02, 1.27, 0.22], [0.20, 1.14, 0.42], [0.40, 1.38, 0.19]],
    armL: [[0.28, 1.29, -0.06], [0.54, 1.13, 0.08], [0.74, 1.36, 0.20]],
    legL: [[0.09, 0.78, -0.06], [0.44, 0.50, 0.02], [0.40, 0.09, -0.05]],
    legR: [[-0.05, 0.78, 0.12], [-0.34, 0.47, 0.28], [-0.64, 0.12, 0.24]],
    toeL: [0.60, 0.04, 0.02], toeR: [-0.50, 0.04, 0.40],
    gun: { grip: [0.40, 1.39, 0.18], dir: [1, -0.03, 0.06], front: 0.98, back: 0.16 },
  },
};

const page = `
import * as T from 'three';
const P = ${JSON.stringify(POSES[process.argv[2]])};
const v = a => new T.Vector3(...a);
const s = new T.Scene(); s.background = new T.Color(0xe6e6e6);
const m = new T.MeshStandardMaterial({ color: 0x9a9a9a, roughness: 1 }), g = new T.MeshStandardMaterial({ color: 0x4a4a4a, roughness: 1 });
const add = (geo, p, mat = m) => { const o = new T.Mesh(geo, mat); o.position.copy(p); o.castShadow = o.receiveShadow = true; s.add(o); return o; };
const limb = (a, b, r0, r1, mat) => { const A = v(a), B = v(b), d = B.clone().sub(A);
  const o = add(new T.CylinderGeometry(r1, r0, d.length(), 28), A.clone().addScaledVector(d, .5), mat);
  o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize());
  add(new T.SphereGeometry(r0, 28, 20), A, mat); add(new T.SphereGeometry(r1, 28, 20), B, mat); };
add(new T.SphereGeometry(.115, 32, 24), v(P.head)).scale.set(.92, 1.15, 1);
limb(P.neck, P.head, .055, .055); limb(P.pelvis, P.chest, .14, .165); limb(P.chest, P.neck, .165, .07);
limb(P.armR[0], P.armL[0], .075, .075);
for (const a of [P.armR, P.armL]) { limb(a[0], a[1], .068, .052); limb(a[1], a[2], .052, .038); add(new T.SphereGeometry(.05, 20, 16), v(a[2])); }
for (const l of [P.legL, P.legR]) { limb(l[0], l[1], .10, .072); limb(l[1], l[2], .072, .045); }
limb(P.legL[2], P.toeL, .05, .036); limb(P.legR[2], P.toeR, .05, .036);
const d = v(P.gun.dir).normalize(), G = v(P.gun.grip), at = t => G.clone().addScaledVector(d, t).toArray();
limb(at(-.02), at(P.gun.front), .024, .015, g);
const butt = v(at(-P.gun.back)); butt.y -= .07; limb(at(-.02), butt.toArray(), .024, .032, g);
const floor = add(new T.PlaneGeometry(20, 20), v([0, 0, 0]), new T.MeshStandardMaterial({ color: 0xd8d8d8, roughness: 1 })); floor.rotation.x = -Math.PI / 2;
s.add(new T.HemisphereLight(0xffffff, 0x888888, 1.3));
const k = new T.DirectionalLight(0xffffff, 2.2); k.position.set(-2, 4, 3); k.castShadow = true; k.shadow.mapSize.set(2048, 2048); s.add(k);
const c = new T.PerspectiveCamera(P.fov, 16 / 9, .1, 50); c.position.set(...P.cam); c.lookAt(...P.look);
const r = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.shadowMap.enabled = true; r.setSize(1600, 900); document.body.append(r.domElement); r.render(s, c);
document.title = 'done';`;

(async () => {
  const js = buildSync({ stdin: { contents: page, resolveDir: process.cwd() }, bundle: true, write: false, format: 'iife' }).outputFiles[0].text;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1600, height: 900 } });
  p.on('pageerror', e => { console.error(String(e)); });
  await p.setContent('<body style="margin:0">'); await p.addScriptTag({ content: js });
  await p.waitForFunction(() => document.title === 'done', null, { timeout: 30000 });
  await p.screenshot({ path: process.argv[3] }); await b.close();
})();
