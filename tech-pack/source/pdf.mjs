import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://' + process.cwd() + '/techpack.html'); await p.waitForLoadState('networkidle');
await p.pdf({ path: 'techpack.pdf', format: 'A4', landscape: true, printBackground: true, preferCSSPageSize: true });
await p.setViewportSize({ width: 1123, height: 794 });
const ov = await p.$$eval('.page', (e) => e.map((x, i) => [i + 1, x.scrollHeight - x.clientHeight, [...x.querySelectorAll('img')].filter((m) => !m.naturalWidth).length]).filter((r) => r[1] > 2 || r[2]));
console.log('overflow/missing:', JSON.stringify(ov));
const els = await p.$$('.page'); for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: `prev/p${i + 1}.png` });
await b.close();
