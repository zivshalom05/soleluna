import sys, os, json, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); LOGO = sys.argv[-1]
W, HF, G = 42.0, 48.0, 10.0; HS = HF - G / 2; PER = 2 * W
# ---------- print artwork (front: primary logo 24 cm wide; back: horizontal logo 13 cm wide) ----------
PPC = 40; tex = Image.new('RGBA', (int(PER * PPC), int(HS * PPC)), (0, 0, 0, 0)); PR = {}
def place(fn, wcm, sc, yc, key):
    im = Image.open(os.path.join(LOGO, fn)).convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox())
    w = int(wcm * PPC); h = int(w * im.height / im.width); im = im.resize((w, h), Image.LANCZOS)
    tex.alpha_composite(im, (int(sc * PPC - w / 2), int((HS - yc) * PPC - h / 2))); PR[key] = dict(w=wcm, h=h / PPC, yc=yc)
place('logo_B_lockup.png', 22, W / 2, 22.75, 'front'); place('logo_B_monogram.png', 7, W * 1.5, 9.0, 'back')
tex.save(HERE + '/bag/print.png')
json.dump(PR, open(HERE + '/bag/print.json', 'w')); print(PR)
