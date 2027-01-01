// MoneyScope animation kit: time helpers, text, captions, three.js helpers (market mountain, savers, bill stacks). Shared by every MoneyScope episode's scene/main.js.
import * as THREE from 'three';
export { THREE }; export const json = u => fetch(u).then(r => { if (!r.ok) throw new Error('missing ' + u); return r.json(); });
export const TL = await json('/ep/build/timeline.json'), W = TL.w || 1920, H = TL.h || 1080, TALL = H > W; // a Short is 1080x1920, a long-form 1920x1080 (timeline.py decides)
export const stage = document.getElementById('stage'); stage.width = W; stage.height = H; export const ctx = stage.getContext('2d', { alpha: false });
export const C = { bg0: '#101d4d', bg1: '#040714', green: '#2ee6a0', gold: '#ffc83d', red: '#ff4d62', blue: '#86b4ff', white: '#ffffff', mute: '#aab9de', dark: '#060a1c', panel: 'rgba(8,14,38,.86)' };
export const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, lerp = (a, b, u) => a + (b - a) * u, ramp = (t, a, b) => clamp((t - a) / (b - a)), ease = u => u * u * (3 - 2 * u), out = u => 1 - (1 - u) ** 3, pop = u => u <= 0 ? 0 : u >= 1 ? 1 : 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2;
export const mix = (t, a, b) => ease(ramp(t, a, b)), win = (t, a, b, i = .25, o = .25) => Math.min(ramp(t, a, a + i), 1 - ramp(t, b - o, b));
export const st = i => TL.lines[i].start, en = i => TL.lines[i].end, norm = w => w.toLowerCase().replace(/[^a-z0-9']/g, '');
export function at(i, word, n = 1) { const q = norm(word), ws = TL.lines[i].words, ex = ws.filter(w => norm(w[0]) === q), l = ex.length >= n ? ex : ws.filter(w => norm(w[0]).startsWith(q)); if (l.length < n) throw new Error(`no word "${word}" in line ${i}`); return l[n - 1][1]; } // start time of the nth "word" in line i (whole word first, then prefix)
export const money = v => '$' + Math.round(v).toLocaleString('en-US');
// ---------- text (every draw can be logged for the reading-time and overlap check)
export const LOG = { on: false, items: [] };
export function text(s, x, y, size, col = C.white, o = {}) {
  s = String(s); const a = (o.a ?? 1) * ctx.globalAlpha; if (a < .012) return 0; ctx.save(); ctx.globalAlpha = Math.min(1, a); let k = o.k ?? 1; const font = z => `${o.wt || (o.f === 'in' ? 700 : 400)} ${z}px ${o.f === 'in' ? 'Inter' : '"Archivo Black"'}`;
  ctx.font = font(size); let w = ctx.measureText(s).width; if (o.maxw && w > o.maxw) { size *= o.maxw / w; ctx.font = font(size); w = ctx.measureText(s).width; }
  const al = o.al || 'c', cx = al === 'c' ? x : al === 'l' ? x + w / 2 : x - w / 2; ctx.translate(cx, y); ctx.scale(k, k); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = o.gb ?? 34; } if (o.st !== 0) { ctx.lineWidth = o.st ?? Math.max(4, size * .13); ctx.strokeStyle = o.sc || C.dark; ctx.strokeText(s, 0, 0); ctx.shadowBlur = 0; } ctx.fillStyle = col; ctx.fillText(s, 0, 0); ctx.restore();
  if (LOG.on) LOG.items.push({ s, a: +a.toFixed(3), b: [cx - w * k / 2, y - size * k * .42, cx + w * k / 2, y + size * k * .42].map(v => +v.toFixed(1)), g: o.g || '' }); return w * k;
}
export function box(x, y, w, h, r, fill, stroke, lw = 3, a = 1) { ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } ctx.restore(); }
export function chip(s, x, y, size, bg, col = C.dark, o = {}) { const a = (o.a ?? 1); if (a < .012) return; ctx.save(); ctx.font = `400 ${size}px "Archivo Black"`; const w = ctx.measureText(s).width + size * 1.1; ctx.restore(); const h = size * 1.7, k = o.k ?? 1; box(x - w * k / 2, y - h * k / 2, w * k, h * k, h * k * .32, bg, null, 0, a); text(s, x, y + size * .04, size, col, { ...o, st: 0, a, k }); }
export function sky(c0 = C.bg0, c1 = C.bg1) { const g = ctx.createRadialGradient(W * .5, H * .34, 60, W * .5, H * .5, Math.max(W, H) * (TALL ? .62 : .75)); g.addColorStop(0, c0); g.addColorStop(1, c1); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
export function shade(y0, y1, a0, a1) { const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(4,7,20,${a0})`); g.addColorStop(1, `rgba(4,7,20,${a1})`); ctx.fillStyle = g; ctx.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0)); }
// ---------- captions, chapter name, progress bar, source line
/** In a Short the caption box ends above y 1,480 and the words stay left of x 955: the apps cover the rest. */
export function captions(t, y = TALL ? 1420 : 978, cx = TALL ? 498 : W / 2, maxw = TALL ? 886 : 1800) {
  for (const l of TL.lines) for (const c of l.cap) if (t >= c.t0 - .02 && t < c.t1) {
    let size = TALL ? 66 : 42; ctx.save(); ctx.font = `400 ${size}px "Archivo Black"`; let sp = size * .31, ws = c.w.map(([w]) => ctx.measureText(w).width); const raw = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1), fit = Math.min(1, maxw / raw); size *= fit; sp *= fit; ws = ws.map(v => v * fit); const tot = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1); ctx.restore();
    box(cx - tot / 2 - 26, y - size * .83, tot + 52, size * 1.66, 18, 'rgba(4,7,20,.74)'); if (LOG.on) LOG.items.push({ s: c.w.map(([w]) => w).join(' '), g: 'cap', a: 1, b: [cx - tot / 2, y - size * .83, cx + tot / 2, y + size * .83].map(v => +v.toFixed(1)) }); let x = cx - tot / 2; const keep = LOG.on; LOG.on = false;
    c.w.forEach(([w, a], i) => { const nx = i + 1 < c.w.length ? c.w[i + 1][1] : c.t1, on = t >= a && t < nx; text(w, x + ws[i] / 2, y + 2, size, on ? C.gold : t >= a ? C.white : '#c9d4f2', { st: 0 }); x += ws[i] + sp; }); LOG.on = keep; return;
  }
}
export function chrome(t) {
  if (TALL) { text('MONEYSCOPE', W / 2, 128, 27, C.gold, { st: 5, g: 'chrome', a: .85 }); ctx.fillStyle = 'rgba(255,255,255,.16)'; ctx.fillRect(0, 0, W, 12); ctx.fillStyle = C.gold; ctx.fillRect(0, 0, W * clamp(t / TL.total), 12); ctx.fillStyle = C.dark; for (const q of TL.chapters) if (q.t > 0) ctx.fillRect(W * q.t / TL.total - 2, 0, 4, 12); return; }
  shade(0, 110, .62, 0); const ch = TL.chapters; let c = 0; while (c + 1 < ch.length && t >= ch[c + 1].t - .05) c++;
  text('MONEYSCOPE', 48, 44, 26, C.gold, { al: 'l', st: 5, g: 'chrome' }); text(ch[c].title, 274, 45, 25, C.mute, { al: 'l', st: 5, f: 'in', g: 'chrome', a: c ? mix(t, ch[c].t, ch[c].t + .3) : 1 });
  const y = H - 10; ctx.fillStyle = 'rgba(255,255,255,.15)'; ctx.fillRect(0, y, W, 10); ctx.fillStyle = C.gold; ctx.fillRect(0, y, W * clamp(t / TL.total), 10); ctx.fillStyle = C.dark; for (const q of ch) if (q.t > 0) ctx.fillRect(W * q.t / TL.total - 2, y, 4, 10);
}
export const source = (s, a = 1) => { if (TALL) { text('Source: ' + s, W / 2, 1342, 25, '#c3cfee', { f: 'in', wt: 600, st: 5, a: a * .95, g: 'src', maxw: 900 }); return; } shade(H, 860, .78 * a, 0); text('Source: ' + s, W / 2, 1044, 22, '#c3cfee', { f: 'in', wt: 600, st: 4, a: a * .95, g: 'src' }); };
// ---------- three.js
export const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12; renderer.setClearColor(0, 0);
export const camera = new THREE.PerspectiveCamera(35, W / H, .1, 600); const V = (a) => new THREE.Vector3(...a);
export function view(pos, look, fov = 35, up = 0) { if (up) camera.setViewOffset(W, H, 0, up, W, H); else if (camera.view) camera.clearViewOffset(); camera.fov = fov; camera.position.set(...pos); camera.lookAt(...look); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); }
export function path(t, K) { let i = 0; while (i + 1 < K.length && t >= K[i + 1][0]) i++; if (t <= K[0][0]) return K[0].slice(1); if (i + 1 >= K.length) return K[K.length - 1].slice(1); const a = K[i], b = K[i + 1], u = ease(ramp(t, a[0], b[0])); return a.slice(1).map((v, j) => Array.isArray(v) ? v.map((q, m) => lerp(q, b[j + 1][m], u)) : lerp(v, b[j + 1], u)); }
export const cam = (t, K) => view(...path(t, K));
/** frames a subject: the point [x, y, z] lands on pixel row py, `wide` units fill the picture's width there; pitch and yaw in degrees; made to be animated with path() */
export function fit(p, wide, py = H / 2, pitch = 6, yaw = 0, fov = 30) { const d = wide / (2 * Math.tan(fov * Math.PI / 360) * W / H), a = pitch * Math.PI / 180, b = yaw * Math.PI / 180; view([p[0] + d * Math.cos(a) * Math.sin(b), p[1] + d * Math.sin(a), p[2] + d * Math.cos(a) * Math.cos(b)], p, fov, H / 2 - py); }
export function draw(scene) { if (LOG.on) return; renderer.render(scene, camera); ctx.drawImage(renderer.domElement, 0, 0); }
export function proj(x, y, z) { const v = new THREE.Vector3(x, y, z).project(camera); return [(v.x + 1) * W / 2, (1 - v.y) * H / 2, v.z]; }
export function lights(scene, o = {}) { const h = new THREE.HemisphereLight('#b9ccff', '#0a1030', o.h ?? 1.15), k = new THREE.DirectionalLight('#fff1d8', o.k ?? 2.6), r = new THREE.DirectionalLight('#5f8dff', o.r ?? 1.6); k.position.set(...(o.kp || [-30, 46, 40])); r.position.set(...(o.rp || [40, 20, -40])); scene.add(h, k, r); return { h, k, r }; }
const hash = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };
const noise = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = ease(x - i), v = ease(y - j); return lerp(lerp(hash(i, j), hash(i + 1, j), u), lerp(hash(i, j + 1), hash(i + 1, j + 1), u), v); };
/** Mountain range whose crest is a data line. xs, hs: crest points; red: [from, to] index pairs drawn in red. Returns {group, reveal(u 0..1), crest(i)} */
export function mountain(xs, hs, red = [], o = {}) {
  const n = xs.length, R = o.rows || 13, wd = o.width || 9, rows = 2 * R + 1, pos = [], col = [], idx = [], c = new THREE.Color(), base = new THREE.Color(o.c0 || '#0e1b46'), mid = new THREE.Color(o.c1 || '#1c5a86'), top = new THREE.Color(o.c2 || '#39d9a4'), rc = new THREE.Color(C.red);
  const isRed = i => red.some(([a, b]) => i >= a && i <= b) ? 1 : 0;
  for (let i = 0; i < n; i++) for (let r = -R; r <= R; r++) {
    const q = Math.abs(r) / R, z = Math.sign(r) * wd * (.35 + .65 * Math.min(1, hs[i] / 14)) * q ** 1.12, p = (1 - q) ** 1.35, nz = (noise(xs[i] * .9 + 7, z * .8 + 3) - .5) * 2.3 + (noise(xs[i] * 2.7, z * 2.3) - .5) * 1.0;
    pos.push(xs[i], Math.max(0, hs[i] * p + (r ? nz * Math.min(1, q * 3.2) * (1 - q) ** .5 * Math.min(1, hs[i] / 7) : 0)), z);
    c.copy(base).lerp(mid, clamp(p * 1.7)); c.lerp(top, clamp((p - .5) * 1.9)); if (isRed(i)) c.lerp(rc, clamp((p - .18) * 1.5)); col.push(c.r, c.g, c.b);
  }
  for (let i = 0; i < n - 1; i++) for (let r = 0; r < rows - 1; r++) { const a = i * rows + r, b = a + rows; idx.push(a, a + 1, b, b, a + 1, b + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: .82, metalness: .04, side: THREE.DoubleSide }));
  const tp = [], tc = [], ti = [], S = 6, rad = o.line ?? .13, gr = new THREE.Color(o.lc || '#c9ffe9'), rd = new THREE.Color('#ff8a98');
  for (let i = 0; i < n; i++) { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), dx = xs[b] - xs[a], dy = hs[b] - hs[a], l = Math.hypot(dx, dy) || 1, k = isRed(i) ? rd : gr; for (let s = 0; s < S; s++) { const th = s / S * Math.PI * 2, u = Math.cos(th) * rad, v = Math.sin(th) * rad; tp.push(xs[i] - dy / l * u, hs[i] + .06 + dx / l * u, v); tc.push(k.r, k.g, k.b); } }
  for (let i = 0; i < n - 1; i++) for (let s = 0; s < S; s++) { const a = i * S + s, b = i * S + (s + 1) % S; ti.push(a, b, a + S, a + S, b, b + S); }
  const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(tp, 3)); lg.setAttribute('color', new THREE.Float32BufferAttribute(tc, 3)); lg.setIndex(ti); const line = new THREE.Mesh(lg, new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false }));
  const group = new THREE.Group(); group.add(m, line); const crest = f => { const i = clamp(Math.floor(f), 0, n - 1), j = Math.min(n - 1, i + 1), u = f - i; return [lerp(xs[i], xs[j], u), lerp(hs[i], hs[j], u), 0]; };
  return { group, mesh: m, line, crest, reveal(u) { const k = Math.max(1, Math.ceil(clamp(u) * (n - 1))); g.setDrawRange(0, k * (rows - 1) * 6); lg.setDrawRange(0, k * S * 6); } };
}
export function floor(scene, o = {}) { const m = new THREE.Mesh(new THREE.PlaneGeometry(o.w || 400, o.d || 260, 1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { a: { value: new THREE.Color(o.c || '#2b4aa8') }, s: { value: o.s || 4 }, f: { value: o.f || 90 } }, vertexShader: 'varying vec3 p; void main(){ p=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }', fragmentShader: 'varying vec3 p; uniform vec3 a; uniform float s,f; void main(){ vec2 q=p.xz/s; vec2 d=abs(fract(q-.5)-.5)/fwidth(q); float l=1.-min(min(d.x,d.y),1.); float k=1.-smoothstep(f*.25,f,length(p.xz)); gl_FragColor=vec4(a,(l*.55+.10)*k); }' })); m.rotation.x = -Math.PI / 2; m.position.y = o.y ?? -.02; scene.add(m); return m; }
const blobT = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 4, 64, 64, 62); g.addColorStop(0, 'rgba(0,0,0,.75)'); g.addColorStop(.5, 'rgba(0,0,0,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
export function blob(r = 1) { const m = new THREE.Mesh(new THREE.PlaneGeometry(r * 2, r * 2), new THREE.MeshBasicMaterial({ map: blobT, transparent: true, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.y = .015; return m; }
/** A saver: a game piece with a face. kind: walt | penny | otto | cass */
export function saver(kind) {
  const col = { walt: '#ff4d62', penny: '#ffc21f', otto: '#25d794', cass: '#6ea2ff' }[kind], g = new THREE.Group(), M = (c, r = .32, e = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: .06, emissive: c, emissiveIntensity: e }), add = (geo, mat, x, y, z, p = g) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); p.add(m); return m; }, mc = M(col, .34, .10), dk = M('#0a0f24', .3), wh = M('#ffffff', .3, .25);
  const P = [[0, 0], [.72, 0], [.76, .08], [.72, .2], [.56, .3], [.46, .42], [.37, .75], [.31, 1.1], [.3, 1.24], [.43, 1.33], [.43, 1.42], [.25, 1.5], [0, 1.52]].map(p => new THREE.Vector2(...p)); add(new THREE.LatheGeometry(P, 40), mc, 0, 0, 0);
  const head = new THREE.Group(); head.position.y = 1.92; g.add(head); add(new THREE.SphereGeometry(.5, 36, 26), mc, 0, 0, 0, head); const eyes = [], brows = [];
  for (const s of [-1, 1]) { const e = add(new THREE.SphereGeometry(.125, 20, 16), wh, s * .18, .07, .42, head); e.scale.z = .55; const p = add(new THREE.SphereGeometry(.062, 16, 12), dk, s * .18, .06, .49, head); p.scale.z = .5; eyes.push([e, p, s]); const b = add(new THREE.BoxGeometry(.2, .045, .06), dk, s * .19, .27, .425, head); brows.push([b, s]); }
  const mouth = new THREE.Mesh(new THREE.TorusGeometry(.13, .024, 8, 20, Math.PI), dk); mouth.position.set(0, -.2, .455); head.add(mouth);
  if (kind === 'otto') { eyes.forEach(([e, p]) => { e.visible = p.visible = false; }); for (const s of [-1, 1]) { const l = add(new THREE.BoxGeometry(.31, .19, .08), M('#05070f', .08), s * .185, .07, .46, head); l.geometry.translate(0, 0, 0); } add(new THREE.BoxGeometry(.12, .04, .06), M('#05070f', .1), 0, .11, .47, head); }
  if (kind === 'penny') { const ball = add(new THREE.SphereGeometry(.34, 30, 22), new THREE.MeshStandardMaterial({ color: '#d9c6ff', roughness: .05, metalness: .1, transparent: true, opacity: .62, emissive: '#8f5cff', emissiveIntensity: .75 }), 0, .62, .82); add(new THREE.CylinderGeometry(.2, .28, .2, 24), M('#7a4a12', .5), 0, .2, .82); g.userData.ball = ball; }
  if (kind === 'cass') { const s = new THREE.Group(); s.position.set(0, 0, .86); g.add(s); for (let i = 0; i < 4; i++) add(new THREE.BoxGeometry(.72, .1, .34), M(i % 2 ? '#7fbf8d' : '#9ad4a5', .7), (i % 2) * .03, .06 + i * .115, 0, s); add(new THREE.BoxGeometry(.16, .47, .36), M('#e9d8a0', .6), 0, .235, 0, s); }
  if (kind === 'walt') { const b = add(new THREE.BoxGeometry(.3, .11, .05), M('#f3d2a6', .8), -.2, .39, .3, head); b.rotation.set(-.75, 0, .5); }
  g.userData.mood = (m, wob = 0) => { // m: -1 worried ... 1 happy
    brows.forEach(([b, s]) => { b.rotation.z = -s * (m < 0 ? -m * .5 : m * .14); b.position.y = .275 + .02 * m; }); mouth.rotation.z = m >= 0 ? Math.PI : 0; mouth.position.y = m >= 0 ? -.13 : -.25; mouth.scale.y = .35 + .65 * Math.min(1, Math.abs(m)); head.rotation.z = wob; }; g.userData.mood(kind === 'walt' ? -1 : 1); g.userData.head = head; g.add(blob(1.25)); return g;
}
export function flag(color, h = 2.4) { const g = new THREE.Group(), p = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, h, 10), new THREE.MeshStandardMaterial({ color: '#e8edff', roughness: .4 })); p.position.y = h / 2; const s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(1.35, -.42); s.lineTo(0, -.84); const f = new THREE.Mesh(new THREE.ShapeGeometry(s), new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide, toneMapped: false })); f.position.set(.04, h, 0); g.add(p, f); g.userData.cloth = f; return g; }
/** Stack of $100 bills, to scale: 1 unit = 1 foot; a bill is 6.14 x 2.61 in, 0.0043 in thick; a paper strap every 100 bills. */
export function bills(maxFt) {
  const w = 6.14 / 12, d = 2.61 / 12, px = 40, strap = .43 / 12, c = document.createElement('canvas'); c.width = 256; c.height = px * 4; const x = c.getContext('2d');
  for (let k = 0; k < 4; k++) { x.fillStyle = '#dfe9d8'; x.fillRect(0, k * px, 256, px); for (let i = 0; i < px; i += 2) { x.fillStyle = `rgba(${60 + 40 * hash(i, k)},${110 + 40 * hash(k, i)},80,.45)`; x.fillRect(0, k * px + i, 256, 1); } x.fillStyle = 'rgba(20,40,30,.5)'; x.fillRect(0, k * px, 256, 2); x.fillStyle = '#e0b648'; x.fillRect(98, k * px + 1, 60, px - 2); }
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.anisotropy = 4; const t = document.createElement('canvas'); t.width = 512; t.height = 218; const y = t.getContext('2d'); y.fillStyle = '#cfe3cb'; y.fillRect(0, 0, 512, 218); y.strokeStyle = '#3f7a55'; y.lineWidth = 9; y.strokeRect(12, 12, 488, 194); y.fillStyle = '#86b491'; y.beginPath(); y.ellipse(256, 109, 62, 78, 0, 0, 7); y.fill(); y.fillStyle = '#2f6a47'; y.font = '400 74px "Archivo Black"'; y.textAlign = 'center'; y.textBaseline = 'middle'; y.fillText('100', 112, 112); y.fillText('100', 402, 112);
  const tt = new THREE.CanvasTexture(t); tt.colorSpace = THREE.SRGBColorSpace; const side = new THREE.MeshStandardMaterial({ map: tx, roughness: .8 }), top = new THREE.MeshStandardMaterial({ map: tt, roughness: .75 }), m = new THREE.Mesh(new THREE.BoxGeometry(w, 1, d), [side, side, top, top, side, side]), g = new THREE.Group(); g.add(m, blob(.5)); const uv = m.geometry.attributes.uv, u0 = uv.array.slice();
  g.userData.height = ft => { const h = Math.max(.0004, ft); m.scale.y = h; m.position.y = h / 2; const rep = h / strap / 4; for (let i = 0; i < uv.count; i++) { const f = Math.floor(i / 4); if (f !== 2 && f !== 3) uv.array[i * 2 + 1] = u0[i * 2 + 1] * rep; } uv.needsUpdate = true; m.visible = ft > .0005; }; g.userData.height(maxFt); return g;
}
