import sys, numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert('RGB')).astype(float)[330:860, 380:1220]
bg = np.median(im[:40, :40].reshape(-1, 3), axis=0); d = np.linalg.norm(im - bg, axis=2)
navy = np.median(im[d > 0.92 * d.max()].reshape(-1, 3), axis=0)
rows = np.where((d > 40).sum(1) > 0)[0]; bands = []; s = rows[0]
for a, b in zip(rows, rows[1:]):
    if b - a > 8: bands.append((s, a)); s = b
bands.append((s, rows[-1])); print('bands', bands, 'bg', bg, 'navy', navy)
(c0, c1), (w0, w1), (t0, t1) = bands[:3]
# camel = ampersand (inside the wordmark band) + tagline
wb = im[w0:w1 + 1]; dn = bg - navy
def split(px):
    v = bg - px; an = (v @ dn) / (dn @ dn); rn = np.linalg.norm(v - an[..., None] * dn, axis=-1); return an, rn
an, rn = split(wb); strong = d[w0:w1 + 1] > 60; cam_px = strong & (rn > 28)
cols = np.where(cam_px.sum(0) > 2)[0]; a0, a1 = cols.min() - 4, cols.max() + 4; camel = np.median(wb[:, a0:a1][cam_px[:, a0:a1]].reshape(-1, 3), axis=0); print('amp cols', a0, a1, 'camel', camel)
H, W = im.shape[:2]; isc = np.zeros((H, W), bool); isc[w0 - 6:w1 + 7, a0:a1 + 1] = True; isc[t0 - 6:, :] = True
dc = bg - camel; v = bg - im
alpha = np.where(isc, (v @ dc) / (dc @ dc), (v @ dn) / (dn @ dn)); alpha = np.clip((alpha - 0.06) / 0.86, 0, 1)
ink = np.where(isc[..., None], np.array([169, 140, 102.0]), np.array([30, 43, 74.0]))
out = np.dstack([ink, alpha * 255]).astype(np.uint8); ys, xs = np.where(alpha > 0.1)
full = Image.fromarray(out, 'RGBA').crop((xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3))
full = full.resize((full.width * 3, full.height * 3), Image.LANCZOS); full.save(dst + '/logo_B_lockup.png')
m = out[c0 - 3:c1 + 4]; ys, xs = np.where(m[..., 3] > 25); mono = Image.fromarray(m, 'RGBA').crop((xs.min() - 2, 0, xs.max() + 3, m.shape[0]))
mono = mono.resize((mono.width * 3, mono.height * 3), Image.LANCZOS); mono.save(dst + '/logo_B_monogram.png'); print(full.size, mono.size)
chk = Image.new('RGB', (full.width + mono.width + 60, full.height + 40), (234, 224, 206)); chk.paste(full, (20, 20), full); chk.paste(mono, (full.width + 40, 20), mono); chk.save(dst + '/check.jpg', quality=90)
