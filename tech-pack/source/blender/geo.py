import math, numpy as np
TAU = 2 * math.pi
def perim(a, b):
    h = ((a - b) / (a + b)) ** 2
    return math.pi * (a + b) * (1 + 3 * h / (10 + math.sqrt(4 - 3 * h)))
def axes(circ, ratio):
    a = circ / perim(1, ratio); return a, a * ratio
def clamp01(t): return max(0.0, min(1.0, t))
def smooth(t): t = clamp01(t); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def keyed(keys, y, lin=False):
    if y <= keys[0][0]: return keys[0][1]
    for (y0, v0), (y1, v1) in zip(keys, keys[1:]):
        if y <= y1:
            t = (y - y0) / (y1 - y0); return lerp(v0, v1, t if lin else smooth(t))
    return keys[-1][1]
SIZE_IDX = {'XS': -1, 'S': 0, 'M': 1, 'L': 2, 'XL': 3}

# ------------------------------------------------------------------ TROUSERS
def pants_shape(m, o, body=None):
    """returns dict with ring generator. body: None or dict(real circs) -> inset collision body"""
    top, yc, WB = m['outseam'], m['inseam'], m['wb']
    hipY, kneeY = top - o.get('hipDrop', 18), yc - o.get('kneeDrop', 33)
    waist, hip, thigh, knee, leg = m['waist'], m['hip'], m['thigh'], m['knee'], m['leg']
    aWa, bWa = axes(waist, 0.76); aHi, bHi = axes(hip, 0.80)
    legR = lambda y: keyed([[0, 1.05], [kneeY, 1.1], [yc, 1.22]], y)
    legC = lambda y: keyed([[0, leg], [kneeY, knee], [yc - 2.5, thigh], [yc + 2, thigh]], y)
    def legX(y):
        aL = axes(legC(min(y, yc + 2)), legR(min(y, yc)))[0]
        return keyed([[0, aL + 3.0], [kneeY, aL + 1.4], [yc, aL]], y)
    tA = lambda y: keyed([[yc - 2, aHi * 0.98], [hipY, aHi], [top, aWa]], y)
    tB = lambda y: keyed([[yc - 2, bHi * 0.95], [hipY, bHi], [top, bWa]], y)
    tZ = lambda y: keyed([[yc, -1.2], [hipY, -1.6], [top, -0.8]], y)
    S = dict(top=top, yc=yc, WB=WB, hipY=hipY, kneeY=kneeY, tA=tA, tB=tB, tZ=tZ, legX=legX, legC=legC, legR=legR)
    if body:
        r = body
        bw = min(waist - 1.5, r['waist']); bh = min(hip - 3, r['hip'])
        baW, bbW = axes(bw, 0.76); baH, bbH = axes(bh, 0.80)
        S['tA'] = lambda y: min(tA(y) - 0.7, keyed([[yc - 2, baH * 0.98], [hipY, baH], [top, baW]], y))
        S['tB'] = lambda y: min(tB(y) - 0.7, keyed([[yc - 2, bbH * 0.95], [hipY, bbH], [top, bbW]], y))
        calfY = kneeY - 13
        S['legC'] = lambda y: min(legC(y) - 4, keyed([[0, r['ankle']], [calfY, r['calf']], [kneeY, r['knee']], [yc - 2.5, r['thigh']], [yc + 2, r['thigh']]], y))

    return S

def pants_rings(S, s, Nout, Nin, step=0.9, ybot=0.0):
    top, yc = S['top'], S.get('yc_b', S['yc'])
    n = int(round((top - ybot) / step)); ys = [ybot + (top - ybot) * i / n for i in range(n + 1)]
    rings = []; meta = []
    for y in ys:
        aL, bL = axes(S['legC'](min(y, S['yc'] + 2)), S['legR'](min(y, S['yc'])))
        cx = S['legX'](min(y, S['yc']))
        w = 1 - smooth((y - (yc - 2)) / 7)
        a, b, cz = S['tA'](y), S['tB'](y), S['tZ'](y); ring = []
        for i in range(Nout):
            t = -math.pi / 2 + (i / Nout) * math.pi
            D = (a * math.cos(t), cz + b * math.sin(t)); L = (cx + aL * math.cos(t), bL * math.sin(t))
            ring.append((s * lerp(D[0], L[0], w), y, lerp(D[1], L[1], w)))
        for i in range(Nin):
            t = math.pi / 2 + (i / Nin) * math.pi
            D = (0.0, lerp(cz + b, cz - b, i / Nin)); L = (cx + aL * math.cos(t), bL * math.sin(t))
            ring.append((s * lerp(D[0], L[0], w), y, lerp(D[1], L[1], w)))
        rings.append(ring); meta.append((y, w))
    return rings, meta

# ------------------------------------------------------------------ SHIRT
def shirt_shape(m, o, body=None):
    K = m['cb']; D = m.get('side') or (K - o.get('armhole', 27)); shY = K - o.get('slope', 4.5); wY = D * 0.38
    I2 = m['shoulder'] / 2
    aH, bH = axes(m['hem'], 0.68); aW, bW = axes(m['waist'], 0.70); aC, bC = axes(m['chest'], 0.68)
    aN, bN = axes(m['neck'] + 2.5, 0.95)
    fs, sl = o.get('frontShorter', 0), o.get('sideLift', 0)
    def secA(y):
        if y >= shY: return lerp(I2 - 0.6, aN, ((y - shY) / (K - shY)) ** 0.9)
        return keyed([[0, aH], [wY, aW], [D, aC], [shY, I2 - 0.6]], y)
    def secB(y):
        if y >= shY: return lerp(8.0, bN, (y - shY) / (K - shY))
        return keyed([[0, bH], [wY, bW], [D, bC], [D + 6, bC * 0.9], [shY, 8.0]], y)
    czAt = lambda y: keyed([[0, 0], [D, 0.6], [shY, -1.2], [K, -1.6]], y)
    drop = o.get('neckDrop', 6.0)
    def deform(p):
        x, y, z = p
        w = smooth((y - (K - 9)) / 9); zf = clamp01((z - czAt(y)) / max(1, secB(y)))
        y2 = y - drop * w * zf * zf
        if y < 16 and (fs or sl):
            kk = (1 - max(0, y) / 16) ** 1.5
            wf = smooth(clamp01((z - czAt(y)) / max(1, secB(y)) * 0.5 + 0.5)); xs = min(1, abs(x) / max(1, secA(y)))
            y2 += kk * (fs * wf + sl * xs ** 4)
        return (x, y2, z)
    S = dict(K=K, D=D, shY=shY, wY=wY, I2=I2, secA=secA, secB=secB, czAt=czAt, deform=deform, aC=aC, aW=aW, aN=aN, bN=bN)
    # sleeve
    alpha = math.radians(o.get('armAngle', 22)); capH = o.get('capH', 9); L = m['sleeveIn'] + capH; cuffH = m['cuffH']
    aB = axes(m['bicep'], 0.85)[0]
    circAt = lambda t: keyed([[0, m['bicep'] * 1.05], [capH, m['bicep']], [L - cuffH - 4, m['cuff'] + 6], [L - cuffH - 0.01, m['cuff'] + 4.5], [L - cuffH, m['cuff'] + 0.6], [L, m['cuff'] + 0.6]], t, lin=True)
    def sleeve_ab(t):
        tt = max(0, t); a, b = axes(circAt(tt), 0.85)
        bMax = lerp(7.0, b, smooth(tt / (capH + 8))); r = 0.85
        while b > bMax and r > 0.4: r -= 0.02; a, b = axes(circAt(tt), r)
        return a, b
    def sleeve_c(t, s):
        d = np.array([s * math.sin(alpha), -math.cos(alpha), 0.0]); nUp = np.array([s * math.cos(alpha), math.sin(alpha), 0.0])
        a, b = sleeve_ab(t)
        start = np.array([s * (I2 - 0.6), shY, -0.6]) - nUp * aB * 1.12
        c = start + d * t + nUp * (-(a - aB) * (1 - smooth(max(0, t) / (capH + 8))) - 0.4)
        return c, d, nUp, a, b
    S.update(alpha=alpha, capH=capH, L=L, cuffH=cuffH, sleeve_c=sleeve_c)
    if body:
        r = body
        def prof(key, ratio):
            return lambda d: keyed([[0, 0], [24, r['chest']], [r['dW'], r['waist']], [r['dW'] + 20, r['hip']], [200, r['hip']]], d)
        def bA(y):
            if y >= shY - 3: return secA(y) - 0.6
            return min(secA(y) - 1.0, axes(keyed([[24, r['chest']], [r['dW'], r['waist']], [r['dW'] + 20, r['hip']]], K - y), 0.70)[0])
        def bB(y):
            if y >= shY - 3: return secB(y) - 0.6
            return min(secB(y) - 1.0, axes(keyed([[24, r['chest']], [r['dW'], r['waist']], [r['dW'] + 20, r['hip']]], K - y), 0.70)[1])
        S['secA_g'], S['secB_g'] = secA, secB
        S['bA'], S['bB'] = bA, bB
        def arm(t, s):
            c, d, nUp, a, b = sleeve_c(min(max(t, 0), L - cuffH - 0.5), s)
            c = c + d * (t - min(max(t, 0), L - cuffH - 0.5))
            rr = min(a - 0.9, b - 0.9, keyed([[0, r['arm'] / TAU], [L, r['wrist'] / TAU]], t, lin=True))
            return c + nUp * (a - rr - 0.5), d, nUp, rr
        S['arm'] = arm
    return S

def shirt_torso_rings(S, N, step=0.9, body=False, ybot=0.0):
    K, shY = S['K'], S['shY']; ys = []
    n = int(round((shY - ybot) / step)); ys += [ybot + (shY - ybot) * i / n for i in range(n)]
    ns = 12; ys += [shY + (K - shY) * i / ns for i in range(ns + 1)]
    A = S['bA'] if body else S['secA']; B = S['bB'] if body else S['secB']
    rings = []
    for y in ys:
        a, b, cz = A(y), B(y), S['czAt'](y)
        rings.append([S['deform']((a * math.sin(TAU * j / N), y, cz + b * math.cos(TAU * j / N))) for j in range(N)])
    return rings, ys

def sleeve_rings(S, s, Ns, step=0.9):
    L = S['L']; t0 = -1.0; n = int(round((L - t0) / step)); ts = [t0 + (L - t0) * i / n for i in range(n + 1)]
    rings = []
    for t in ts:
        c, d, nUp, a, b = S['sleeve_c'](t, s)
        ring = []
        for i in range(Ns):
            th = TAU * i / Ns * s
            p = c + nUp * a * math.cos(th) + np.array([0, 0, 1.0]) * b * math.sin(th); ring.append(tuple(p))
        rings.append(ring)
    return rings, ts
