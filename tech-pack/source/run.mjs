import http from 'http'; import fs from 'fs'; import path from 'path';
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const root = path.resolve('.'); const outDir = process.argv[3] || 'out'; fs.mkdirSync(outDir, { recursive: true });
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); fs.createReadStream(f).pipe(r); }).listen(8765);
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await b.newPage(); p.on('console', (m) => console.log('[page]', m.text())); p.on('pageerror', (e) => console.log('[err]', e.message));
await p.goto('http://localhost:8765/render.html'); await p.waitForFunction(() => window.ready, null, { timeout: 60000 });
const out = await p.evaluate((w) => window.run(w), process.argv[2] || 'quick');
for (const [k, v] of Object.entries(out)) {
  const name = k.includes('.') ? k : k + '.png';
  fs.writeFileSync(path.join(outDir, name), Buffer.from(v.startsWith('data:') ? v.split(',')[1] : v, 'base64'));
}
console.log(Object.keys(out).join(' ')); await b.close(); srv.close();
