import json, glob, os
from PIL import Image, ImageDraw, ImageFont
S = json.load(open('specs.json'))['STYLES']
meta = json.load(open('out2/meta.json'))
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', n)
os.makedirs('img', exist_ok=True)
for f in glob.glob('out2/*.png'):
    n = os.path.basename(f)[:-4]
    if n.startswith('c') and n[1:].isdigit(): continue
    im = Image.open(f).convert('RGB')
    if n in meta:
        d = ImageDraw.Draw(im); key = n.rsplit('_', 1)[0]
        if n.endswith('_sizes'):
            sp = S[key]; labels = [z + (' ★' if z == sp['base'] else '') for z in sp['sizes']]; fs = 44
        elif n.endswith('_shorten'):
            labels = ['Full length 全长', 'Buttoned up 内扣: -6 cm']; fs = 50
        else:
            sz = 'L' if 'pants' in n else 'M'
            labels = [f"WOMEN 女装 · size {sz}", f"MEN 男装 · size {sz}"]; fs = 62
        for x, t in zip(meta[n], labels):
            w = d.textlength(t, font=F(fs)); d.text((x * im.width - w / 2, 12), t, fill=(27, 34, 51), font=F(fs))
    im.save(f'img/{n}.jpg', quality=88)
print('img ok')
