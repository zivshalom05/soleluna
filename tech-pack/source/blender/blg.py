import bpy, bmesh, math, json, sys, os, time
import numpy as np
from mathutils import Vector, kdtree, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *
J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'specs.json'))); ST, GR = J['STYLES'], J['g']
OPTS = {
  'wshirt': dict(color=(0.86, 0.83, 0.76), bustDart=True, backDarts=True, buttons=6),
  'mshirt': dict(color=(0.62, 0.71, 0.80), armhole=31, slope=5, capH=13, frontShorter=9, sideLift=6, buttons=7, armAngle=24),
  'wpants': dict(pinstripe=True, color=(0.035, 0.05, 0.11), crease=True, welt=True),
  'mpants': dict(color=(0.60, 0.50, 0.35), welt=True, sidePocket=True, hipDrop=20, kneeDrop=32),
}
def real(gender, size):
    i = SIZE_IDX[size]
    if gender == 'W': k = 1 + 0.045 * i; b = dict(chest=88, waist=70, hip=95, thigh=55, knee=36, calf=35, ankle=22, arm=27, wrist=15.5); dW = 40
    else: k = 1 + 0.045 * (i - 2); b = dict(chest=104, waist=90, hip=103, thigh=60, knee=40, calf=38, ankle=25, arm=33, wrist=17.5); dW = 45
    r = {a: v * k for a, v in b.items()}; r['dW'] = dW; return r
B = lambda p: Vector((p[0] * 0.01, -p[2] * 0.01, p[1] * 0.01))   # garment cm (x, y up, z front) -> blender m

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.unit_settings.scale_length = 1; return sc

def rings_mesh(name, rings, matfn=None, closed_caps=False, cap_mat=0, uvstep=0.9, flip=False):
    n = len(rings[0]); verts = [B(p) for r in rings for p in r]; faces = []; mats = []; uvs = []
    for i in range(len(rings) - 1):
        for j in range(n):
            a, b, c, d = i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j
            faces.append((a, d, c, b) if flip else (a, b, c, d)); mats.append(matfn(i, j) if matfn else 0)
            q = [(j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1)]
            if flip: q = [q[0], q[3], q[2], q[1]]
            uvs += [(u * uvstep, v * uvstep) for u, v in q]
    if closed_caps:
        faces.append(tuple(range(n))[::-1] if not flip else tuple(range(n))); mats.append(cap_mat); uvs += [(0, 0)] * n
        k = (len(rings) - 1) * n
        faces.append(tuple(range(k, k + n)) if not flip else tuple(range(k, k + n))[::-1]); mats.append(cap_mat); uvs += [(0, 0)] * n
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    me.polygons.foreach_set('material_index', mats)
    uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', [c for p in uvs for c in p])
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob

def bm_edit(ob, fn):
    bm = bmesh.new(); bm.from_mesh(ob.data); fn(bm); bm.to_mesh(ob.data); bm.free(); ob.data.update()

def apply_mods(ob):
    dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(ev, depsgraph=dg); old = ob.data
    ob.modifiers.clear(); ob.data = me; bpy.data.meshes.remove(old)

def outward(ob):
    me = ob.data; me.update(); cen = sum((p.center * p.area for p in me.polygons), Vector()) / sum(p.area for p in me.polygons)
    if sum((p.center - cen).dot(p.normal) * p.area for p in me.polygons) < 0: bm_edit(ob, lambda bm: bmesh.ops.reverse_faces(bm, faces=bm.faces))
    return ob

# ---------------------------------------------------------------- materials
def fabric_mat(name, color, pinstripe=False, elastic=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; Lk = nt.links
    bs = N.get('Principled BSDF'); bs.inputs['Roughness'].default_value = 0.88
    try: bs.inputs['Sheen Weight'].default_value = 0.35; bs.inputs['Sheen Roughness'].default_value = 0.5
    except Exception: pass
    uv = N.new('ShaderNodeUVMap'); sep = N.new('ShaderNodeSeparateXYZ'); Lk.new(uv.outputs['UV'], sep.inputs[0])
    # weave: fine noise stretched along warp and weft
    def stretched(sx, sy, scale):
        mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, 1); Lk.new(uv.outputs['UV'], mp.inputs['Vector'])
        nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 2; Lk.new(mp.outputs['Vector'], nz.inputs['Vector']); return nz
    n1, n2 = stretched(1, 0.06, 14), stretched(0.06, 1, 14)
    add = N.new('ShaderNodeMath'); add.operation = 'ADD'; Lk.new(n1.outputs[0], add.inputs[0]); Lk.new(n2.outputs[0], add.inputs[1])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.35; bump.inputs['Distance'].default_value = 0.0006
    h = add.outputs[0]
    if elastic:  # gathered waistband: vertical ripples
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = TAU / 0.85; Lk.new(sep.outputs['X'], mu.inputs[0])
        sn = N.new('ShaderNodeMath'); sn.operation = 'SINE'; Lk.new(mu.outputs[0], sn.inputs[0])
        m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY_ADD'; m2.inputs[1].default_value = 6.0; Lk.new(sn.outputs[0], m2.inputs[0]); Lk.new(add.outputs[0], m2.inputs[2])
        h = m2.outputs[0]; bump.inputs['Strength'].default_value = 1.0; bump.inputs['Distance'].default_value = 0.0012
    Lk.new(h, bump.inputs['Height']); Lk.new(bump.outputs['Normal'], bs.inputs['Normal'])
    # colour: subtle yarn variation (+ pinstripe)
    ramp = N.new('ShaderNodeMixRGB'); ramp.blend_type = 'MULTIPLY'; ramp.inputs['Fac'].default_value = 0.25
    ramp.inputs['Color1'].default_value = (*color, 1); Lk.new(add.outputs[0], ramp.inputs['Color2']); col = ramp.outputs[0]
    if pinstripe:
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 1 / 1.3; Lk.new(sep.outputs['X'], mu.inputs[0])
        fr = N.new('ShaderNodeMath'); fr.operation = 'FRACT'; Lk.new(mu.outputs[0], fr.inputs[0])
        lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = 0.075; Lk.new(fr.outputs[0], lt.inputs[0])
        mx = N.new('ShaderNodeMixRGB'); mx.inputs['Color2'].default_value = (0.45, 0.52, 0.68, 1); Lk.new(lt.outputs[0], mx.inputs['Fac']); Lk.new(col, mx.inputs['Color1']); col = mx.outputs[0]
    Lk.new(col, bs.inputs['Base Color']); return m
def plain_mat(name, color, rough=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True; bs = m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = (*color, 1); bs.inputs['Roughness'].default_value = rough; return m

# ---------------------------------------------------------------- helpers on simulated cloth
class Cloth:
    def __init__(self, ob):
        self.ob = ob; me = ob.data; self.pre = [v.co.copy() for v in me.vertices]
        self.kd = kdtree.KDTree(len(self.pre)); [self.kd.insert(c, i) for i, c in enumerate(self.pre)]; self.kd.balance()
    def idx(self, p): return self.kd.find(B(p))[1]
    def chain(self, pts):
        out = []
        for p in pts:
            i = self.idx(p)
            if not out or out[-1] != i: out.append(i)
        return out
def smooth_pl(pl, cyc, it=3):
    pl = [Vector(p) for p in pl]; n = len(pl)
    for _ in range(it):
        q = list(pl)
        for i in range(n):
            if not cyc and (i == 0 or i == n - 1): continue
            q[i] = (pl[(i - 1) % n] + pl[i] * 2 + pl[(i + 1) % n]) / 4
        pl = q
    return pl
def add_curves(name, polylines, mat, radius=0.0006, parent=None):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = radius; cu.bevel_resolution = 2
    for pl, cyc in polylines:
        if len(pl) < 2: continue
        sp = cu.splines.new('POLY'); sp.points.add(len(pl) - 1); sp.use_cyclic_u = cyc
        for p, q in zip(sp.points, smooth_pl(pl, cyc)): p.co = (*q, 1)
    ob = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(ob); cu.materials.append(mat); return ob
def chains_from_edges(edges):
    adj = {}
    for a, b in edges: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    used = set(); out = []
    def walk(s):
        ch = [s]; cur = s
        while True:
            nx = [n for n in adj[cur] if (min(cur, n), max(cur, n)) not in used]
            if not nx: break
            n = nx[0]; used.add((min(cur, n), max(cur, n))); ch.append(n); cur = n
        return ch
    for s in [v for v in adj if len(adj[v]) != 2] + list(adj):
        while any((min(s, n), max(s, n)) not in used for n in adj[s]): out.append(walk(s))
    return out
def seam_curves(ob, pairs, mat, off=0.0011, radius=0.00055):
    me = ob.data; me.update(); ef = {}
    for p in me.polygons:
        for k in p.edge_keys: ef.setdefault(k, []).append(p.material_index)
    edges = [k for k, f in ef.items() if len(f) == 2 and (min(f), max(f)) in pairs]
    import collections; print('  seams: edges', len(edges), 'mats', sorted(collections.Counter(p.material_index for p in me.polygons).items()), flush=True)
    nrm = [v.normal.copy() for v in me.vertices]; co = [v.co.copy() for v in me.vertices]
    pls = []
    for ch in chains_from_edges(edges):
        cyc = len(ch) > 3 and ch[0] == ch[-1]
        if cyc: ch = ch[:-1]
        pls.append(([co[i] + nrm[i] * off for i in ch], cyc))
    return add_curves(ob.name + '_seams', pls, mat, radius)
def lookup_curves(cl, name, lines, mat, off=0.0011, radius=0.00055):
    me = cl.ob.data; pls = []
    for pts, cyc in lines:
        ch = cl.chain(pts)
        if cyc and len(ch) > 2 and ch[0] == ch[-1]: ch = ch[:-1]
        pls.append(([me.vertices[i].co + me.vertices[i].normal * off for i in ch], cyc))
    return add_curves(name, pls, mat, radius)
def add_button(cl, p, mat, r=0.0058, name='button', lift=0.0016):
    v = cl.ob.data.vertices[cl.idx(p)]; n = v.normal.normalized()
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=r, radius2=r * 0.92, depth=0.0022)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    ob.matrix_world = Matrix.Translation(v.co + n * lift) @ n.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    for pl in me.polygons: pl.use_smooth = False
    return ob

def simulate(garment, body, pin_idx, frames=40, bending=1.0, quality=8, selfcol=False, mass=0.03):
    sc = bpy.context.scene
    vg = garment.vertex_groups.new(name='pin'); vg.add(list(pin_idx), 1.0, 'REPLACE')
    mass = float(os.environ.get('MASS', mass)); frames = int(os.environ.get('FR', frames))
    md = garment.modifiers.new('cloth', 'CLOTH'); s = md.settings
    s.quality = quality; s.mass = mass; s.tension_stiffness = float(os.environ.get('TEN', 40)); s.compression_stiffness = float(os.environ.get('TEN', 40)); s.shear_stiffness = 8; s.bending_stiffness = bending
    s.tension_damping = 8; s.compression_damping = 8; s.shear_damping = 8; s.bending_damping = 1; s.air_damping = 2
    s.vertex_group_mass = 'pin'; s.pin_stiffness = 1.0
    c = md.collision_settings; c.use_collision = False; c.distance_min = 0.002; c.collision_quality = 4; c.use_self_collision = selfcol; c.self_distance_min = 0.002
    md.point_cache.frame_start = 1; md.point_cache.frame_end = frames; sc.frame_start = 1; sc.frame_end = frames
    t = time.time()
    for f in range(1, frames + 1): sc.frame_set(f)
    apply_mods(garment); print('  sim %.0fs' % (time.time() - t), flush=True)

def finish(ob, thick=0.0012):
    for p in ob.data.polygons: p.use_smooth = True
    sm = ob.modifiers.new('smooth', 'CORRECTIVE_SMOOTH'); sm.iterations = 3; sm.factor = 0.35
    so = ob.modifiers.new('solid', 'SOLIDIFY'); so.thickness = thick; so.offset = 0
    ss = ob.modifiers.new('subd', 'SUBSURF'); ss.levels = 1; ss.render_levels = 1

# ---------------------------------------------------------------- TROUSERS
def build_pants(key, size, mo=None, tag=''):
    sp = ST[key]; m = dict(GR[key][size]); m.update(mo or {}); o = OPTS[key]
    S = pants_shape(m, o); top, yc, WB = S['top'], S['yc'], S['WB']
    Nout = int(round(m['hip'] / 2 / 0.9 / 4)) * 4; Nin = int(round(m['thigh'] * 0.45 / 0.95 / 2)) * 2; n = Nout + Nin
    parts = []
    for s in (1, -1):
        rings, meta = pants_rings(S, s, Nout, Nin)
        def matfn(i, j, meta=meta):
            y = meta[i][0]
            if y >= top - WB - 1e-6: return 3 if (j < Nout and Nout // 4 <= j < Nout // 2) else 2
            if j < Nout: return 1 if j < Nout // 2 else 0
            return 0 if (j - Nout) < Nin // 2 else 1
        parts.append(rings_mesh('p', rings, matfn, flip=(s < 0)))
    col = o['color']; fab = fabric_mat('fabric', col, o.get('pinstripe', False)); el = fabric_mat('fabric_elastic', col, o.get('pinstripe', False), elastic=True)
    slots = [fab, fab.copy(), fab.copy(), fab.copy()]
    for pt in parts:
        for mt in slots: pt.data.materials.append(mt)
    ob = parts[0]
    with bpy.context.temp_override(active_object=ob, selected_editable_objects=parts, selected_objects=parts): bpy.ops.object.join()
    ob.name = sp['style'] + '_' + size + tag
    def clean(bm):
        dead = [f for f in bm.faces if all(abs(v.co.x) < 1e-7 for v in f.verts)]
        bmesh.ops.delete(bm, geom=dead, context='FACES')
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-5)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm_edit(ob, clean)
    # collision body
    body = None
    cl = Cloth(ob)
    pins = [i for i, c in enumerate(cl.pre) if c.z >= (top - WB - 0.3) * 0.01]
    simulate(ob, body, pins, frames=o.get('frames', 36), bending=o.get('bending', 3.0))
    finish(ob)
    # details
    dark = [c * 0.55 for c in col] if sum(col) > 0.6 else [min(1, c * 2.2 + 0.05) for c in col]
    stitch = plain_mat('stitch', dark, 0.8); extra = []
    extra.append(seam_curves(ob, {(0, 1), (0, 2), (1, 2), (1, 3), (0, 3)}, stitch))
    front = lambda x, y: (x, y, S['tZ'](y) + S['tB'](y) * math.sqrt(max(0, 1 - (x / S['tA'](y)) ** 2)))
    back = lambda x, y: (x, y, S['tZ'](y) - S['tB'](y) * math.sqrt(max(0, 1 - (x / S['tA'](y)) ** 2)))
    yr = lambda a, b, st=0.9: [a + (b - a) * i / max(1, int(abs(b - a) / st)) for i in range(max(1, int(abs(b - a) / st)) + 1)]
    lines = [([front(0, y) for y in yr(yc + 7, top - WB)], False), ([back(0, y) for y in yr(yc + 7, top - WB)], False)]
    fx = 3.4 * (1 if sp['gender'] == 'W' else -1); zl = m.get('zip', 17)
    lines.append(([front(fx, y) for y in yr(top - WB, top - WB - zl + 3)] + [front(fx * k, top - WB - zl + 3 - 3 * (1 - k) ** 0.6) for k in (0.85, 0.6, 0.3, 0.0)], False))
    hemy = 4.0 if sp['gender'] == 'W' else 3.0
    for s in (1, -1):
        ring = pants_rings(S, s, 40, 24)[0]; i = int(round(hemy / 0.9)); lines.append(([ring[i][k] for k in range(64)], True))
        if o.get('sidePocket'):
            L = m.get('pocket', 17); yT = top - WB
            lines.append(([front(s * lerp(S['tA'](yT) * 0.6, S['tA'](yT - L * q) * 0.995, q ** 0.8), yT - L * 0.97 * q) for q in [i / 14 for i in range(15)]], False))
    extra.append(lookup_curves(cl, ob.name + '_stitch', lines, stitch))
    if o.get('crease'):
        cr = []
        for s in (1, -1):
            for sg in (1, -1):
                pts = []
                for y in yr(1, yc - 8):
                    aL, bL = axes(S['legC'](y), S['legR'](y)); pts.append((s * S['legX'](y), y, sg * bL))
                cr.append((pts, False))
        extra.append(lookup_curves(cl, ob.name + '_crease', cr, fab, off=0.0006, radius=0.0011))
    if o.get('welt'):
        wm = plain_mat('welt', [c * 0.45 for c in col], 0.9); py = top - WB - 6.5
        extra.append(lookup_curves(cl, ob.name + '_welt', [([back(s * x, py) for x in yr(3.5, 16.5, 0.5)], False) for s in (1, -1)], wm, off=0.0012, radius=0.0022))
    btn = plain_mat('button', (0.12, 0.09, 0.07) if sum(col) > 0.6 else (0.02, 0.025, 0.05), 0.35)
    extra.append(add_button(cl, front(0.0, top - WB / 2), btn, r=0.009, lift=0.0026))
    # belt loops (waistband is pinned -> analytic)
    lm = bpy.data.meshes.new('loops'); bm = bmesh.new()
    for th in (math.pi, math.pi - 0.75, math.pi + 0.75, 0.62, -0.62):
        y0, y1 = top - WB - 0.5, top + 0.2
        for sgn in (-0.5, 0.5):
            pass
        ring = []
        for y in (y0, y1):
            a, b, cz = S['tA'](y) + 0.25, S['tB'](y) + 0.25, S['tZ'](y)
            for dth in (-0.5, 0.5):
                t2 = th + dth / max(a, b)
                ring.append(B((a * math.sin(t2), y, cz + b * math.cos(t2))))
        vs = [bm.verts.new(p) for p in ring]; bm.faces.new((vs[0], vs[1], vs[3], vs[2]))
    bm.to_mesh(lm); bm.free(); lo = bpy.data.objects.new(ob.name + '_loops', lm); bpy.context.scene.collection.objects.link(lo); lm.materials.append(fabric_mat('fabric_loop', col, False))
    so = lo.modifiers.new('s', 'SOLIDIFY'); so.thickness = 0.002; so.offset = 1; extra.append(lo)
    if not m.get('flat'):   # gathered (relaxed) elastic zones at both back sides of the waistband
        gm = bpy.data.meshes.new('gathers'); verts = []; faces = []; uvs = []; nT = 260; rows = 7
        for s in (1, -1):
            base = len(verts); arc = 0.0; prev = None
            for k in range(nT + 1):
                t = -math.pi / 4 * 1.02 + (math.pi / 4 * 1.0) * k / nT
                for r in range(rows):
                    y = top + 0.05 - (WB + 0.1) * r / (rows - 1); a, b, cz = S['tA'](y), S['tB'](y), S['tZ'](y)
                    p = np.array([s * a * math.cos(t), y, cz + b * math.sin(t)])
                    if r == 0:
                        if prev is not None: arc += np.linalg.norm(p - prev)
                        prev = p
                    n = np.array([s * math.cos(t) / a, 0, math.sin(t) / b]); n /= np.linalg.norm(n)
                    env = math.sin(math.pi * k / nT) ** 0.35
                    off = 0.10 + env * 0.30 * (0.5 + 0.5 * math.sin(TAU * arc / 0.95 + 0.6 * math.sin(r * 1.3)))
                    verts.append(B(p + n * off)); 
            for k in range(nT):
                for r in range(rows - 1):
                    q = (base + k * rows + r, base + (k + 1) * rows + r, base + (k + 1) * rows + r + 1, base + k * rows + r + 1)
                    faces.append(q if s < 0 else q[::-1]); uvs += [(k * 0.06, r * 0.7)] * 4
        gm.from_pydata(verts, [], faces); gm.update(); uvl = gm.uv_layers.new(name='UVMap'); uvl.data.foreach_set('uv', [c for p in uvs for c in p])
        go = bpy.data.objects.new(ob.name + '_elastic', gm); bpy.context.scene.collection.objects.link(go); gm.materials.append(fabric_mat('fabric_el', col, False))
        for p in gm.polygons: p.use_smooth = True
        so = go.modifiers.new('s', 'SOLIDIFY'); so.thickness = 0.0015; so.offset = -1; extra.append(go)
    for e in extra: e.parent = ob
    return ob, extra, cl, m, S

def ghost_mat(name, color, alpha=0.2):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes.get('Principled BSDF'); out = nt.nodes.get('Material Output')
    bs.inputs['Base Color'].default_value = (*color, 1); bs.inputs['Roughness'].default_value = 0.7
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = alpha
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(bs.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); return m

def build_hem_detail(key, size):
    """leg bottom, near half ghosted: inside buttons + loops, open and folded-up states"""
    m = GR[key][size]; o = OPTS[key]; S = pants_shape(m, o); col = o['color']; sh = m['shorten']; H = 30.0
    fab = fabric_mat('fabric_h', col, o.get('pinstripe', False)); lin = [min(1, c * 1.3 + 0.05) for c in col]; inner = fabric_mat('fabric_hi', lin, False)
    gh = ghost_mat('ghost', col, 0.16); gh2 = ghost_mat('ghost2', lin, 0.22)
    btn = plain_mat('hbtn', (0.93, 0.9, 0.82), 0.3); loopm = plain_mat('hloop', (0.8, 0.08, 0.06), 0.5); objs = []; marks = {}
    OP = (math.radians(128), math.radians(322)); GH = (math.radians(-38), math.radians(128))
    def O(x0): return Vector((0.577 * x0, 0.817 * x0, 0))
    def ring(y, dr, rng, n=64):
        aL, bL = axes(S['legC'](y), S['legR'](y)); t0, t1 = rng; return [((aL + dr) * math.cos(t0 + (t1 - t0) * j / n), y, (bL + dr) * math.sin(t0 + (t1 - t0) * j / n)) for j in range(n + 1)]
    def strip(name, yd, mat, gmat, x0, thick=0.0014):
        for rng, mt, sfx in ((OP, mat, ''), (GH, gmat, '_g')):
            rows = [ring(y, dr, rng) for y, dr in yd]; n = len(rows[0]); verts = [B(p) + O(x0) for r in rows for p in r]
            faces = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(rows) - 1) for j in range(n - 1)]
            me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update(); t0 = rng[0]; ds = (rng[1] - rng[0]) / (n - 1) * 9.5
            uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', [c for i in range(len(rows) - 1) for j in range(n - 1) for c in (j * ds, rows[i][0][1], (j + 1) * ds, rows[i][0][1], (j + 1) * ds, rows[i + 1][0][1], j * ds, rows[i + 1][0][1])])
            obj = bpy.data.objects.new(name + sfx, me); bpy.context.scene.collection.objects.link(obj); me.materials.append(mt)
            for p in me.polygons: p.use_smooth = True
            if not sfx: so = obj.modifiers.new('s', 'SOLIDIFY'); so.thickness = thick; so.offset = 0
            objs.append(obj)
    def disc(p, nrm, x0, r=0.0085):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r * 0.88, depth=0.0032); me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.materials.append(btn)
        obj = bpy.data.objects.new('hbtn', me); bpy.context.scene.collection.objects.link(obj); n = Vector(nrm).normalized()
        obj.matrix_world = Matrix.Translation(B(p) + O(x0) + n * 0.003) @ n.to_track_quat('Z', 'Y').to_matrix().to_4x4(); objs.append(obj)
        for dz in (-0.0022, 0.0022):
            for dy in (-0.0022, 0.0022):
                bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=0.0009, radius2=0.0009, depth=0.0036); me = bpy.data.meshes.new('h'); bm.to_mesh(me); bm.free(); me.materials.append(loopm if False else plain_mat('hole', (0.15, 0.15, 0.18)))
                ho = bpy.data.objects.new('hole', me); bpy.context.scene.collection.objects.link(ho); ho.matrix_world = Matrix.Translation(B(p) + (O(x0) + Vector((0, dy, dz))) + n * 0.0032) @ n.to_track_quat('Z', 'Y').to_matrix().to_4x4(); objs.append(ho)
    def loop(p, nrm, x0, hooked=False):
        n = Vector(nrm).normalized(); c = B(p) + O(x0) + n * (0.006 if hooked else 0.003); pts = []
        for k in range(33):
            a = TAU * k / 32; pts.append(c + Vector((0, 0.011 * math.cos(a), 0.016 * math.sin(a) + (0.0 if hooked else 0.012))))
        objs.append(add_curves('hloop', [(pts, True)], loopm, radius=0.0014))
    for st, x0 in (('open', -0.17), ('fold', 0.17)):
        yb = 0.0 if st == 'open' else sh
        strip('leg_' + st, [(yb + (H - yb) * i / 24, 0.0) for i in range(25)], fab, gh, x0)
        aB, bB = axes(S['legC'](2 * sh), S['legR'](2 * sh)); marks[st] = {'x0': x0}
        for sg in (1, -1):
            disc((sg * (aB - 0.1), 2 * sh, 0.0), (-sg, 0, 0), x0); marks[st]['btn%d' % sg] = list(B((sg * (aB - 0.4), 2 * sh, 0.0)) + O(x0))
        if st == 'open':
            a0, b0 = axes(S['legC'](0), S['legR'](0))
            for sg in (1, -1):
                loop((sg * (a0 - 0.1), 0.0, 0.0), (-sg, 0, 0), x0); marks[st]['loop%d' % sg] = list(B((sg * (a0 - 0.4), 1.2, 0.0)) + O(x0))
            strip('hemallow', [(0.05, -0.14), (1.5, -0.14), (3.0, -0.14)], inner, gh2, x0, 0.001)
            marks[st]['hemst'] = list(B((0, 3.0, -b0)) + O(x0))
        else:
            strip('turnup', [(sh, -0.03), (sh - 0.3, -0.25)] + [(sh + sh * i / 8, -0.5) for i in range(9)], inner, gh2, x0)
            for sg in (1, -1):
                loop((sg * (aB - 0.6), 2 * sh, 0.0), (-sg, 0, 0), x0, hooked=True); marks[st]['loop%d' % sg] = marks[st]['btn%d' % sg]
            marks[st]['fold'] = list(B((0, sh, -bB)) + O(x0)); marks[st]['turn'] = list(B((0, 1.5 * sh, -bB + 0.5)) + O(x0))
        marks[st]['hem'] = list(B((0, yb, -bB)) + O(x0)); marks[st]['top'] = list(B((0, H, -bB)) + O(x0))
    return objs, marks

# ---------------------------------------------------------------- SHIRT
def build_shirt(key, size, tag=''):
    sp = ST[key]; m = dict(GR[key][size]); o = OPTS[key]
    S = shirt_shape(m, o); K, D, shY, wY = S['K'], S['D'], S['shY'], S['wY']
    N = int(round(m['chest'] / 0.9 / 4)) * 4; pl = max(1, int(round(m['placket'] / 2 / (m['chest'] / N))))
    rings, ys = shirt_torso_rings(S, N)
    def tmat(i, j):
        if j < pl or j >= N - pl: return 1
        backside = N // 4 <= j < 3 * N // 4
        if backside and ys[i] >= K - 9.5: return 5
        return 6 if backside else 0
    torso = rings_mesh('torso', rings, tmat, closed_caps=True, cap_mat=4)
    Ns = int(round(m['bicep'] / 0.9 / 2)) * 2; sleeves = []
    for s in (1, -1):
        sr, ts = sleeve_rings(S, s, Ns)
        sleeves.append(rings_mesh('sl', sr, lambda i, j, ts=ts: 3 if ts[i] >= S['L'] - S['cuffH'] - 1e-6 else 2, closed_caps=True, cap_mat=4, flip=(s < 0)))
    col = o['color']; fab = fabric_mat('fabric', col); slots = [fab] + [fab.copy() for _ in range(6)]
    for obx in [torso] + sleeves:
        bm_edit(obx, lambda bm: bmesh.ops.recalc_face_normals(bm, faces=bm.faces))
        for mt in slots: obx.data.materials.append(mt)
    for sl in sleeves:
        md = torso.modifiers.new('u', 'BOOLEAN'); md.operation = 'UNION'; md.object = sl; md.solver = 'EXACT'
        if hasattr(md, 'material_mode'): md.material_mode = 'INDEX'
    apply_mods(torso)
    for sl in sleeves: bpy.data.objects.remove(sl)
    ob = torso; ob.name = sp['style'] + '_' + size + tag
    def clean(bm):
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index == 4], context='FACES')
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bm_edit(ob, clean)
    body = None
    cl = Cloth(ob)
    # pin the neckline ring (the top ring of the torso, after the front neck drop)
    top_ring = rings[-1]; second = rings[-2]
    pins = set(cl.idx(p) for p in top_ring) | set(cl.idx(p) for p in second)
    # 'hanger': pin the shoulder ridge from neck to shoulder point
    for i, y in enumerate(ys):
        if y >= shY - 0.5:
            for j in (N // 4, 3 * N // 4, N // 4 - 1, N // 4 + 1, 3 * N // 4 - 1, 3 * N // 4 + 1): pins.add(cl.idx(rings[i][j]))
    simulate(ob, body, pins, frames=o.get('frames', 40), bending=o.get('bending', 0.8), )
    finish(ob, thick=0.0009)
    dark = [c * 0.72 for c in col]; stitch = plain_mat('stitch', dark, 0.8); extra = []
    extra.append(seam_curves(ob, {(0, 1), (0, 6), (5, 6), (0, 5), (0, 2), (2, 6), (2, 5), (2, 3)}, stitch))
    surf = lambda x, y, sg: S['deform']((x, y, S['czAt'](y) + sg * S['secB'](y) * math.sqrt(max(0, 1 - (x / S['secA'](y)) ** 2))))
    lines = [([rings[1][j] for j in range(N)], True)]
    for s in (1, -1):
        if o.get('backDarts'): lines.append(([surf(s * S['aW'] * 0.48, wY - 8 + 16 * i / 18, -1) for i in range(19)], False))
        if o.get('bustDart'): lines.append(([surf(s * S['aC'] * lerp(0.99, 0.55, i / 8), D - 7 + 2.4 * i / 8, 1) for i in range(9)], False))
    extra.append(lookup_curves(cl, ob.name + '_stitch', lines, stitch))
    btn = plain_mat('button', (0.82, 0.78, 0.7), 0.3); nB = o.get('buttons', 6)
    ytop = surf(0, K, 1)[1]
    for i in range(nB):
        y = lerp(ytop - 7.5, 7, i / (nB - 1)); extra.append(add_button(cl, (0, y, S['czAt'](y) + S['secB'](y)), btn))
    for s in (1, -1):
        c, d, nUp, a, b = S['sleeve_c'](S['L'] - S['cuffH'] / 2, s)
        extra.append(add_button(cl, tuple(c + nUp * a * 0.5 + np.array([0, 0, 1.0]) * b * 0.87), btn))
    # collar: stand + leaf built on the pinned neckline ring
    st, cp = m['stand'], m['collarPt']; nk = [np.array(p) for p in top_ring]; cen = sum(nk) / len(nk)
    arc = [0.0]
    for j in range(1, N): arc.append(arc[-1] + np.linalg.norm(nk[j] - nk[j - 1]))
    tot = arc[-1] + np.linalg.norm(nk[0] - nk[-1])
    def outn(j):
        v = nk[j] - cen; v[1] = 0; return v / np.linalg.norm(v)
    up = np.array([0, 1.0, 0])
    srs = [[tuple(nk[j] + outn(j) * 0.05 + up * (-0.4)) for j in range(N)], [tuple(nk[j] - outn(j) * 0.25 + up * st * 0.5) for j in range(N)], [tuple(nk[j] - outn(j) * 0.45 + up * st) for j in range(N)]]
    stand = rings_mesh(ob.name + '_stand', srs); stand.data.materials.append(fab)
    # leaf: open at CF
    gap = 1.6; js = [j for j in range(N) if gap <= arc[j] <= tot - gap]
    prof = [0.0, 0.12, 0.3, 0.5, 0.7, 0.85, 1.0]; lr = []
    for q in prof:
        row = []
        for j in js:
            dcf = min(arc[j], tot - arc[j]); f = smooth(1 - (dcf - gap) / (tot * 0.22)); w = lerp(st + 1.6, cp, f)
            n = outn(j); fold = nk[j] - n * 0.45 + up * st
            if q < 0.13: p = fold + n * (q / 0.12) * 0.55 + up * 0.25 * math.sin(q / 0.12 * math.pi / 2)
            else:
                qq = (q - 0.12) / 0.88
                p = fold + n * (0.55 + w * 0.3 * qq) + up * (0.25 - w * 0.9 * qq) + np.array([0, 0, 1.0]) * f * 0.8 * qq
            row.append(tuple(p))
        lr.append(row)
    verts = [B(p) for r in lr for p in r]; nn = len(js); faces = [(i * nn + j, i * nn + j + 1, (i + 1) * nn + j + 1, (i + 1) * nn + j) for i in range(len(lr) - 1) for j in range(nn - 1)]
    lme = bpy.data.meshes.new('leaf'); lme.from_pydata(verts, [], faces); lme.update(); leaf = bpy.data.objects.new(ob.name + '_collar', lme); bpy.context.scene.collection.objects.link(leaf); lme.materials.append(fab)
    for c2 in (stand, leaf):
        for p in c2.data.polygons: p.use_smooth = True
        so = c2.modifiers.new('s', 'SOLIDIFY'); so.thickness = 0.0022; so.offset = 0
        ss = c2.modifiers.new('ss', 'SUBSURF'); ss.levels = 2; ss.render_levels = 2
    extra += [stand, leaf]
    extra.append(add_button(cl, tuple(nk[0] + up * st * 0.5 + np.array([0, 0, 0.25])), btn, lift=0.0))
    for e in extra: e.parent = ob
    return ob, extra, cl, m, S

def build(key, size, **kw):
    print('build', key, size, flush=True)
    return (build_shirt if ST[key]['kind'] == 'shirt' else build_pants)(key, size, **kw)

# ---------------------------------------------------------------- studio + render
def show(group, on):
    for o in group: o.hide_render = not on
def studio(samples=48):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True
    sc.render.film_transparent = True; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'; sc.render.threads_mode = 'AUTO'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.22
    rig = bpy.data.objects.new('rig', None); sc.collection.objects.link(rig)
    def area(name, loc, size, power):
        l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power; o = bpy.data.objects.new(name, l); sc.collection.objects.link(o)
        o.location = loc; o.rotation_euler = (Vector((0, 0, 0.6)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.parent = rig; return o
    area('key', (1.6, -2.6, 2.2), 2.2, 130); area('fill', (-2.4, -1.8, 1.0), 2.5, 40); area('rim', (0.5, 2.6, 2.0), 2.0, 70)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    return rig, cam
META = {}
def project(name, p):
    m = META[name]; d = Vector(p) - Vector(m['loc'])
    return (m['W'] / 2 + d.dot(Vector(m['right'])) / m['sp'] * m['H'], m['H'] / 2 - d.dot(Vector(m['up'])) / m['sp'] * m['H'])
DIRS = {'inside': (0.85, -0.6, 0.55), 'back_hi': (-0.3, 1, 0.5), 'front': (0, -1, 0), 'back': (0, 1, 0), 'left': (1, 0, 0), 'q_front': (0.75, -1, 0.18), 'q_back': (-0.75, 1, 0.18)}
def bounds(objs):
    dg = bpy.context.evaluated_depsgraph_get(); lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in objs:
        if o.type != 'MESH': continue
        ev = o.evaluated_get(dg)
        for c in ev.bound_box:
            p = ev.matrix_world @ Vector(c)
            for k in range(3): lo[k] = min(lo[k], p[k]); hi[k] = max(hi[k], p[k])
    return lo, hi
def shot(path, rig, cam, objs, view, W=1200, H=1500, pad=1.12, center=None, span=None):
    sc = bpy.context.scene; sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100
    lo, hi = bounds(objs); c = center or (lo + hi) / 2; sz = hi - lo
    d = Vector(DIRS[view]).normalized()
    hor = max(sz.x, sz.y) if view.startswith('q_') else (sz.x if abs(d.y) > 0.5 else sz.y)
    sp = span or max(sz.z, hor * H / W) * pad
    if view.startswith('q_'):
        cam.data.type = 'PERSP'; cam.data.lens = 85; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36
        dist = sp / 2 / math.tan(math.atan(18 / 85)) * 1.04
    else:
        cam.data.type = 'ORTHO'; cam.data.sensor_fit = 'VERTICAL'; cam.data.ortho_scale = sp; dist = 6
    cam.location = c + d * dist; cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); cam.data.clip_end = 50
    # lights follow the camera around the vertical axis
    rig.rotation_euler = (0, 0, math.atan2(d.x, -d.y))
    bpy.context.view_layer.update(); mw = cam.matrix_world.to_3x3(); META[os.path.basename(path)[:-4]] = dict(loc=list(cam.location), right=list(mw.col[0]), up=list(mw.col[1]), sp=sp, W=W, H=H)
    sc.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); print('  render %s %.0fs' % (os.path.basename(path), time.time() - t), flush=True)
    return dict(c=list(c), span=sp, W=W, H=H, view=view)
def export_glb(path, objs):
    for o in bpy.context.scene.objects: o.select_set(False)
    for o in objs: o.hide_viewport = False; o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.gltf(filepath=path, use_selection=True, export_apply=True, export_format='GLB')
