// Parametric 3D garment models (cm units, y up, +z = front) built from the spec sheets.
// Visual reference models for the tech pack — NOT a pattern-accurate cloth simulation.
import * as THREE from 'three';

const TAU = Math.PI * 2;
const lerp = (a, b, t) => a + (b - a) * t;
const clamp01 = (t) => Math.max(0, Math.min(1, t));
const smooth = (t) => { t = clamp01(t); return t * t * (3 - 2 * t); };

// Ramanujan ellipse perimeter
function perim(a, b) { const h = ((a - b) / (a + b)) ** 2; return Math.PI * (a + b) * (1 + 3 * h / (10 + Math.sqrt(4 - 3 * h))); }
// semi-axes for a circumference and a depth/width ratio
export function axes(circ, ratio) { const a = circ / perim(1, ratio); return [a, a * ratio]; }

// interpolate a value along y from sorted [y, v] keys (smoothstep between keys)
function keyed(keys, y) {
  if (y <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    if (y <= keys[i][0]) { const t = (y - keys[i - 1][0]) / (keys[i][0] - keys[i - 1][0]); return lerp(keys[i - 1][1], keys[i][1], smooth(t)); }
  }
  return keys[keys.length - 1][1];
}

// Build a lofted tube from sections: [{pts:[[x,y,z]...]}] each with the same point count (closed ring)
function loft(sections, uScale = 1, vScale = 1, flip = false, anchor = 0) {
  const n = sections[0].length, m = sections.length;
  const pos = [], uv = [], idx = [];
  for (let j = 0; j < m; j++) {
    const ring = sections[j];
    let acc = 0; const accs = [];
    for (let i = 0; i <= n; i++) {
      const p = ring[i % n];
      if (i > 0) { const q = ring[(i - 1) % n]; acc += Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
      accs.push(acc);
    }
    for (let i = 0; i <= n; i++) {
      const p = ring[i % n];
      pos.push(p[0], p[1], p[2]);
      uv.push((accs[i] - accs[anchor]) * uScale, p[1] * vScale);
    }
  }
  const w = n + 1;
  for (let j = 0; j < m - 1; j++) for (let i = 0; i < n; i++) {
    const a = j * w + i, b = a + 1, c = a + w, d = c + 1;
    if (flip) idx.push(a, b, c, b, d, c); else idx.push(a, c, b, b, c, d);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}

function ellipseRing(cx, y, cz, a, b, n, start = 0) {
  const r = [];
  for (let i = 0; i < n; i++) { const t = start + (i / n) * TAU; r.push([cx + a * Math.cos(t), y, cz + b * Math.sin(t)]); }
  return r;
}

// z of a closed ring polygon (x/z) at given x: front = max z, back = min z
function ringZ(ring, x, front = true) {
  let best = null;
  for (let i = 0; i < ring.length; i++) {
    const p = ring[i], q = ring[(i + 1) % ring.length];
    if ((p[0] - x) * (q[0] - x) <= 0 && p[0] !== q[0]) {
      const t = (x - p[0]) / (q[0] - p[0]); const z = lerp(p[2], q[2], t);
      if (best === null || (front ? z > best : z < best)) best = z;
    }
  }
  return best;
}

function tubeLine(points, radius, mat, seg) {
  const curve = new THREE.CatmullRomCurve3(points.map((p) => new THREE.Vector3(...p)));
  return new THREE.Mesh(new THREE.TubeGeometry(curve, seg || Math.max(8, points.length * 4), radius, 6, false), mat);
}

function button(r, mat, rimMat) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.25, 24), mat);
  body.rotation.x = Math.PI / 2; g.add(body);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(r * 0.92, 0.06, 6, 24), rimMat); rim.position.z = 0.13; g.add(rim);
  for (const [dx, dy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
    const h = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.12, r * 0.12, 0.3, 8), rimMat);
    h.rotation.x = Math.PI / 2; h.position.set(dx * r * 0.28, dy * r * 0.28, 0.02); g.add(h);
  }
  return g;
}

function pinstripeTexture() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 64;
  const x = c.getContext('2d');
  x.fillStyle = '#1d2740'; x.fillRect(0, 0, 512, 64);
  // subtle twill noise
  for (let i = 0; i < 2500; i++) { x.fillStyle = `rgba(255,255,255,${Math.random() * 0.035})`; x.fillRect(Math.random() * 512, Math.random() * 64, 2, 1); }
  x.fillStyle = 'rgba(190,200,225,0.85)';
  for (let k = 0; k < 4; k++) x.fillRect(k * 128 + 62, 0, 4, 64); // 4 stripes per tile
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}

// ---------------------------------------------------------------- SHIRT
export function buildShirt(m, opts = {}) {
  const fabric = new THREE.MeshStandardMaterial({ color: opts.color || 0xf3efe6, roughness: 0.85, side: THREE.DoubleSide, name: 'shirt_fabric' });
  const seamMat = new THREE.MeshStandardMaterial({ color: 0xb9b09f, roughness: 0.9, name: 'topstitch' });
  const btnMat = new THREE.MeshStandardMaterial({ color: 0xece7dc, roughness: 0.35, metalness: 0.05, name: 'button' });
  const rimMat = new THREE.MeshStandardMaterial({ color: 0xa59c8a, roughness: 0.5, name: 'button_rim' });
  const G = new THREE.Group(); G.name = 'shirt';

  const D = m.D, K = m.K, shY = K - 4.5, waistY = 13, I2 = m.I / 2;
  const [aC, bC] = axes(m.A, 0.7), [aW, bW] = axes(m.B, 0.68), [aH, bH] = axes(m.C, 0.72);
  const [aN, bN] = axes(m.J + 1, 0.85);
  const drop = 4.5; // front neck drop
  const secA = (y) => keyed([[0, aH], [waistY, aW], [D, aC], [shY, I2 - 0.6], [K, aN]], y);
  const secB = (y) => keyed([[0, bH], [waistY, bW], [D, bC], [D + 6, bC * 0.92], [shY, 8.2], [K, bN]], y);
  const czAt = (y) => keyed([[0, 0], [D, 0.6], [shY, -1.2], [K, -1.6]], y); // bust forward, shoulders back
  const deform = (p) => { // drop the front neckline
    const w = smooth((p[1] - (shY - 2)) / (K - shY + 2));
    const zf = clamp01((p[2] - czAt(p[1])) / Math.max(1, secB(p[1])));
    p[1] -= drop * w * zf * zf; return p;
  };
  const N = 96, secs = [];
  const ys = []; for (let y = 0; y <= K + 1e-6; y += 0.5) ys.push(y);
  for (const y of ys) secs.push(ellipseRing(0, y, czAt(y), secA(y), secB(y), N, -Math.PI / 2).map(deform));
  // hem: slight shirt-tail curve (sides 1.5 cm higher)
  G.add(Object.assign(new THREE.Mesh(loft(secs, 0.1, 0.1), fabric), { name: 'body' }));
  const ringAt = (y) => ellipseRing(0, y, czAt(y), secA(y), secB(y), 180, -Math.PI / 2);
  const onSurf = (x, y, front) => { const z = ringZ(ringAt(y), x, front); return z === null ? null : deform([x, y, z + (front ? 0.12 : -0.12)]); };

  // placket + buttons
  const pl = [];
  for (let y = 0; y <= K; y += 1) {
    const L = onSurf(-m.O / 2, y, true), R = onSurf(m.O / 2, y, true);
    if (L && R) { L[2] += 0.15; R[2] += 0.15; pl.push([L, R]); }
  }
  const plSecs = pl.map(([L, R]) => [L, R, [R[0], R[1], R[2] - 0.2], [L[0], L[1], L[2] - 0.2]]);
  G.add(Object.assign(new THREE.Mesh(loft(plSecs), fabric), { name: 'placket' }));
  for (const sx of [-m.O / 2 + 0.2, m.O / 2 - 0.2]) G.add(tubeLine(pl.map(([L]) => [sx, L[1], lerp(L[2], pl[0][0][2], 0) + 0.18]), 0.05, seamMat));
  const topY = pl[pl.length - 1][0][1];
  for (let i = 0; i < 6; i++) {
    const y = lerp(topY - 2, 6, i / 5);
    const p = onSurf(0, y, true); const b = button(0.6, btnMat, rimMat); b.position.set(0, p[1], p[2] + 0.35); G.add(b);
  }

  // princess seams (armhole princess, front) and back darts / yoke
  for (const s of [-1, 1]) {
    const pts = [];
    for (const [x, y] of [[aC * 0.8, D + 6], [aC * 0.62, D + 1], [aC * 0.5, D - 4], [aW * 0.5, waistY], [aH * 0.5, 0.3]]) {
      const p = onSurf(s * x, y, true); if (p) pts.push(p);
    }
    G.add(tubeLine(pts, 0.07, seamMat, 60));
    const dp = [];
    for (const [x, y] of [[aC * 0.42, D - 2], [aW * 0.45, waistY], [aH * 0.43, 3]]) { const p = onSurf(s * x, y, false); if (p) dp.push(p); }
    G.add(tubeLine(dp, 0.06, seamMat, 40));
  }
  const yokeY = K - 10, yoke = [];
  for (let x = -secA(yokeY) * 0.97; x <= secA(yokeY) * 0.97; x += 1) { const p = onSurf(x, yokeY, false); if (p) yoke.push(p); }
  G.add(tubeLine(yoke, 0.07, seamMat, 80));
  // side seams
  for (const s of [-1, 1]) { const sp = []; for (let y = 0; y <= D; y += 2) sp.push([s * (secA(y) + 0.05), y, czAt(y)]); G.add(tubeLine(sp, 0.05, seamMat, 30)); }

  // sleeves
  const alpha = THREE.MathUtils.degToRad(opts.armAngle ?? 22);
  const capH = 9, sleeveLen = m.F + capH, rB = m.G, cuffH = m.L;
  for (const s of [-1, 1]) {
    const d = new THREE.Vector3(s * Math.sin(alpha), -Math.cos(alpha), 0);
    const nUp = new THREE.Vector3(s * Math.cos(alpha), Math.sin(alpha), 0);
    const zAx = new THREE.Vector3(0, 0, 1);
    const [aB] = axes(rB, 0.85);
    const start = new THREE.Vector3(s * (I2 - 0.6), shY, -0.6).addScaledVector(nUp, -aB * 1.12);
    const circAt = (t) => keyed([[0, rB * 1.05], [capH, rB], [sleeveLen - cuffH - 4, m.H + 5], [sleeveLen - cuffH, m.H + 3.5]], t);
    const ss = [];
    for (let t = -2; t <= sleeveLen - cuffH + 0.5; t += 0.75) {
      const [a, b] = axes(circAt(Math.max(0, t)), 0.85);
      const c = start.clone().addScaledVector(d, t);
      const ring = [];
      for (let i = 0; i < 64; i++) { const th = (i / 64) * TAU; const p = c.clone().addScaledVector(nUp, a * Math.cos(th)).addScaledVector(zAx, b * Math.sin(th)); ring.push([p.x, p.y, p.z]); }
      ss.push(ring);
    }
    G.add(Object.assign(new THREE.Mesh(loft(ss, 0.1, 0.1, s < 0), fabric), { name: s > 0 ? 'sleeve_L' : 'sleeve_R' }));
    // cuff
    const cs = [];
    for (let t = sleeveLen - cuffH; t <= sleeveLen + 1e-6; t += cuffH / 6) {
      const [a, b] = axes(m.H + 0.6, 0.8); const c = start.clone().addScaledVector(d, t); const ring = [];
      for (let i = 0; i < 64; i++) { const th = (i / 64) * TAU; const p = c.clone().addScaledVector(nUp, a * Math.cos(th)).addScaledVector(zAx, b * Math.sin(th)); ring.push([p.x, p.y, p.z]); }
      cs.push(ring);
    }
    G.add(Object.assign(new THREE.Mesh(loft(cs, 0.1, 0.1, s < 0), fabric), { name: 'cuff' }));
    for (const t of [sleeveLen - cuffH + 0.3, sleeveLen - 0.3]) {
      const [a, b] = axes(m.H + 0.7, 0.8); const c = start.clone().addScaledVector(d, t); const ring = [];
      for (let i = 0; i <= 64; i++) { const th = (i / 64) * TAU; const p = c.clone().addScaledVector(nUp, a * Math.cos(th)).addScaledVector(zAx, b * Math.sin(th)); ring.push([p.x, p.y, p.z]); }
      G.add(tubeLine(ring, 0.05, seamMat, 64));
    }
    // cuff button (front-outer side) + sleeve placket line
    const [aCf, bCf] = axes(m.H + 0.6, 0.8);
    const bc = start.clone().addScaledVector(d, sleeveLen - cuffH / 2).addScaledVector(nUp, aCf * 0.35).addScaledVector(zAx, bCf * 0.95);
    const cb = button(0.5, btnMat, rimMat); cb.position.copy(bc); cb.position.z += 0.15; G.add(cb);
    // two pleats above cuff (back side)
    for (const k of [0.3, 0.6]) {
      const [a, b] = axes(m.H + 3.5, 0.85);
      const p0 = start.clone().addScaledVector(d, sleeveLen - cuffH - 0.1).addScaledVector(nUp, -a * k).addScaledVector(zAx, -b * Math.sqrt(1 - k * k) - 0.1);
      const p1 = start.clone().addScaledVector(d, sleeveLen - cuffH - 4).addScaledVector(nUp, -a * k).addScaledVector(zAx, -b * Math.sqrt(1 - k * k) - 0.1);
      G.add(tubeLine([[p0.x, p0.y, p0.z], [p1.x, p1.y, p1.z]], 0.05, seamMat, 6));
    }
  }

  // collar stand + pointed collar
  const standTop = (th, h) => { // th: 0 = CF
    const x = aN * 1.03 * Math.sin(th), z = czAt(K) + bN * 1.03 * Math.cos(th);
    const p = deform([x, K, z]); return [p[0], p[1] + h, p[2]];
  };
  const st = [];
  for (let h = -0.5; h <= m.N + 1e-6; h += m.N / 4) { const r = []; for (let i = 0; i < 72; i++) r.push(standTop((i / 72) * TAU, h)); st.push(r); }
  G.add(Object.assign(new THREE.Mesh(loft(st), fabric), { name: 'collar_stand' }));
  const sb = button(0.45, btnMat, rimMat); const sp = standTop(0, m.N / 2); sb.position.set(sp[0], sp[1], sp[2] + 0.3); G.add(sb);
  // collar leaf: from right front around the back to left front; outer edge found by walking down the body surface
  const th0 = 0.14, rows = [];
  const leafW = (th) => lerp(m.M, 4.6, Math.sin(((th - th0) / (TAU - 2 * th0)) * Math.PI));
  const bodyPt = (th, y) => deform([secA(y) * Math.sin(th), y, czAt(y) + secB(y) * Math.cos(th)]);
  const walk = (th, w) => {
    let y = K, p = bodyPt(th, y), dist = 0;
    while (dist < w && y > 0) { const q = bodyPt(th, y - 0.2); dist += Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]); p = q; y -= 0.2; }
    return p;
  };
  const inner = [], outer = [];
  for (let i = 0; i <= 80; i++) {
    const th = lerp(th0, TAU - th0, i / 80);
    const endW = Math.max(0, 1 - Math.min(th - th0, TAU - th0 - th) / 0.8); // 1 at the collar fronts
    inner.push(standTop(th, m.N + 0.2));
    const side = th < Math.PI ? 1 : -1;
    const p = walk(th + side * endW * 0.55, leafW(th) + endW * 2.2);
    const o = new THREE.Vector3(p[0], 0, p[2] - czAt(p[1])).normalize();
    outer.push([p[0] + o.x * 0.9, p[1] + 0.2, p[2] + o.z * 0.9]);
  }
  for (let k = 0; k <= 4; k++) {
    const f = k / 4, bulge = Math.sin(f * Math.PI) * 0.6;
    rows.push(inner.map((pi, i) => {
      const po = outer[i]; const o = new THREE.Vector3(pi[0], 0, pi[2] - czAt(K)).normalize();
      return [lerp(pi[0], po[0], f) + o.x * bulge, lerp(pi[1], po[1], f) + bulge * 0.4, lerp(pi[2], po[2], f) + o.z * bulge];
    }));
  }
  // build leaf as open strip
  const lp = [], li = [];
  rows.forEach((r) => r.forEach((p) => lp.push(...p)));
  for (let k = 0; k < rows.length - 1; k++) for (let i = 0; i < 80; i++) { const a = k * 81 + i, b = a + 1, c = a + 81, d2 = c + 1; li.push(a, c, b, b, c, d2); }
  const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(lp, 3)); lg.setIndex(li); lg.computeVertexNormals();
  G.add(Object.assign(new THREE.Mesh(lg, fabric), { name: 'collar' }));
  G.add(tubeLine(rows[4], 0.07, seamMat, 160)); G.add(tubeLine(rows[0], 0.06, seamMat, 160));

  G.userData = { height: K + m.N + 1, width: I2 * 2 };
  return G;
}

// ---------------------------------------------------------------- TROUSERS
export function buildPants(m, opts = {}) {
  const tex = pinstripeTexture();
  tex.repeat.set(1 / 5.2, 1); // one tile (4 stripes) per 5.2 cm → 1.3 cm stripe spacing
  const fabric = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.8, side: THREE.DoubleSide, name: 'pinstripe_suiting' });
  const fabricWB = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.8, side: THREE.DoubleSide, name: 'waistband' });
  const seamMat = new THREE.MeshStandardMaterial({ color: 0x3a4766, roughness: 0.9, name: 'seam' });
  const creaseMat = new THREE.MeshStandardMaterial({ color: 0x2c3858, roughness: 0.6, name: 'crease' });
  const btnMat = new THREE.MeshStandardMaterial({ color: 0x151b2b, roughness: 0.3, name: 'button' });
  const rimMat = new THREE.MeshStandardMaterial({ color: 0x40496a, roughness: 0.4, name: 'button_rim' });
  const G = new THREE.Group(); G.name = 'trousers';

  const top = m.E, yc = m.D, WB = m.J, hipY = top - 18, kneeY = yc - 33;
  const [aWa, bWa] = axes(m.A, 0.74), [aHi, bHi] = axes(m.I, 0.74);
  const tilt = 1.6; // back waist higher than front
  const tA = (y) => keyed([[yc - 2, aHi * 0.98], [hipY, aHi], [top, aWa]], y);
  const tB = (y) => keyed([[yc - 2, bHi * 0.95], [hipY, bHi], [top, bWa]], y);
  const tZ = (y) => keyed([[yc, -1.2], [hipY, -1.5], [top, -0.8]], y);
  const legR = (y) => keyed([[0, 1.05], [kneeY, 1.1], [yc, 1.25]], y);
  const legC = (y) => keyed([[0, m.H], [kneeY, m.G], [yc - 2.5, m.F], [yc + 2, m.F]], y);
  const legX = (y, aL) => keyed([[0, aL + 3.0], [kneeY, aL + 1.4], [yc, aL]], y);
  const Nout = 56, Nin = 24;
  const ys = []; for (let y = 0; y <= top - 0.0001; y += 0.75) ys.push(y); ys.push(top);
  const waistDY = (z, y) => (y > top - 6 ? -tilt * clamp01((z - tZ(y)) / tB(y)) + tilt * clamp01(-(z - tZ(y)) / tB(y)) * 1.4 : 0) * smooth((y - (top - 6)) / 6);

  const legSections = (s) => ys.map((y) => {
    const [aL, bL] = axes(legC(Math.min(y, yc + 2)), legR(Math.min(y, yc)));
    const cx = legX(Math.min(y, yc), aL);
    const w = 1 - smooth((y - (yc - 1.5)) / 11); // 1 = separate leg, 0 = half torso
    const a = tA(y), b = tB(y), cz = tZ(y), ring = [];
    for (let i = 0; i < Nout; i++) { // outer half
      const t = -Math.PI / 2 + (i / Nout) * Math.PI;
      const D = [a * Math.cos(t), cz + b * Math.sin(t)], L = [cx + aL * Math.cos(t), bL * Math.sin(t)];
      ring.push([s * lerp(D[0], L[0], w), y, lerp(D[1], L[1], w)]);
    }
    for (let i = 0; i < Nin; i++) { // inner half / centre seam
      const t = Math.PI / 2 + (i / Nin) * Math.PI;
      const zD = lerp(cz + b, cz - b, i / Nin);
      const D = [0, zD], L = [cx + aL * Math.cos(t), bL * Math.sin(t)];
      ring.push([s * lerp(D[0], L[0], w), y, lerp(D[1], L[1], w)]);
    }
    for (const p of ring) p[1] += waistDY(p[2], y);
    return ring;
  });
  const legRings = {};
  for (const s of [-1, 1]) {
    const secs = legSections(s); legRings[s] = secs;
    const g = loft(secs, 1, 1, s < 0, Nout);
    // stripes run vertically: u from arc length
    const uv = g.getAttribute('uv'); for (let i = 0; i < uv.count; i++) uv.setY(i, uv.getY(i) * 0.02);
    G.add(Object.assign(new THREE.Mesh(g, fabric), { name: s > 0 ? 'leg_L' : 'leg_R' }));
  }
  const surf = (x, y, front) => {
    const s = x >= 0 ? 1 : -1; const secs = legRings[s];
    const j = Math.min(secs.length - 1, Math.max(0, Math.round(y / 0.75)));
    const z = ringZ(secs[j], x, front); return z === null ? null : [x, secs[j].reduce((acc, p) => acc, y) + waistDY(z, y), z + (front ? 0.12 : -0.12)];
  };

  // waistband
  const wbSecs = [];
  for (let h = 0; h <= WB + 1e-6; h += WB / 4) {
    const y = top - WB + h, r = ellipseRing(0, y, tZ(y), tA(y) + 0.35, tB(y) + 0.35, 120, -Math.PI / 2);
    for (const p of r) p[1] += waistDY(p[2] - 0, y) ; wbSecs.push(r);
  }
  const wbg = loft(wbSecs, 1, 1); const wuv = wbg.getAttribute('uv'); for (let i = 0; i < wuv.count; i++) { const u = wuv.getX(i), v = wuv.getY(i); wuv.setXY(i, v * 2.0, u * 0.02); }
  G.add(Object.assign(new THREE.Mesh(wbg, fabricWB), { name: 'waistband' }));
  const wbLine = (h) => { const y = top - WB + h; const r = ellipseRing(0, y, tZ(y), tA(y) + 0.45, tB(y) + 0.45, 120, 0); for (const p of r) p[1] += waistDY(p[2], y); r.push(r[0]); return r; };
  G.add(tubeLine(wbLine(0.2), 0.06, seamMat, 240)); G.add(tubeLine(wbLine(WB - 0.2), 0.06, seamMat, 240));
  // waistband button (CF, slightly to wearer's left overlap)
  const wb = button(0.9, btnMat, rimMat); const wbz = tZ(top - WB / 2) + tB(top - WB / 2) + 0.5; wb.position.set(-1.6, top - WB / 2 - tilt + 0.1, wbz); G.add(wb);

  // belt loops: CB, 2 back, 2 front
  const loopAng = [Math.PI, Math.PI - 0.75, Math.PI + 0.75, 0.62, -0.62];
  for (const th of loopAng) {
    const y = top - WB / 2, x = (tA(y) + 0.75) * Math.sin(th), z = tZ(y) + (tB(y) + 0.75) * Math.cos(th);
    const lp = new THREE.Mesh(new THREE.BoxGeometry(1, 5, 0.35), fabricWB);
    lp.position.set(x, y - 0.8 + waistDY(z, y), z); lp.rotation.y = th; G.add(lp);
  }

  // fly (J-stitch) on wearer's left front, centre front seam, crease lines, side seams
  const fly = []; for (let y = top - WB - 0.5; y >= top - WB - 16; y -= 1) fly.push(surf(-3.2, y, true));
  for (let k = 1; k <= 5; k++) { const a = k / 5 * Math.PI / 2; fly.push(surf(-3.2 * Math.cos(a) - 0.05, top - WB - 16 - 2.2 * Math.sin(a), true)); }
  G.add(tubeLine(fly.filter(Boolean), 0.06, seamMat, 80));
  for (const front of [true, false]) {
    const cf = []; for (let y = yc + 1; y <= top - WB; y += 1) cf.push(surf(front ? 0.02 : -0.02, y, front));
    G.add(tubeLine(cf.filter(Boolean), 0.06, seamMat, 60));
  }
  for (const s of [-1, 1]) {
    for (const front of [true, false]) {
      const cr = [];
      for (let y = 1; y <= (front ? top - WB : yc + 6); y += 2) {
        const [aL] = axes(legC(Math.min(y, yc)), legR(Math.min(y, yc)));
        const cx = y <= yc ? legX(y, aL) : lerp(legX(yc, aL), tA(y) * 0.5, smooth((y - yc) / (top - WB - yc)));
        const p = surf(s * cx, y, front); if (p) { p[2] += front ? 0.05 : -0.05; cr.push(p); }
      }
      G.add(tubeLine(cr, 0.09, creaseMat, 120));
    }
    // side seam
    const sd = [];
    for (let y = 0; y <= top - WB; y += 2) {
      const secs = legRings[s]; const j = Math.min(secs.length - 1, Math.round(y / 0.75)); let best = secs[j][0];
      for (const p of secs[j]) if (s * p[0] > s * best[0]) best = p;
      sd.push([best[0] + s * 0.08, best[1], best[2]]);
    }
    G.add(tubeLine(sd, 0.06, seamMat, 120));
    // back welt pocket + dart
    const py = top - WB - 6.5, px = s * aWa * 0.5;
    const pw = [];
    for (let dx = -m.N / 2; dx <= m.N / 2 + 1e-6; dx += 1) pw.push(surf(px + dx, py, false));
    const valid = pw.filter(Boolean);
    const wsec = valid.map((p) => [[p[0], p[1] + 0.5, p[2] - 0.12], [p[0], p[1] - 0.5, p[2] - 0.12], [p[0], p[1] - 0.5, p[2] + 0.1], [p[0], p[1] + 0.5, p[2] + 0.1]]);
    G.add(Object.assign(new THREE.Mesh(loft(wsec), new THREE.MeshStandardMaterial({ color: 0x0f1527, roughness: 0.7, side: THREE.DoubleSide })), { name: 'welt_pocket' }));
    const dt = [surf(px, top - WB, false), surf(px, py + 1.5, false)].filter(Boolean);
    G.add(tubeLine(dt, 0.07, seamMat, 8));
  }
  G.userData = { height: top + 2, width: 60 };
  return G;
}

// ---------------------------------------------------------------- measurement overlays
export function dimLine(p0, p1, label, color = 0x1f4fd1) {
  const g = new THREE.Group();
  const mat = new THREE.MeshBasicMaterial({ color, depthTest: false, transparent: true, toneMapped: false });
  const a = new THREE.Vector3(...p0), b = new THREE.Vector3(...p1);
  const dashes = Math.max(2, Math.round(a.distanceTo(b) / 1.6));
  for (let i = 0; i < dashes; i += 2) {
    const s = a.clone().lerp(b, i / dashes), e = a.clone().lerp(b, Math.min(1, (i + 1) / dashes));
    const m = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, s.distanceTo(e), 6), mat);
    m.position.copy(s.clone().add(e).multiplyScalar(0.5)); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), e.clone().sub(s).normalize());
    m.renderOrder = 10; g.add(m);
  }
  for (const p of [a, b]) { const d = new THREE.Mesh(new THREE.SphereGeometry(0.45, 12, 8), mat); d.position.copy(p); d.renderOrder = 10; g.add(d); }
  if (label) {
    const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
    x.fillStyle = '#1f4fd1'; x.beginPath(); x.arc(64, 64, 60, 0, TAU); x.fill();
    x.fillStyle = '#fff'; x.font = 'bold 72px Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(label, 64, 68);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: Object.assign(new THREE.CanvasTexture(c), { colorSpace: THREE.SRGBColorSpace }), depthTest: false, toneMapped: false }));
    sp.scale.set(3.6, 3.6, 1); sp.position.copy(a.clone().lerp(b, 0.5)); sp.renderOrder = 11; g.add(sp);
  }
  return g;
}
