import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blg import *
out = {}
for key in ('wpants', 'mpants'):
    reset(); rig, cam = studio(64); sp = json.load(open('specs.json'))['STYLES'][key]; R = Vector((0.958, 0.287, 0)) * 0.34
    ob, ex, cl, m, S = build_pants(key, sp['base']); top = S['top']; ob.location = R
    ob3, ex3, cl3, m3, S3 = build_pants(key, sp['base'], mo=dict(waist=m['waistStr'], flat=1), tag='_stretched'); ob3.location = -R
    n = key + '_waistd'; shot(f'out/{n}.png', rig, cam, [ob, ob3] + ex + ex3, 'back_hi', 1900, 800, center=Vector((0, 0, (top - 9) * 0.01)), span=0.52)
    out[n] = [[f"RELAXED 放松 — waist 腰围 {m['waist']:g} cm", project(n, R + Vector((0, 0, top * 0.01)))[0]], [f"STRETCHED 拉开 — waist 腰围 {m['waistStr']:g} cm", project(n, -R + Vector((0, 0, top * 0.01)))[0]]]
json.dump(out, open('out/waist_meta.json', 'w'))
