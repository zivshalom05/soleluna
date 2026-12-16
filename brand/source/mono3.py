from typo import text_path, path_bounds
from mono2 import ring, N, B, C, PF, PFI
def monogram(uid='m',fill=N,gap=9,lx=None,ss=240,ls=200,ws=520,wl=520,bands=(('L',0.36),('S',0.62),('L',1.1)),box=300):
    # S at origin baseline; place L so its stem crosses S centre
    sb=path_bounds('S',PFI,ws,ss); scx=(sb[0]+sb[2])/2
    lb=path_bounds('L',PF,wl,ls)
    if lx is None: lx=scx-(lb[0]+ (lb[2]-lb[0])*0.20)
    ly=sb[3]*0+ -( (sb[3]-sb[1]) - (lb[3]-lb[1]) )/2*0   # same baseline
    lb2=path_bounds('L',PF,wl,ls,x=lx)
    X0=min(sb[0],lb2[0]); X1=max(sb[2],lb2[2]); Y0=min(sb[1],lb2[1]); Y1=max(sb[3],lb2[3])
    sc=box*0.86/max(X1-X0,Y1-Y0); tx=box/2-(X0+X1)/2*sc; ty=box/2-(Y0+Y1)/2*sc
    dS,_=text_path('S',PFI,ws,ss); dL,_=text_path('L',PF,wl,ls,x=lx)
    H=Y1-Y0; defs=''; kS=''; kL=''; prev=Y0-50
    for i,(front,frac) in enumerate(bands):
        y1=Y0+H*frac if frac<1 else Y1+50
        defs+=f'<clipPath id="{uid}b{i}"><rect x="{X0-50}" y="{prev}" width="{X1-X0+100}" height="{y1-prev}"/></clipPath>'
        ko=lambda d: f'<path d="{d}" fill="#000" stroke="#000" stroke-width="{gap/sc}" stroke-linejoin="round" clip-path="url(#{uid}b{i})"/>'
        if front=='L': kS+=ko(dL)
        else: kL+=ko(dS)
        prev=y1
    M=lambda id_,k: f'<mask id="{id_}" maskUnits="userSpaceOnUse" x="{X0-60}" y="{Y0-60}" width="{X1-X0+120}" height="{Y1-Y0+120}"><rect x="{X0-60}" y="{Y0-60}" width="{X1-X0+120}" height="{Y1-Y0+120}" fill="#fff"/>{k}</mask>'
    return (f'<g transform="translate({tx:.2f},{ty:.2f}) scale({sc:.4f})"><defs>{defs}{M(uid+"mS",kS)}{M(uid+"mL",kL)}</defs>'
            f'<path d="{dS}" fill="{fill}" mask="url(#{uid}mS)"/><path d="{dL}" fill="{fill}" mask="url(#{uid}mL)"/></g>')
def sealed(uid,fill=N,box=300,inner=.70):
    R=box/2-1; m=monogram(uid,fill,box=box*inner)
    o=box*(1-inner)/2
    return f'<path fill-rule="evenodd" fill="{fill}" d="{ring(box/2,box/2,R,box*.05,box*.008)}"/><g transform="translate({o},{o-box*.015})">{m}</g>'
if __name__=='__main__':
    s='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="620"><rect width="1600" height="620" fill="#F3ECDC"/>'
    for i,f in enumerate([0.05,0.2,0.35]):
        sb=path_bounds('S',PFI,520,240); lb=path_bounds('L',PF,520,200)
        lx=(sb[0]+sb[2])/2-(lb[0]+(lb[2]-lb[0])*f)
        s+=f'<g transform="translate({30+i*320},20)"><rect width="300" height="300" fill="none" stroke="#ddd"/>{monogram("v"+str(i),lx=lx)}</g>'
    s+=f'<g transform="translate(1000,10)">{sealed("s1")}</g>'
    s+=f'<rect x="1000" y="340" width="260" height="260" fill="{N}"/><g transform="translate(1030,370) scale(.67)">{sealed("s2",fill=B)}</g>'
    s+=f'<g transform="translate(1300,360) scale(.25)">{sealed("s3")}</g><g transform="translate(1400,380) scale(.12)">{sealed("s4")}</g><g transform="translate(1460,390) scale(.06)">{sealed("s5")}</g>'
    s+=f'<g transform="translate(60,360)"><g transform="scale(.75)">{monogram("w",fill=N)}</g></g>'
    open('mono3.svg','w').write(s+'</svg>')
