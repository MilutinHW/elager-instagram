import * as THREE from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const W = 1080, H = 1920;
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
const ec = document.createElement('canvas'); ec.width = 1024; ec.height = 512; const ex = ec.getContext('2d');
const eg = ex.createLinearGradient(0, 0, 0, 512); eg.addColorStop(0, '#ffffff'); eg.addColorStop(0.35, '#eef1f4'); eg.addColorStop(0.5, '#aeb6bf'); eg.addColorStop(0.62, '#6f7780'); eg.addColorStop(1, '#3a3f45');
ex.fillStyle = eg; ex.fillRect(0, 0, 1024, 512);
ex.fillStyle = '#ffffff'; [[60, 40, 200, 150], [420, 20, 240, 120], [760, 60, 180, 170]].forEach(r => ex.fillRect(...r));
ex.fillStyle = '#2b3036'; [[300, 150, 50, 200], [690, 170, 40, 180], [980, 150, 44, 200]].forEach(r => ex.fillRect(...r));
ex.fillStyle = '#ffffff'; ex.fillRect(0, 330, 1024, 26);
const et = new THREE.CanvasTexture(ec); et.mapping = THREE.EquirectangularReflectionMapping; et.colorSpace = THREE.SRGBColorSpace;
scene.environment = pmrem.fromEquirectangular(et).texture;
const cam = new THREE.PerspectiveCamera(28, W / H, 10, 2000);
const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(80, 140, 160); scene.add(key);
const fill = new THREE.DirectionalLight(0xbfd4ff, 0.8); fill.position.set(-120, 20, 80); scene.add(fill);

const mat = (o) => new THREE.MeshStandardMaterial(Object.assign({ metalness: 1, roughness: 0.22, color: 0xdfe3e8, side: THREE.DoubleSide, transparent: true }, o));
const M = {
  outer: mat({}), inner: mat({ color: 0xe4e7eb }), ball: mat({ roughness: 0.06, color: 0xf2f4f6 }),
  cage: mat({ roughness: 0.38, color: 0xc2c6cc }), rubber: mat({ metalness: 0, roughness: 0.5, color: 0x101012, envMapIntensity: 0.35 }),
  rubberB: mat({ metalness: 0, roughness: 0.5, color: 0x101012, envMapIntensity: 0.35 }),
  shield: mat({ roughness: 0.3, color: 0xcfd3d8 }), shieldB: mat({ roughness: 0.3, color: 0xcfd3d8 }),
};
const V = (x, y) => new THREE.Vector2(x, y);
const P = 19.25, R = 4.13, HALF = 7.5, phi0 = Math.acos((22 - P) / R);
function arc(sign) { // sign=+1 outer groove, -1 inner groove
  const a = []; const n = 24;
  for (let i = 0; i <= n; i++) { const f = phi0 - (2 * phi0 * i) / n; a.push(sign > 0 ? V(P + R * Math.cos(f), R * Math.sin(f)) : V(P - R * Math.cos(f), -R * Math.sin(f))); }
  return a;
}
const outerPts = [V(22, -HALF), V(25.4, -HALF), V(26, -6.9), V(26, 6.9), V(25.4, HALF), V(22, HALF), ...arc(1), V(22, -HALF)];
const innerPts = [V(12.5, -6.9), V(13.1, -HALF), V(16.5, -HALF), ...arc(-1), V(16.5, HALF), V(13.1, HALF), V(12.5, 6.9), V(12.5, -6.9)];
const sealPts = [V(16.75, 0.35), V(17.5, 0.85), V(18.6, 0.85), V(18.9, 0.6), V(20.6, 0.6), V(20.9, 0.9), V(21.6, 0.9), V(22.35, 0.3), V(22.35, -0.3), V(21.6, -0.2), V(17.5, -0.2), V(16.75, -0.35), V(16.75, 0.35)];
const lathe = (pts, m) => { // razdvaja profil na ravne površine da ivice budu oštre
  const grp = new THREE.Group(); let run = [pts[0]];
  const flush = () => { if (run.length > 1) grp.add(new THREE.Mesh(new THREE.LatheGeometry(run, 180), m)); };
  for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], c = pts[i + 1]; run.push(b);
    if (c) { const d1 = b.clone().sub(a).normalize(), d2 = c.clone().sub(b).normalize(); if (d1.dot(d2) < 0.93) { flush(); run = [b]; } } }
  flush(); return grp; };

const tilt = new THREE.Group(), spin = new THREE.Group(); scene.add(tilt); tilt.add(spin);
const G = {};
G.outer = lathe(outerPts, M.outer); G.inner = lathe(innerPts, M.inner);
G.sealT = lathe(sealPts, M.rubber); G.sealB = lathe(sealPts, M.rubberB); G.sealB.rotation.x = Math.PI;
G.shT = lathe(sealPts, M.shield); G.shB = lathe(sealPts, M.shieldB); G.shB.rotation.x = Math.PI;
const NB = 9; G.balls = new THREE.Group();
const bg = new THREE.SphereGeometry(3.97, 48, 32);
for (let i = 0; i < NB; i++) { const b = new THREE.Mesh(bg, M.ball); const a = (i / NB) * Math.PI * 2; b.position.set(P * Math.cos(a), 0, P * Math.sin(a)); G.balls.add(b); }
function cageHalf(sgn) {
  const nt = 540, nr = 10, r0 = 17.55, r1 = 20.95, Rc = 4.4; const pos = [], idx = [];
  for (let i = 0; i <= nt; i++) { const th = (i / nt) * Math.PI * 2;
    let d = th % (2 * Math.PI / NB); if (d > Math.PI / NB) d -= 2 * Math.PI / NB;
    for (let j = 0; j <= nr; j++) { const r = r0 + (r1 - r0) * j / nr; const dx = r * Math.sin(d), dr = r * Math.cos(d) - P;
      const dome = Math.sqrt(Math.max(0, Rc * Rc - dx * dx - dr * dr)); const y = Math.max(0.3, dome);
      pos.push(r * Math.cos(th), sgn * y, r * Math.sin(th)); } }
  for (let i = 0; i < nt; i++) for (let j = 0; j < nr; j++) { const a = i * (nr + 1) + j, b = a + nr + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  return new THREE.Mesh(g, M.cage);
}
G.cageT = cageHalf(1); G.cageB = cageHalf(-1);
Object.values(G).forEach(o => spin.add(o));

// meka senka
const sh = document.createElement('canvas'); sh.width = sh.height = 256; const sx = sh.getContext('2d');
const gr = sx.createRadialGradient(128, 128, 10, 128, 128, 128); gr.addColorStop(0, 'rgba(0,0,0,0.42)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); sx.fillStyle = gr; sx.fillRect(0, 0, 256, 256);
const shadow = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sh), transparent: true, depthWrite: false }));
scene.add(shadow);

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const back = (x) => { x = clamp(x); const c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, f) => a + (b - a) * f;
const seg = (t, a, b) => clamp((t - a) / (b - a));

// vremenska linija
export const T = { hook: 0, expl: 3.0, p1: 5.6, p2: 9.1, p3: 12.6, p4: 16.1, p5: 19.6, join: 23.1, v1: 25.3, v2: 28.5, v3: 31.7, extra: 34.9, outro: 38.2, end: 42.2 };
const PARTS = [
  ['outer', 'SPOLJNI PRSTEN', 'Naleže u kućište. Iznutra ima žleb – stazu po kojoj se kotrljaju kuglice.'],
  ['inner', 'UNUTRAŠNJI PRSTEN', 'Naleže na vratilo i okreće se sa njim. Staza kotrljanja mu je spolja.'],
  ['balls', 'KUGLICE', 'Od kaljenog čelika. Prenose opterećenje sa jednog prstena na drugi.'],
  ['cage', 'KAVEZ', 'Drži kuglice na jednakom razmaku. Od čeličnog lima, mesinga ili poliamida.'],
  ['seal', 'ZAPTIVKA', 'Čuva mast unutra, a prašinu i vodu napolju.'],
];
const VARS = [
  ['OTVOREN', 'bez oznake', 'Bez poklopaca. Podmazuje se u sklopu – uljem ili mašću.'],
  ['ZZ', 'ili 2Z', 'Limeni poklopci sa obe strane. Štite od prašine, za veće brzine.'],
  ['2RS', 'gumene zaptivke', 'Najbolja zaštita od prašine i vlage. Podmazan za ceo radni vek.'],
];
const $ = (id) => document.getElementById(id);
function show(id, o, dy = 0) { const e = $(id); e.style.opacity = o; e.style.transform = `translateY(${dy}px)`; }
function project(v) { const p = v.clone().project(cam); return [(p.x * 0.5 + 0.5) * W, (-p.y * 0.5 + 0.5) * H]; }

window.setT = function (t) {
  // eksplozija i nagib
  let e = 0, tl = 0.98, dist = 330, cy = 5;
  if (t >= T.expl && t < T.join) { e = back(seg(t, T.expl, T.expl + 1.6)); }
  if (t >= T.join) { e = 1 - ease(seg(t, T.join, T.join + 1.5)); }
  const ef = clamp(e); tl = lerp(0.98, 0.40, ease(ef)); dist = lerp(330, 415, ease(ef)); cy = lerp(5, 7, ef);
  let scale = 1, oy = 0;
  if (t >= T.outro) { const f = ease(seg(t, T.outro, T.outro + 0.9)); scale = lerp(1, 0.6, f); oy = lerp(0, 27, f); }
  cam.position.set(0, 0, dist); cam.lookAt(0, 0, 0);
  tilt.rotation.x = tl; tilt.position.y = cy + oy; tilt.scale.setScalar(scale);
  spin.rotation.y = t * 0.42;
  const pop = t < 0.7 ? back(seg(t, 0, 0.7)) : 1; if (t < 0.7) tilt.scale.setScalar(0.6 + 0.4 * pop);
  // pozicije delova
  G.outer.position.y = 19 * e; G.inner.position.y = -19 * e; G.cageT.position.y = 4.5 * e; G.cageB.position.y = -4.5 * e;
  const sy = 6.45 + 31.5 * e;
  // varijante poklopaca
  let rub = 1, shl = 0;
  if (t >= T.v1) {
    const a = ease(seg(t, T.v1, T.v1 + 0.5)); rub = 1 - a; shl = 0;
    if (t >= T.v2) { shl = back(seg(t, T.v2, T.v2 + 0.6)); rub = 0; }
    if (t >= T.v3) { shl = 1 - ease(seg(t, T.v3, T.v3 + 0.3)); rub = back(seg(t, T.v3 + 0.25, T.v3 + 0.85)); }
  }
  const lift = (k) => (1 - clamp(k)) * 26;
  G.sealT.position.y = sy + lift(rub); G.sealB.position.y = -sy - lift(rub); G.shT.position.y = sy + lift(shl); G.shB.position.y = -sy - lift(shl);
  G.sealT.visible = G.sealB.visible = rub > 0.01; G.shT.visible = G.shB.visible = shl > 0.01;
  M.rubber.opacity = M.rubberB.opacity = clamp(rub * 1.4); M.shield.opacity = M.shieldB.opacity = clamp(shl * 1.4);
  // isticanje dela
  let hi = -1; const ps = [T.p1, T.p2, T.p3, T.p4, T.p5, T.join];
  for (let i = 0; i < 5; i++) if (t >= ps[i] && t < ps[i + 1]) hi = i;
  const dim = (name) => { if (hi < 0) return 1; const f = ease(seg(t, ps[hi], ps[hi] + 0.35)) * (1 - ease(seg(t, ps[hi + 1] - 0.3, ps[hi + 1]))); return PARTS[hi][0] === name ? 1 : lerp(1, 0.13, f); };
  M.outer.opacity = dim('outer'); M.inner.opacity = dim('inner'); M.ball.opacity = dim('balls'); M.cage.opacity = dim('cage');
  if (t < T.v1) { M.rubber.opacity = dim('seal'); M.rubberB.opacity = dim('seal'); }
  [M.outer, M.inner, M.ball, M.cage, M.rubber, M.rubberB].forEach(m => { m.depthWrite = m.opacity > 0.9; });
  // senka
  const sc = lerp(1, 0.9, ef) * scale; shadow.scale.set(74 * sc, 20 * sc, 1);
  shadow.position.set(0, cy + oy - (lerp(30, 62, ease(ef))) * scale, -20); shadow.material.opacity = lerp(0.8, 0.5, ef);
  renderer.render(scene, cam);

  // ---- tekstovi ----
  const fin = (a, d = 0.4) => ease(seg(t, a, a + d)), fout = (b, d = 0.3) => 1 - ease(seg(t, b - d, b));
  const vis = (a, b) => fin(a) * fout(b);
  let o = vis(0.2, T.expl); show('hook', o, (1 - fin(0.2)) * 30);
  o = vis(T.expl + 0.3, T.join); show('t5', o, (1 - fin(T.expl + 0.3)) * 30);
  o = vis(T.join + 0.3, T.extra); show('t3', o, (1 - fin(T.join + 0.3)) * 30);
  // kartica dela
  let card = 0;
  if (hi >= 0) { card = vis(ps[hi] + 0.15, ps[hi + 1]); $('cn').textContent = (hi + 1); $('ct').textContent = PARTS[hi][1]; $('cd').textContent = PARTS[hi][2]; $('dots').innerHTML = PARTS.map((_, i) => `<span style="background:${i === hi ? '#D5413A' : '#DADDE0'}"></span>`).join(''); }
  show('card', card, (1 - card) * 40);
  // značka sa brojem uz deo
  const anchors = { outer: [26, 19 * e], inner: [16.5, -19 * e], balls: [P + 4, 0], cage: [21, 4.5 * e + 3], seal: [22.3, sy] };
  if (hi >= 0) { const a = anchors[PARTS[hi][0]]; const v = new THREE.Vector3(a[0], a[1], 0); tilt.updateMatrixWorld(); v.applyMatrix4(tilt.matrixWorld); const [px, py] = project(v);
    const b = $('badge'); b.style.left = (px + 26) + 'px'; b.style.top = (py - 52) + 'px'; b.textContent = hi + 1; b.style.opacity = card; b.style.transform = `scale(${0.6 + 0.4 * back(seg(t, ps[hi] + 0.15, ps[hi] + 0.6))})`; }
  else $('badge').style.opacity = 0;
  // varijante
  let vi = -1; const vs = [T.v1, T.v2, T.v3, T.extra]; for (let i = 0; i < 3; i++) if (t >= vs[i] && t < vs[i + 1]) vi = i;
  let vo = 0; if (vi >= 0) { vo = vis(vs[vi] + 0.1, vs[vi + 1]); $('vn').textContent = VARS[vi][0]; $('vs').textContent = VARS[vi][1]; $('vd').textContent = VARS[vi][2];
    $('vtabs').innerHTML = VARS.map((v, i) => `<span style="background:${i === vi ? '#D5413A' : '#F2F3F4'};color:${i === vi ? '#fff' : '#6B7075'}">${v[0]}</span>`).join(''); }
  show('vcard', vo, (1 - vo) * 40);
  // dodatne oznake
  o = vis(T.extra + 0.1, T.outro); show('extra', o, (1 - fin(T.extra + 0.1)) * 30);
  ['x1', 'x2', 'x3'].forEach((id, i) => { const f = back(seg(t, T.extra + 0.3 + i * 0.45, T.extra + 0.8 + i * 0.45)); $(id).style.opacity = clamp(f); $(id).style.transform = `translateX(${(1 - f) * -60}px)`; });
  // kraj
  o = fin(T.outro + 0.3, 0.5); show('outro', o, (1 - o) * 40);
  const bf = back(seg(t, T.outro + 0.6, T.outro + 1.3)); $('bird').style.opacity = clamp(bf * 1.5); $('bird').style.transform = `translateX(${(1 - bf) * 300}px)`;
  return true;
};
window.READY = true;
