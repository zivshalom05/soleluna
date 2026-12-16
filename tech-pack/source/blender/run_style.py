import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blg import *
key = sys.argv[-1]; sp = ST[key]; out = 'out'; os.makedirs(out, exist_ok=True); os.makedirs('glb', exist_ok=True)
SAMPLES = int(os.environ.get('SAMPLES', 40)); shirt = sp['kind'] == 'shirt'
reset(); rig, cam = studio(SAMPLES); G = {}
for z in sp['sizes']:
    ob, extra, cl, m, S = build(key, z); G[z] = dict(ob=ob, all=[ob] + extra, cl=cl, m=m, S=S)
    for g in G.values(): show(g['all'], False)
    export_glb(f"glb/{sp['style']}_{z}.glb", G[z]['all'])
base = G[sp['base']]; show(base['all'], True); cl, m, S = base['cl'], base['m'], base['S']
for v in ('front', 'back', 'left', 'q_front', 'q_back'): shot(f'{out}/{key}_{v}.png', rig, cam, base['all'], v)
P = lambda p: cl.ob.data.vertices[cl.idx(p)].co.copy()
code = {p[1]: p[0] for p in sp['poms']}; dims = {}
def dim(img, k, a, b):
    if k in code: dims.setdefault(img, []).append([code[k], project(img, P(a)), project(img, P(b))])
if shirt:
    K, D, shY, wY, I2 = S['K'], S['D'], S['shY'], S['wY'], S['I2']; A, cz = S['secA'], S['czAt']
    side = lambda s, y: S['deform']((s * A(y), y, cz(y)))
    f = key + '_front'
    dim(f, 'chest', side(-1, D - 1), side(1, D - 1)); dim(f, 'waist', side(-1, wY), side(1, wY)); dim(f, 'hem', side(-1, 0.6), side(1, 0.6))
    dim(f, 'side', side(1, 0.6), side(1, D)); dim(f, 'shoulder', (-(I2 - 0.6), shY, cz(shY)), (I2 - 0.6, shY, cz(shY)))
    cf = lambda y: S['deform']((0, y, cz(y) + S['secB'](y)))
    dim(f, 'frontLen', cf(0.6), cf(K))
    L, capH, cuffH = S['L'], S['capH'], S['cuffH']
    def sl(t, k):
        c, d, nUp, a, b = S['sleeve_c'](t, -1); return tuple(c + nUp * a * k)
    dim(f, 'sleeveOut', (-(I2 - 0.6), shY, cz(shY)), sl(L, 1)); dim(f, 'sleeveIn', sl(capH + 3, -1), sl(L, -1))
    dim(f, 'bicep', sl(capH + 2, 1), sl(capH + 2, -1)); dim(f, 'cuff', sl(L - cuffH / 2, 1), sl(L - cuffH / 2, -1))
    cb = lambda y: S['deform']((0, y, cz(y) - S['secB'](y)))
    dim(key + '_back', 'cb', cb(0.6), cb(K))
else:
    top, yc, hipY, kneeY = S['top'], S['yc'], S['hipY'], S['kneeY']; tA, tB, tZ = S['tA'], S['tB'], S['tZ']
    lg = lambda s, y, k: (s * (S['legX'](y) + k * axes(S['legC'](y), S['legR'](y))[0]), y, 0.0)
    f = key + '_front'; crotch = (0.0, yc + 2.5, 0.0)
    dim(f, 'waist', (-tA(top), top - 0.5, tZ(top)), (tA(top), top - 0.5, tZ(top))); dim(f, 'hip', (-tA(hipY), hipY, tZ(hipY)), (tA(hipY), hipY, tZ(hipY)))
    dim(f, 'frontRise', (0, top, tZ(top) + tB(top)), crotch); dim(f, 'outseam', (-tA(top), top, tZ(top)), lg(-1, 0.3, 1)); dim(f, 'inseam', crotch, lg(-1, 0.3, -1))
    dim(f, 'thigh', lg(1, yc - 2.5, -1), lg(1, yc - 2.5, 1)); dim(f, 'knee', lg(1, kneeY, -1), lg(1, kneeY, 1)); dim(f, 'leg', lg(1, 0.6, -1), lg(1, 0.6, 1))
    l = key + '_left'
    dim(l, 'frontRise', (0, top, tZ(top) + tB(top)), crotch); dim(l, 'backRise', (0, top, tZ(top) - tB(top)), crotch)
    shot(f'{out}/{key}_waist_back.png', rig, cam, base['all'], 'back_hi', 1400, 800, center=Vector((0, 0, (top - 9) * 0.01)), span=0.34)
# size line-up
labels = {}
step = (1.15 if sp['gender'] == 'M' else 0.95) if shirt else 0.62; zs = sp['sizes']
for i, z in enumerate(zs): G[z]['ob'].location.x = (i - (len(zs) - 1) / 2) * step; show(G[z]['all'], True)
allo = [o for z in zs for o in G[z]['all']]
shot(f'{out}/{key}_sizes.png', rig, cam, allo, 'front', 2400, 900, pad=1.3)
labels[key + '_sizes'] = [[z + (' ★' if z == sp['base'] else ''), project(key + '_sizes', G[z]['ob'].location + Vector((0, 0, 0)))[0]] for z in zs]
if not shirt:
    # waistband: relaxed (gathered) vs stretched
    for g in G.values(): show(g['all'], False)
    base['ob'].location.x = -0.3; show(base['all'], True)
    ob3, ex3, cl3, m3, S3 = build_pants(key, sp['base'], mo=dict(waist=m['waistStr'], flat=1), tag='_stretched'); ob3.location.x = 0.3
    n = key + '_waist_states'; shot(f'{out}/{n}.png', rig, cam, base['all'] + [ob3] + ex3, 'back_hi', 1700, 800, center=Vector((0, 0, (top - 10) * 0.01)), span=0.42)
    labels[n] = [[f"RELAXED 放松 — waist {m['waist']:g}", project(n, (-0.3, 0, top * 0.01))[0]], [f"STRETCHED 拉开 — waist {m['waistStr']:g}", project(n, (0.3, 0, top * 0.01))[0]]]
    show([ob3] + ex3, False); show(base['all'], False)
    hobjs, marks = build_hem_detail(key, sp['base']); n = key + '_hem3d'
    shot(f'{out}/{n}.png', rig, cam, hobjs, 'inside', 1700, 1100, pad=1.7)
    dims[n + '_marks'] = {st: {k: (project(n, v) if isinstance(v, list) else v) for k, v in mk.items()} for st, mk in marks.items()}
    show(hobjs, False)
    for g in G.values(): show(g['all'], False)
    base['ob'].location.x = -0.33; show(base['all'], True)
    ob2, ex2, cl2, m2, S2 = build_pants(key, sp['base'], mo=dict(outseam=m['outseam'] - m['shorten'], inseam=m['inseam'] - m['shorten']), tag='_short')
    ob2.location = (0.33, 0, m['shorten'] * 0.01)
    shot(f'{out}/{key}_shorten.png', rig, cam, base['all'] + [ob2] + ex2, 'front', 1500, 1300, pad=1.2)
    labels[key + '_shorten'] = [['Full length 全长', project(key + '_shorten', (-0.33, 0, 0))[0]], ['Buttoned up 内扣: -6 cm', project(key + '_shorten', (0.33, 0, 0))[0]]]
json.dump(dict(dims=dims, labels=labels), open(f'{out}/{key}_meta.json', 'w'))
print('DONE', key, flush=True)
