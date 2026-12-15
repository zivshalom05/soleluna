import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://' + process.cwd() + '/techpack.html'); await p.waitForLoadState('networkidle');
await p.pdf({ path: 'techpack.pdf', format: 'A4', landscape: true, printBackground: true, preferCSSPageSize: true });
await p.setViewportSize({ width: 1123, height: 794 });
const n = await p.$$eval('.page', (e) => e.length);
for (let i = 0; i < n; i++) { const el = (await p.$$('.page'))[i]; await el.screenshot({ path: `prev/p${i + 1}.png` }); }
await b.close();
