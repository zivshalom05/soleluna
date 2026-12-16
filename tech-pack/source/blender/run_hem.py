import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blg import *
out = {}
for key in ('wpants', 'mpants'):
    reset(); rig, cam = studio(64); sp = json.load(open('specs.json'))['STYLES'][key]
    hobjs, marks = build_hem_detail(key, sp['base']); n = key + '_hemd'
    shot(f'out/{n}.png', rig, cam, hobjs, 'inside', 2300, 1100, pad=1.7)
    out[n] = {st: {k: (project(n, v) if isinstance(v, list) else v) for k, v in mk.items()} for st, mk in marks.items()}
json.dump(out, open('out/hem_meta.json', 'w'))
