import fs from 'fs'; import { STYLES, graded } from './specs.mjs';
const g = {}; for (const [k, s] of Object.entries(STYLES)) { g[k] = {}; for (const z of s.sizes) g[k][z] = graded(s, z); }
fs.writeFileSync('specs.json', JSON.stringify({ STYLES, g }));
