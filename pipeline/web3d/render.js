// MoneyScope animation renderer (no Blender): three.js + Canvas 2D in headless Chromium, frames piped to ffmpeg.
//   node pipeline/web3d/render.js <episode_dir> shots 1.0 2.5 ...     single frames  -> <work>/shots/<t>.jpg
//   node pipeline/web3d/render.js <episode_dir> audit                 every text on screen, 10 times a second -> build/text_audit.json
//   node pipeline/web3d/render.js <episode_dir> segs <workers> [i..]  the video in pieces -> <work>/segs/seg_XX.mp4
//   node pipeline/web3d/render.js <episode_dir> thumb                 thumbnail (1080x1920 for a Short, 1280x720 for a long-form) -> thumbnail.jpg
// Needs: npm three (THREE_DIR, default /tmp/ms_engine/node_modules) and Playwright's Chromium. <work> = MS_WORK or /tmp/ms_work/<slug>.
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
let pw; for (const m of ['playwright', '/opt/node-tools/node_modules/playwright']) { try { pw = require(m); break; } catch (e) { } }
const EP = path.resolve(process.argv[2]), MODE = process.argv[3], ARG = process.argv.slice(4), ROOT = path.resolve(__dirname, '../..'), THREE_DIR = process.env.THREE_DIR || '/tmp/ms_engine/node_modules';
const WORK = process.env.MS_WORK || path.join('/tmp/ms_work', path.basename(EP)), SEG_FRAMES = 150;
const TLF = path.join(EP, 'build/timeline.json'), TALL = fs.existsSync(TLF) && (JSON.parse(fs.readFileSync(TLF)).h || 1080) > 1080; // a Short is vertical
const FLAGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage'];
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.otf': 'font/otf' };
const map = u => u === '/' ? path.join(__dirname, 'index.html') : u.startsWith('/three/') ? path.join(THREE_DIR, u) : u.startsWith('/kit/') ? path.join(__dirname, u.slice(5)) : u.startsWith('/fonts/') ? path.join(ROOT, 'assets', u) : path.join(EP, u.replace(/^\/ep\//, ''));
const serve = () => new Promise(ok => { const s = http.createServer((q, a) => { const f = map(decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { a.writeHead(404); return a.end(); } a.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(a); }); s.listen(0, '127.0.0.1', () => ok(s)); });
async function page(port) {
  const b = await pw.chromium.launch({ args: FLAGS }), p = await b.newPage({ viewport: TALL ? { width: 1080, height: 1920 } : { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('PAGE ERROR', e.message)); p.on('console', m => { if (m.type() === 'error' || m.text().startsWith('LOG')) console.log(m.text().slice(0, 500)); });
  await p.goto(`http://127.0.0.1:${port}/`); await p.waitForFunction('window.READY || window.FAILED', null, { timeout: 90000 }); return [b, p];
}
(async () => {
  const srv = await serve(), port = srv.address().port; for (const d of ['shots', 'segs']) fs.mkdirSync(path.join(WORK, d), { recursive: true });
  if (MODE === 'shots') {
    const ts = ARG.map(Number), n = Math.min(3, ts.length); await Promise.all([...Array(n).keys()].map(async w => { const [b, p] = await page(port); for (let i = w; i < ts.length; i += n) { const t0 = Date.now(), d = await p.evaluate(t => grab(t), ts[i]); fs.writeFileSync(path.join(WORK, 'shots', ts[i].toFixed(2).padStart(6, '0') + '.jpg'), Buffer.from(d, 'base64')); console.log(ts[i], Date.now() - t0, 'ms'); } await b.close(); }));
  } else if (MODE === 'thumb') {
    const [b, p] = await page(port); fs.writeFileSync(path.join(EP, 'thumbnail.jpg'), Buffer.from(await p.evaluate(() => thumb()), 'base64')); await b.close();
  } else if (MODE === 'audit') {
    const part = await Promise.all([0, 1, 2, 3].map(async w => { const [b, p] = await page(port), r = await p.evaluate(w => { const o = [], n = Math.floor(TOTAL * 10); for (let i = Math.floor(n * w / 4); i < Math.floor(n * (w + 1) / 4); i++) o.push({ t: i / 10, items: audit(i / 10) }); return o; }, w); await b.close(); return r; })), rows = part.flat(); fs.writeFileSync(path.join(EP, 'build/text_audit.json'), JSON.stringify(rows)); console.log('audited', rows.length); // no 3D drawing while auditing: fast
  } else if (MODE === 'segs') {
    const [b0, p0] = await page(port), nf = await p0.evaluate('NFRAMES'), fps = await p0.evaluate('FPS'); await b0.close();
    const nseg = Math.ceil(nf / SEG_FRAMES), todo = ARG.length > 1 ? ARG.slice(1).map(Number) : [...Array(nseg).keys()], T0 = Date.now(); let done = 0; const all = todo.length;
    await Promise.all([...Array(+ARG[0] || 4).keys()].map(async () => {
      let [b, p] = await page(port), mine = 0;
      while (todo.length) {
        const i = todo.shift(), a = i * SEG_FRAMES, z = Math.min(nf, a + SEG_FRAMES), out = path.join(WORK, 'segs', `seg_${String(i).padStart(3, '0')}.mp4`), tmp = out.replace('.mp4', '.part.mp4');
        const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', String(fps), '-i', '-', '-vf', 'scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
        for (let f = a; f < z; f++) if (!ff.stdin.write(Buffer.from(await p.evaluate(t => grab(t), f / fps), 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
        ff.stdin.end(); await new Promise((r, j) => ff.on('close', c => c ? j(new Error('ffmpeg ' + c)) : r())); fs.renameSync(tmp, out); done++; console.log(`seg ${i} (${a}-${z - 1}) ${done}/${all} ${((Date.now() - T0) / 1000).toFixed(0)} s`);
        if (++mine % 8 === 0 && todo.length) { await b.close(); [b, p] = await page(port); }
      }
      await b.close();
    }));
  }
  srv.close();
})().catch(e => { console.error(e); process.exit(1); });
