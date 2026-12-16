import json, glob, os, math, sys
from PIL import Image, ImageDraw, ImageFont
S = json.load(open('specs.json'))['STYLES']; BG = (244, 245, 248); INK = (27, 34, 51); RED = (196, 30, 44)
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', n)
DST = sys.argv[1]; os.makedirs(DST, exist_ok=True)
def load(n):
    i = Image.open(f'out/{n}.png').convert('RGBA'); s = Image.new('RGB', i.size, BG); s.paste(i, (0, 0), i); return s
def save(im, n): im.save(f'{DST}/{n}.jpg', quality=90)
def ctext(d, x, y, t, fs, fill=INK, bg=None):
    f = F(fs); w = d.textlength(t, font=f)
    if bg: d.rounded_rectangle((x - w / 2 - 10, y - 4, x + w / 2 + 10, y + fs + 10), 8, fill=bg)
    d.text((x - w / 2, y), t, fill=fill, font=f)
def dimline(d, code, a, b, fs=30):
    ax, ay = a; bx, by = b; L = math.hypot(bx - ax, by - ay) or 1; nx, ny = -(by - ay) / L, (bx - ax) / L
    d.line((ax, ay, bx, by), fill=RED, width=4)
    for x, y in (a, b): d.line((x - nx * 12, y - ny * 12, x + nx * 12, y + ny * 12), fill=RED, width=4)
    return ((ax + bx) / 2, (ay + by) / 2, code)
def badges(d, bs, fs=30):
    placed = []
    for x, y, code in bs:
        for _ in range(8):
            if all(math.hypot(x - px, y - py) > 46 for px, py in placed): break
            y += 30
        placed.append((x, y)); r = 22
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255), outline=RED, width=3)
        w = d.textlength(code, font=F(fs)); d.text((x - w / 2, y - fs / 2 - 3), code, fill=RED, font=F(fs))
def callout(d, p, tx, ty, lines, fs=38, right=True):
    f = F(fs); w = max(d.textlength(t, font=f) for t in lines); h = (fs + 8) * len(lines)
    x0 = tx if right else tx - w; ex = x0 + w + 14 if right else x0 - 14
    d.line((p[0], p[1], ex, ty + h / 2), fill=RED, width=3); d.ellipse((p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7), fill=RED)
    for i, t in enumerate(lines): d.text((x0, ty + i * (fs + 8)), t, fill=INK if i else RED, font=f)
for key, sp in S.items():
    if not os.path.exists(f'out/{key}_meta.json'): print('skip', key); continue
    meta = json.load(open(f'out/{key}_meta.json')); dims, labels = meta['dims'], meta['labels']; pants = 'pants' in key
    for v in ('front', 'back', 'left', 'q_front', 'q_back'): save(load(f'{key}_{v}'), f'{key}_{v}')
    for src, dst in (('front', 'measure'), ('left', 'measure_side') if pants else ('back', 'measure_back')):
        im = load(f'{key}_{src}'); d = ImageDraw.Draw(im); bs = [dimline(d, c, a, b) for c, a, b in dims.get(f'{key}_{src}', [])]; badges(d, bs); save(im, f'{key}_{dst}')
    n = key + '_sizes'; im = load(n); d = ImageDraw.Draw(im)
    for t, x in labels[n]: ctext(d, x, 14, t, 46)
    save(im, n)
    if pants:
        save(load(key + '_waist_back'), key + '_waist_back')
        if os.path.exists('out/waist_meta.json'): labels.update(json.load(open('out/waist_meta.json')))
        for n, fs in ((key + '_waist_states', 46), (key + '_shorten', 46)):
            src = n.replace('_waist_states', '_waistd'); im = load(src); d = ImageDraw.Draw(im)
            for t, x in labels[src]: ctext(d, x, 14, t, fs, bg=(255, 255, 255))
            save(im, n)
        hm = json.load(open('out/hem_meta.json'))[key + '_hemd']; n = key + '_hem3d'; im = load(key + '_hemd'); d = ImageDraw.Draw(im); W = im.width
        o, f = hm['open'], hm['fold']
        ctext(d, o['top'][0], 20, 'A · FULL LENGTH 全长', 50, bg=(255, 255, 255)); ctext(d, f['top'][0], 20, 'B · BUTTONED UP 内扣缩短 -6 cm', 50, bg=(255, 255, 255))
        lb = min(o['btn1'], o['btn-1'], key=lambda p: p[0]); ll = min(o['loop1'], o['loop-1'], key=lambda p: p[0])
        callout(d, lb, 30, lb[1] - 260, ['INSIDE BUTTON 内侧纽扣 ×2', 'on inseam + outseam', '内缝、外缝各1粒', '12 cm above hem 距脚口12cm'], right=True)
        callout(d, ll, 30, ll[1] + 30, ['LOOP 扣袢 ×2', 'at hem edge, same seams', '脚口边 · 同缝位'], right=True)
        rb = max(f['btn1'], f['btn-1'], key=lambda p: p[0])
        callout(d, rb, W - 30, rb[1] - 330, ['LOOP ON BUTTON 袢扣上纽扣', 'hem lifted 6 cm INSIDE', '裤脚向内上折 6 cm'], right=False)
        callout(d, f['turn'], W - 30, f['turn'][1] + 190, ['TURN-UP INSIDE 内折部分', 'invisible from outside', '外观无痕 · 不缝线'], right=False)
        ctext(d, W / 2, im.height - 62, 'Front half of leg shown transparent 前半裤腿透明显示 — inside view 内部视图', 36)
        save(im, n)
if os.path.exists('out/cmp_meta.json'):
    cm = json.load(open('out/cmp_meta.json'))
    for n, labs in cm['labels'].items():
        im = load(n); d = ImageDraw.Draw(im)
        for t, x in labs: ctext(d, x, 14, t, 54)
        save(im, n)
print('post ok')
