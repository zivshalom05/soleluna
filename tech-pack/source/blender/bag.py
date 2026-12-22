import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blg import *
from mathutils import noise
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/bag/out'; LOGO = sys.argv[-1]
W, HF, G = 42.0, 48.0, 10.0; HS = HF - G / 2; HEM = 3.0; SW = 2.5; SX = 7.0; ARC = 25.5; PER = 2 * W
XR = 'xray' in sys.argv; TOPB = 0.5 if XR else 1.7
N = 336; DY = 0.5; COL = (0.80, 0.73, 0.60); TH = (0.55, 0.47, 0.36)
sm = lambda t: (lambda u: u * u * (3 - 2 * u))(max(0.0, min(1.0, t)))
PR = json.load(open(HERE + '/bag/print.json'))
# ---------- body ----------
def ring(y):
    n = 10 - 7.8 * sm(y / 24); b = G / 2 - TOPB * sm(y / HS)
    def poly(a, M=720):
        pts = []
        for k in range(M + 1):
            t = math.pi - TAU * k / M; c, s = math.cos(t), math.sin(t)
            pts.append((a * math.copysign(abs(c) ** (2 / n), c), b * math.copysign(abs(s) ** (2 / n), s)))
        return pts
    def per(a):
        p = poly(a); return sum(math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]) for i in range(len(p) - 1))
    lo, hi = 8.0, 21.0
    for _ in range(30):
        mid = (lo + hi) / 2
        if per(mid) < PER: lo = mid
        else: hi = mid
    p = poly(lo); cum = [0.0]
    for i in range(len(p) - 1): cum.append(cum[-1] + math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]))
    out = []; j = 0
    for k in range(N):
        s = cum[-1] * k / N
        while cum[j + 1] < s: j += 1
        f = (s - cum[j]) / (cum[j + 1] - cum[j] or 1); out.append((p[j][0] + f * (p[j + 1][0] - p[j][0]), p[j][1] + f * (p[j + 1][1] - p[j][1])))
    return out, lo, b
YS = [i * DY for i in range(int(HS / DY) + 1)]; RAW = [ring(y) for y in YS]; AX = {y: (r[1], r[2]) for y, r in zip(YS, RAW)}
def nrm(r, k):
    a, b = r[(k - 1) % N], r[(k + 1) % N]; tx, tz = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, tz) or 1; return (-tz / L, tx / L) if True else None
RINGS = []; NRM = []
for y, (r, a, b) in zip(YS, RAW):
    row = []; nr = []
    for k in range(N):
        nx, nz = nrm(r, k)
        if nx * r[k][0] + nz * r[k][1] < 0: nx, nz = -nx, -nz
        fade = sm(y / 4) * (1 - 0.75 * sm((y - (HS - HEM - 1)) / 3))
        d = fade * (0.55 * noise.noise(Vector((r[k][0] * 0.07, y * 0.06, r[k][1] * 0.2 + 3))) + 0.22 * noise.noise(Vector((r[k][0] * 0.2, y * 0.17, r[k][1] * 0.4 + 9))))
        row.append((r[k][0] + nx * d, y, r[k][1] + nz * d)); nr.append((nx, 0, nz))
    RINGS.append(row); NRM.append(nr)
def P(k, yi, off=0.0):
    p = RINGS[yi][k % N]; n = NRM[yi][k % N]; return (p[0] + n[0] * off, p[1], p[2] + n[2] * off)
def surf(x, y, front=True, off=0.0):
    yi = min(len(YS) - 1, max(0, int(round(y / DY)))); ks = range(0, N // 2 + 1) if front else range(N // 2, N + 1)
    k = min(ks, key=lambda k: abs(RINGS[yi][k % N][0] - x)); p = P(k, yi, off); return (x, y, p[2])
def build_body():
    verts = []; uvc = []; uvp = []
    bot = [0.0, 0.35, 0.7, 0.93]
    for f in bot:
        for k in range(N):
            p = RINGS[0][k]; verts.append(B((p[0] * (0.94 + 0.06 * f), 0.0 + 0.25 * (1 - f), p[2] * f))); uvc.append((k * PER / N, -(1 - f) * 8)); uvp.append((k / N, -(1 - f) * 0.2))
    for yi, y in enumerate(YS):
        for k in range(N):
            p = RINGS[yi][k]; yy = y + (0.3 if yi == 0 else 0); verts.append(B((p[0], yy if yi == 0 else y, p[2]))); uvc.append((k * PER / N, y)); uvp.append((k / N, y / HS))
    R = len(bot) + len(YS); faces = []; fm = []
    for i in range(R - 1):
        for k in range(N):
            k2 = (k + 1) % N; faces.append((i * N + k, i * N + k2, (i + 1) * N + k2, (i + 1) * N + k)); fm.append(1 if (k < N // 2 and i >= len(bot)) else 0)
    me = bpy.data.meshes.new('bag'); me.from_pydata(verts, [], faces); me.update()
    u1 = me.uv_layers.new(name='UVMap'); u2 = me.uv_layers.new(name='print')
    for pi, poly in enumerate(me.polygons):
        poly.use_smooth = True; poly.material_index = fm[pi]; ks = [v % N for v in poly.vertices]; wrap = max(ks) - min(ks) > N // 2
        for li in poly.loop_indices:
            v = me.loops[li].vertex_index; a = list(uvc[v]); b = list(uvp[v])
            if wrap and v % N == 0: a[0] = PER; b[0] = 1.0
            u1.data[li].uv = a; u2.data[li].uv = b
    ob = bpy.data.objects.new('SL-PK-TB01_body', me); bpy.context.scene.collection.objects.link(ob)
    so = ob.modifiers.new('solid', 'SOLIDIFY'); so.thickness = 0.0012; so.offset = -1; ss = ob.modifiers.new('subd', 'SUBSURF'); ss.levels = 1; ss.render_levels = 1
    return ob
def print_mat(name):
    m = fabric_mat(name, COL); nt = m.node_tree; bs = nt.nodes.get('Principled BSDF'); src = bs.inputs['Base Color'].links[0].from_socket
    uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'print'; im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(HERE + '/bag/print.png'); im.extension = 'CLIP'
    mx = nt.nodes.new('ShaderNodeMixRGB'); nt.links.new(uv.outputs['UV'], im.inputs['Vector']); nt.links.new(im.outputs['Alpha'], mx.inputs['Fac']); nt.links.new(src, mx.inputs['Color1']); nt.links.new(im.outputs['Color'], mx.inputs['Color2'])
    nt.links.new(mx.outputs[0], bs.inputs['Base Color']); return m
def ribbon(name, path, mat, width, thick=0.003, uvs=1.0):
    verts = []; faces = []; uv = []; acc = 0.0
    for i, (p, wdir) in enumerate(path):
        if i: acc += (Vector(p) - Vector(path[i - 1][0])).length
        for sg in (-1, 1): verts.append(B(tuple(p[j] + wdir[j] * sg * width / 2 for j in range(3))))
        uv.append(acc)
    for i in range(len(path) - 1): faces.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update(); ul = me.uv_layers.new(name='UVMap')
    for poly in me.polygons:
        poly.use_smooth = True
        for li in poly.loop_indices:
            v = me.loops[li].vertex_index; ul.data[li].uv = ((v % 2) * width, uv[v // 2])
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); me.materials.append(mat)
    so = ob.modifiers.new('s', 'SOLIDIFY'); so.thickness = thick; so.offset = 0; es = ob.modifiers.new('e', 'EDGE_SPLIT'); es.split_angle = math.radians(40); return ob
def handle_path(front):
    sg = 1 if front else -1; z0 = surf(SX, HS - 1.5, front)[2] - sg * 0.42; pts = []
    for i in range(7): pts.append(((-SX, HS - HEM - 0.1 + (HEM + 0.1) * i / 6, z0), (1, 0, 0)))
    for i in range(1, 80):
        t = math.pi - math.pi * i / 80; x, h = SX * math.cos(t), ARC * math.sin(t); tx, ty = -SX * math.sin(t), ARC * math.cos(t); L = math.hypot(tx, ty)
        pts.append(((x, HS + h, z0 + sg * (0.10 * h + 0.9 * math.sin(math.pi * i / 80) ** 2)), (-ty / L, tx / L, 0)))
    for i in range(7): pts.append(((SX, HS - (HEM + 0.1) * i / 6, z0), (-1, 0, 0)))
    return pts
def build(xray=False):
    fab = print_mat('bag_fabric'); thr = plain_mat('thread', TH, 0.7); objs = []
    body = build_body(); body.data.materials.append(fab); body.data.materials.append(ghost_mat('ghost', COL, 0.045) if xray else fab); objs.append(body)
    plain = fabric_mat('bag_plain', COL)
    # top hem turned inside (3 cm) – visible from inside
    def hoff(k, yi):
        x = abs(RINGS[yi][k % N][0]); dx = abs(x - SX); return -0.22
    yi0 = int((HS - HEM) / DY); n = N // 2 + 1
    for nm, k0 in (('F', 0), ('B', N // 2)):
        rows = [[P((k0 + j) % N, yi, hoff(k0 + j, yi)) for j in range(n)] for yi in range(yi0, len(YS))]
        verts = [B(p) for r in rows for p in r]; faces = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(rows) - 1) for j in range(n - 1)]
        me = bpy.data.meshes.new('hem'); me.from_pydata(verts, [], faces); me.update(); ul = me.uv_layers.new(name='UVMap')
        for poly in me.polygons:
            poly.use_smooth = True
            for li in poly.loop_indices:
                v = me.loops[li].vertex_index; ul.data[li].uv = ((k0 + v % n) * PER / N, (v // n) * DY)
        hem = bpy.data.objects.new('SL-PK-TB01_hem_' + nm, me); bpy.context.scene.collection.objects.link(hem); me.materials.append(plain); so = hem.modifiers.new('s', 'SOLIDIFY'); so.thickness = 0.001; objs.append(hem)
        il = []
        for y in (HS - HEM + 0.25, HS - 0.3):
            yi = int(round(y / DY)); il.append(([B(P((k0 + j) % N, yi, hoff(k0 + j, yi) - 0.09)) for j in range(n)], False))
        objs.append(add_curves('SL-PK-TB01_stitch_in_' + nm, il, thr, radius=0.00045))
    # stitches: 2 rows on hem, side seams, boxed corners, bottom fold
    lines = []
    for y in (HS - HEM + 0.25, HS - 0.3):
        yi = int(round(y / DY)); lines.append(([B(P(k, yi, 0.07)) for k in range(N)], True))
    for k0 in (0, N // 2): lines.append(([B(P(k0, yi, 0.07)) for yi in range(0, len(YS))], False))
    objs.append(add_curves('SL-PK-TB01_stitch', lines, thr, radius=0.00045))
    cs = []
    for k0 in (0, N // 2): cs.append(([B(P(k0 + d, 0, 0.05)) + Vector((0, 0, 0.003)) for d in range(-19, 20)], False))
    objs.append(add_curves('SL-PK-TB01_cornerseam', cs, thr, radius=0.0007))
    # handles + edge stitching + box-X
    bx = []
    for front in (True, False):
        sg = 1 if front else -1; path = handle_path(front); nm = 'F' if front else 'B'; hl = []; objs.append(ribbon('SL-PK-TB01_handle_' + nm, path, plain, SW))
        for e in (-1, 1):
            for face in (-1, 1): hl.append(([B(tuple(p[j] + w[j] * e * (SW / 2 - 0.25) + (0, 0, face * 0.19)[j] for j in range(3))) for p, w in path[6:-6]], False))
        objs.append(add_curves('SL-PK-TB01_handlestitch_' + nm, hl, thr, radius=0.0004))
        for x in (-SX, SX):
            c = lambda dx, y: B(surf(x + dx, y, front, 0.07)); h = SW / 2 - 0.25; y0, y1 = HS - HEM + 0.55, HS - 0.6
            ci = lambda dx, y: B(surf(x + dx, y, front, -0.66)); bi = []
            for a_, b_ in (((-h, y0), (h, y0)), ((h, y0), (h, y1)), ((h, y1), (-h, y1)), ((-h, y1), (-h, y0)), ((-h, y0), (h, y1)), ((h, y0), (-h, y1))): bx.append(([c(*a_), c(*b_)], False)); bi.append(([ci(*a_), ci(*b_)], False))
            objs.append(add_curves('SL-PK-TB01_boxX_in_%s%s_%s' % ('L' if x < 0 else 'R', '', nm), bi, thr, radius=0.00055))
    objs.append(add_curves('SL-PK-TB01_boxX', bx, thr, radius=0.00055))
    return objs
def garments():
    objs = []
    for name, z0, d, w, h, col, pin in (('folded_shirt', 0.25, 2.9, 26.0, 34.0, (0.48, 0.62, 0.80), False), ('folded_trousers', -3.3, 3.4, 28.0, 38.0, (0.03, 0.045, 0.10), False)):
        mat = fabric_mat(name, col, pin); nl = 3
        for i in range(nl):
            bm = bmesh.new(); bm.loops.layers.uv.new('UVMap'); bmesh.ops.create_cube(bm, size=1.0, calc_uvs=True); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
            if me.uv_layers:
                for l in me.uv_layers[0].data: l.uv = (l.uv[0] * 4 * w, l.uv[1] * 3 * h)
            ob = bpy.data.objects.new('%s_%d' % (name, i), me); bpy.context.scene.collection.objects.link(ob); t = d / nl
            ob.scale = ((w - 0.5 * (i % 2)) * 0.01, (t - 0.12) * 0.01, (h - 0.6 * ((i + 1) % 2)) * 0.01); ob.location = B((0.3 * (i - 1), 0.9 + h / 2, z0 + t * (i + 0.5)))
            bpy.context.view_layer.update(); bv = ob.modifiers.new('b', 'BEVEL'); bv.width = 0.0045; bv.segments = 5; me.materials.append(mat)
            for p in me.polygons: p.use_smooth = True
            objs.append(ob)
    return objs
if __name__ == '__main__':
    mode = sys.argv[-2]; DIRS.update(top_in=(0.25, -0.75, 1.0), bottom=(0.35, -0.6, -1.0), detail=(0.45, -1, 0.4), inside_v=(0.42, -1, 0.5))
    T0 = time.time(); reset(); rig, cam = studio(int(os.environ.get('SPP', 64))); objs = build(xray=(mode == 'xray')); print('BUILD %.1fs' % (time.time() - T0), flush=True); meta = dict(dims={}, pr=PR, ax={str(k): v for k, v in AX.items()})
    if mode == 'xray':
        xv = os.environ.get('XV', 'inside,xray,xray_front,xray_top').split(','); mp = f'{OUT}/xray_meta.json'; xm = json.load(open(mp)) if os.path.exists(mp) else {}
        if 'inside' in xv:
            hid = [o for o in objs if o.name.endswith('_F') or o.name in ('SL-PK-TB01_stitch', 'SL-PK-TB01_boxX')]
            for o in hid: o.hide_render = True
            n = 'bag_inside'; shot(f'{OUT}/{n}.png', rig, cam, [o for o in objs if o not in hid], 'inside_v', 1500, 1100, center=B((0.5, HS - 2.2, -3.0)), span=0.17)
            bk = lambda x, y, off=-0.6: list(project(n, B(surf(x, y, False, off))))
            xm['inside'] = dict(hem=bk(-1.5, HS - 1.6), end=bk(SX - 0.6, HS - HEM + 0.1, -0.7), boxx=bk(SX + 0.5, HS - 1.6, -0.7), row2=bk(2.5, HS - HEM + 0.25), row1=bk(-4.5, HS - 0.3), free=bk(-3.5, HS - HEM), strap=list(project(n, B((SX, HS + 2.0, surf(SX, HS, False)[2] + 0.25)))), body=bk(0.5, HS - 6.5, -0.1))
            for o in hid: o.hide_render = False
        g = garments()
        if 'xray' in xv: shot(f'{OUT}/bag_xray.png', rig, cam, objs + g, 'q_front', 1300, 1500)
        if 'xray_front' in xv:
            n = 'bag_xray_front'; shot(f'{OUT}/{n}.png', rig, cam, objs + g, 'front', 1200, 1500); xm['x'] = dict(shirt=list(project(n, B((0, 30, 2.1)))), trousers=list(project(n, B((0, 9, -2.0)))))
        if 'xray_top' in xv: shot(f'{OUT}/bag_xray_top.png', rig, cam, objs + g, 'top_in', 1400, 1100, center=B((0, HS, 0)), span=0.8)
        json.dump(xm, open(mp, 'w')); sys.exit()
    views = os.environ.get('VIEWS', 'front,back,left,q_front,q_back,top_in,bottom,detail').split(',')
    for v in [v for v in views if v]:
        n = 'bag_' + v
        if v == 'detail': shot(f'{OUT}/{n}.png', rig, cam, objs, v, 1500, 1100, center=B((3.5, HS - 1.0, 3.0)), span=0.2)
        elif v == 'detail_in': shot(f'{OUT}/{n}.png', rig, cam, objs, v, 1500, 1100, center=B((0, HS - 2.0, 0)), span=0.3)
        elif v == 'bottom':
            l = bpy.data.lights.new('under', 'AREA'); l.size = 2.0; l.energy = 16; lo = bpy.data.objects.new('under', l); bpy.context.scene.collection.objects.link(lo); lo.location = (0.35, -0.6, -1.3); lo.rotation_euler = (Vector((0, 0, 0.1)) - Vector(lo.location)).to_track_quat('-Z', 'Y').to_euler()
            shot(f'{OUT}/{n}.png', rig, cam, objs, v, 1400, 1100, center=B((0, 18, 0)), span=0.65); bpy.data.objects.remove(lo)
        elif v == 'top_in': shot(f'{OUT}/{n}.png', rig, cam, objs, v, 1400, 1100, center=B((0, HS + 4, 0)), span=0.74)
        elif v in ('zz',): shot(f'{OUT}/{n}.png', rig, cam, objs, v, 1400, 1100, center=B((0, 20, 0)) if v == 'bottom' else B((0, 42, 0)), span=0.75 if v == 'bottom' else 0.8)
        else: shot(f'{OUT}/{n}.png', rig, cam, objs, v, 1200, 1500)
    a20 = AX[20.0][0]; aT = AX[HS][0]; a0 = AX[0.0][0]; zf = lambda x, y: surf(x, y, True)[2]; pj = lambda n, p: list(project(n, B(p)))
    if 'front' in views:
        n = 'bag_front'; fr = PR['front']; y_l = fr['yc'] - fr['h'] / 2 - 1.6
        meta['dims'][n] = [['A', pj(n, (-aT, HS + 1.2, 0)), pj(n, (aT, HS + 1.2, 0))], ['B', pj(n, (aT + 2.5, 0, 0)), pj(n, (aT + 2.5, HS, 0))], ['D', pj(n, (0, HS, 0)), pj(n, (0, HS + ARC, 0))],
            ['E', pj(n, (-SX, HS + 5, 0)), pj(n, (SX, HS + 5, 0))], ['H', pj(n, (-a0, -1.5, 0)), pj(n, (a0, -1.5, 0))], ['P', pj(n, (-fr['w'] / 2, y_l, 0)), pj(n, (fr['w'] / 2, y_l, 0))],
            ['Q', pj(n, (-aT - 2.5, fr['yc'] + fr['h'] / 2, 0)), pj(n, (-aT - 2.5, HS, 0))]]
    if 'left' in views:
        n = 'bag_left'; meta['dims'][n] = [['C', pj(n, (0, -1.5, -G / 2)), pj(n, (0, -1.5, G / 2))], ['G', pj(n, (0, HS - HEM, G / 2 + 1)), pj(n, (0, HS, G / 2 + 1))], ['B', pj(n, (0, 0, -G / 2 - 2)), pj(n, (0, HS, -G / 2 - 2))]]
    if 'detail' in views:
        n = 'bag_detail'; meta['detail'] = dict(box=pj(n, surf(SX, HS - 1.6, True)), row1=pj(n, surf(1.5, HS - 0.3, True)), row2=pj(n, surf(0.5, HS - HEM + 0.25, True)), strap=pj(n, (SX, HS + 4.5, zf(SX, HS) + 0.6)), edge=pj(n, surf(-2, HS, True)))
    if 'bottom' in views:
        n = 'bag_bottom'; meta['bottom'] = dict(corner=pj(n, (a0, 0, 0)), fold=pj(n, (0, 0, 0)), side=pj(n, (a0 + 0.3, 12, 0)))
    if 'detail_in' in views:
        n = 'bag_detail_in'; meta['din'] = dict(hem=pj(n, (0, HS - 1.5, zf(0, HS - 1.5) - 0.3)), end=pj(n, (SX, HS - 1.5, zf(SX, HS - 1.5) - 0.5)))
    mp = f'{OUT}/bag_meta.json'
    if os.path.exists(mp):
        old = json.load(open(mp)); old['dims'].update(meta['dims']); meta['dims'] = old['dims']; old.update(meta); meta = old
    json.dump(meta, open(mp, 'w'))
    if mode == 'full': export_glb(HERE + '/bag/SL-PK-TB01_tote_bag.glb', objs)
    print('DONE', {k: v for k, v in AX.items() if k in (0.0, 20.0, HS)})
