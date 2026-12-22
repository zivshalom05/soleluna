import json, math, os, sys
from PIL import Image, ImageDraw, ImageFont
BG = (244, 245, 248); INK = (27, 34, 51); RED = (196, 30, 44); SRC = 'bag/out'; DST = sys.argv[1]; os.makedirs(DST, exist_ok=True)
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', n)
M = json.load(open(f'{SRC}/bag_meta.json')); X = json.load(open(f'{SRC}/xray_meta.json'))
HS, SX, SW, ARC, HEM, G = 43.0, 7.0, 2.5, 25.5, 3.0, 10.0
def load(n, crop=True, pad=40):
    i = Image.open(f'{SRC}/{n}.png').convert('RGBA'); s = Image.new('RGB', i.size, BG); s.paste(i, (0, 0), i); bb = i.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
    box = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(i.width, bb[2] + pad), min(i.height, bb[3] + pad)) if crop else (0, 0, i.width, i.height)
    return s, box
def save(im, n, box=None): (im.crop(box) if box else im).save(f'{DST}/{n}.jpg', quality=90)
def dim(d, a, b, w=6):
    ax, ay = a; bx, by = b; L = math.hypot(bx - ax, by - ay) or 1; nx, ny = -(by - ay) / L, (bx - ax) / L
    d.line((ax, ay, bx, by), fill=RED, width=w)
    for x, y in (a, b): d.line((x - nx * 12, y - ny * 12, x + nx * 12, y + ny * 12), fill=RED, width=w)
def badge(d, x, y, code, fs=44, r=33):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255), outline=RED, width=4); w = d.textlength(code, font=F(fs)); d.text((x - w / 2, y - fs / 2 - 5), code, fill=RED, font=F(fs))
CO = []
def callout(d, p, tx, ty, lines, fs=30, right=True, box=True):
    f = F(fs); w = max(d.textlength(t, font=f) for t in lines); h = (fs + 8) * len(lines); x0 = tx if right else tx - w
    CO.append((p, (x0 - 12, ty - 6, x0 + w + 12, ty + h + 4), lines, fs))
def flush(d):
    for p, r, lines, fs in CO:
        q = (min(max(p[0], r[0]), r[2]), min(max(p[1], r[1]), r[3])); d.line((p[0], p[1], q[0], q[1]), fill=RED, width=4); d.ellipse((p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9), fill=RED)
    for p, r, lines, fs in CO:
        d.rounded_rectangle(r, 8, fill=(255, 255, 255), outline=(214, 217, 224), width=2)
        for i, t in enumerate(lines): d.text((r[0] + 12, r[1] + 6 + i * (fs + 8)), t, fill=INK if i else RED, font=F(fs))
    CO.clear()
# ---- plain views
for v in ('front', 'back', 'left', 'q_front', 'q_back', 'top_in', 'xray', 'xray_top'):
    im, box = load('bag_' + v); save(im, 'bag_' + v, box)
# ---- measurement, front
im, box = load('bag_front', False); d = ImageDraw.Draw(im); D = {c: (a, b) for c, a, b in M['dims']['bag_front']}; D0 = D
aT = M['ax'][str(HS)][0]; s = (D['A'][1][0] - D['A'][0][0]) / (2 * aT); cx = (D['A'][0][0] + D['A'][1][0]) / 2; y0 = D['B'][0][1]
px = lambda x, y: (cx + x * s, y0 - y * s)
for c in 'ABDEHPQ': dim(d, D[c][0], D[c][1])
mid = lambda c: ((D[c][0][0] + D[c][1][0]) / 2, (D[c][0][1] + D[c][1][1]) / 2)
badge(d, mid('A')[0] + 150, mid('A')[1], 'A'); badge(d, *mid('B'), 'B'); badge(d, mid('D')[0], mid('D')[1] - 60, 'D'); badge(d, mid('E')[0] + 62, mid('E')[1] + 2, 'E'); badge(d, *mid('H'), 'H'); badge(d, *mid('P'), 'P'); badge(d, *mid('Q'), 'Q')
xf = SX * math.sqrt(1 - (9 / ARC) ** 2); a, b = px(xf - SW / 2, HS + 9), px(xf + SW / 2, HS + 9); dim(d, a, b, 4); badge(d, b[0] + 56, b[1], 'F')
t = 2.2; k = px(SX * math.cos(t), HS + ARC * math.sin(t)); badge(d, k[0] - 70, k[1] - 30, 'K'); pts = [px(SX * math.cos(math.pi * i / 60) * 1.33, HS + ARC * math.sin(math.pi * i / 60) * 1.085) for i in range(3, 58)]
d.line(pts, fill=RED, width=5)
for p, q in ((pts[0], pts[1]), (pts[-1], pts[-2])): L = math.hypot(q[0] - p[0], q[1] - p[1]); nx, ny = -(q[1] - p[1]) / L, (q[0] - p[0]) / L; d.line((p[0] - nx * 12, p[1] - ny * 12, p[0] + nx * 12, p[1] + ny * 12), fill=RED, width=4)
xs = [p[0] for v in D.values() for p in v] + [p[0] for p in pts]; ys = [p[1] for v in D.values() for p in v] + [p[1] for p in pts]
save(im, 'bag_measure', (max(0, min(xs) - 90), max(0, min(ys) - 70), min(im.width, max(xs) + 90), min(im.height, max(ys) + 70)))
# ---- measurement, side
im, box = load('bag_left', False); d = ImageDraw.Draw(im); D = {c: (a, b) for c, a, b in M['dims']['bag_left']}
for c in 'CGB': dim(d, D[c][0], D[c][1]); badge(d, (D[c][0][0] + D[c][1][0]) / 2, (D[c][0][1] + D[c][1][1]) / 2, c)
xs = [p[0] for v in D.values() for p in v]; ys = [p[1] for v in D.values() for p in v]; sx = abs(D['C'][1][0] - D['C'][0][0]) / G; zc = (D['C'][0][0] + D['C'][1][0]) / 2; yb = D['B'][0][1]
save(im, 'bag_measure_side', (max(0, min(xs) - 150), max(0, box[1] - 10), min(im.width, max(xs) + 150), min(im.height, max(ys) + 60)))
# ---- side with seam callouts
im, box = load('bag_left', False); d = ImageDraw.Draw(im); sy = abs(D['B'][1][1] - D['B'][0][1]) / HS; pz = lambda z, y: (zc + z * sx * (1 if D['C'][1][0] > D['C'][0][0] else -1), yb - y * sy)
callout(d, pz(0, 27), zc + 170, pz(0, 33)[1], ['Side seam =', 'French seam', '侧缝：来去缝'], 40)
callout(d, pz(2.5, 0.1), zc + 170, pz(0, 9)[1], ['Boxed corner', 'seam 10 cm', '方底角缝'], 40)
callout(d, pz(0, HS - 1.5), zc - 170, pz(0, HS - 3)[1], ['Top hem 3 cm', '袋口折边'], 40, right=False)
callout(d, pz(-2.0, 15), zc - 170, pz(0, 21)[1], ['Same fabric', 'as garments', '与服装同面料'], 40, right=False)
flush(d); save(im, 'bag_left_c', (int(zc - 590), max(0, int(pz(0, HS + 3)[1])), int(zc + 590), min(im.height, int(yb + 60))))
im, box = load('bag_bottom'); save(im, 'bag_bottom_c', box)
# ---- outside detail callouts
im, box = load('bag_detail', False); d = ImageDraw.Draw(im); t = M['detail']
callout(d, t['strap'], 1010, 40, ['Handle 2.5 cm · 4-ply', '提手 2.5cm 四层', 'edge-stitch 0.2 cm'], 42)
callout(d, t['box'], 1040, 300, ['BOX-X 2 × 2 cm', '方框交叉线'], 42)
callout(d, t['edge'], 40, 150, ['Top edge = fold', '袋口 = 折边'], 42)
callout(d, t['row1'], 40, 700, ['Row 1: 0.3 cm from edge', '第一道线：距袋口 0.3cm'], 42)
callout(d, t['row2'], 480, 900, ['Row 2: 2.7 cm — holds the 3 cm hem', '第二道线：2.7cm 固定折边'], 42)
flush(d); save(im, 'bag_detail_c')
# ---- inside detail callouts
im, box = load('bag_inside', False); d = ImageDraw.Draw(im); t = X['inside']; vx = ((t['boxx'][0] - t['hem'][0]) / 9.0, (t['boxx'][1] - t['hem'][1]) / 9.0); end2 = (t['end'][0] - 14 * vx[0], t['end'][1] - 14 * vx[1])
callout(d, t['hem'], 40, 50, ['Hem 3 cm, folded', 'to the INSIDE', '折边向内折 3cm'], 42)
callout(d, t['strap'], 520, 30, ['Handle folded UP', 'over the hem', '提手向上翻折盖住折边'], 42)
callout(d, t['boxx'], 900, 700, ['BOX-X through handle', '+ hem + body', '方框交叉线，穿过三层'], 42)
callout(d, t['free'], 470, 620, ['Hem edge turned', 'under 1 cm', '折边毛边内折 1cm'], 42)
callout(d, end2, 40, 800, ['Handle end tucked 3 cm', 'UNDER the hem (hidden)', '提手端塞入折边内 3cm'], 42)
callout(d, (1330, 905), 760, 990, ['Inside — no lining 无里布'], 42)
flush(d); save(im, 'bag_detail_in_c')
im, box = load('bag_xray_front'); save(im, 'bag_xray_front', box)
# ---- logo artwork on bone
for n, src in (('logo_front', 'bag/logo/logo_B_lockup.png'), ('logo_back', 'bag/logo/logo_B_monogram.png')):
    i = Image.open(src).convert('RGBA'); p = 60; s = Image.new('RGB', (i.width + 2 * p, i.height + 2 * p), (234, 224, 206)); s.paste(i, (p, p), i); s.save(f'{DST}/{n}.jpg', quality=92)
print('post ok')
