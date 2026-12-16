import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blg import *
out = 'out'; os.makedirs(out, exist_ok=True); labels = {}
for k, a, b, size, step in (('cmp_pants', 'wpants', 'mpants', 'L', 0.8), ('cmp_shirt', 'wshirt', 'mshirt', 'M', 1.3)):
    reset(); rig, cam = studio(int(os.environ.get('SAMPLES', 40)))
    A = build(a, size); Bm = build(b, size)
    A[0].location.x = -step / 2; Bm[0].location.x = step / 2
    if k == 'cmp_pants': Bm[0].location.z = (A[3]['outseam'] - Bm[3]['outseam']) * 0.01
    else: Bm[0].location.z = (A[3]['cb'] - Bm[3]['cb']) * 0.01
    objs = [A[0]] + A[1] + [Bm[0]] + Bm[1]
    for v in ('front', 'back'):
        n = f'{k}_{v}'; shot(f'{out}/{n}.png', rig, cam, objs, v, 1700, 1300, pad=1.18)
        sg = 1 if v == 'front' else -1
        labels[n] = [[f'WOMEN 女装 · size {size}', project(n, (-step / 2, 0, 0))[0]], [f'MEN 男装 · size {size}', project(n, (step / 2, 0, 0))[0]]]
json.dump(dict(dims={}, labels=labels), open(f'{out}/cmp_meta.json', 'w')); print('DONE cmp', flush=True)
