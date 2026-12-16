import math
from typo import text_path
N='#1E2C4A'; B='#EAE0CE'; C='#A98C66'
PF='PlayfairDisplay-VF.ttf'; PFI='PlayfairDisplay-Italic-VF.ttf'
def ring(cx,cy,R,thick_bottom,thin_top):
    # outer circle (cx,cy,R); inner circle radius r offset up so bottom wall=thick, top wall=thin
    r=R-(thick_bottom+thin_top)/2; icy=cy-(thick_bottom-thin_top)/2
    return f'M{cx-R},{cy}a{R},{R} 0 1 0 {2*R},0a{R},{R} 0 1 0 {-2*R},0Z M{cx-r},{icy}a{r},{r} 0 1 1 {2*r},0a{r},{r} 0 1 1 {-2*r},0Z'
def monogram(uid='m',fill=N,gap=8,split=None,P=None):
    P=P or dict(sx=-4,sy=258,ss=232,lx=82,ly=246,ls=200,ws=500,wl=500)
    dS,_=text_path('S',PFI,P['ws'],P['ss'],x=P['sx'],y=P['sy']); dL,_=text_path('L',PF,P['wl'],P['ls'],x=P['lx'],y=P['ly'])
    sp=split if split is not None else 150
    k=lambda d,id_: f'<path d="{d}" fill="#000" stroke="#000" stroke-width="{gap}" stroke-linejoin="round" clip-path="url(#{id_})"/>'
    return (f'<defs><clipPath id="{uid}top"><rect x="-200" y="-200" width="800" height="{sp+200}"/></clipPath>'
            f'<clipPath id="{uid}bot"><rect x="-200" y="{sp}" width="800" height="800"/></clipPath>'
            f'<mask id="{uid}mS" maskUnits="userSpaceOnUse" x="-200" y="-200" width="800" height="800"><rect x="-200" y="-200" width="800" height="800" fill="#fff"/>{k(dL,uid+"bot")}</mask>'
            f'<mask id="{uid}mL" maskUnits="userSpaceOnUse" x="-200" y="-200" width="800" height="800"><rect x="-200" y="-200" width="800" height="800" fill="#fff"/>{k(dS,uid+"top")}</mask></defs>'
            f'<path d="{dS}" fill="{fill}" mask="url(#{uid}mS)"/><path d="{dL}" fill="{fill}" mask="url(#{uid}mL)"/>')
if __name__=='__main__':
    s='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="560"><rect width="1600" height="560" fill="#F3ECDC"/>'
    # bare
    s+=f'<g transform="translate(40,60)">{monogram("a")}<rect x="0" y="0" width="300" height="300" fill="none" stroke="#ccc"/></g>'
    for i,sp in enumerate([120,170]):
        s+=f'<g transform="translate({380+i*340},60)">{monogram("b"+str(i),split=sp)}</g>'
    # ringed
    s+=f'<g transform="translate(1080,30)"><path fill-rule="evenodd" fill="{N}" d="{ring(160,160,158,16,2.2)}"/><g transform="translate(22,6) scale(.9)">{monogram("c")}</g></g>'
    s+=f'<rect x="1080" y="380" width="160" height="160" fill="{N}"/><g transform="translate(1090,390) scale(.44)"><path fill-rule="evenodd" fill="{B}" d="{ring(160,160,158,16,2.2)}"/><g transform="translate(22,6) scale(.9)">{monogram("d",fill=B)}</g></g>'
    s+=f'<g transform="translate(1300,400) scale(.2)"><path fill-rule="evenodd" fill="{N}" d="{ring(160,160,158,16,2.2)}"/><g transform="translate(22,6) scale(.9)">{monogram("e")}</g></g>'
    s+=f'<g transform="translate(1400,420) scale(.1)"><path fill-rule="evenodd" fill="{N}" d="{ring(160,160,158,16,3)}"/><g transform="translate(22,6) scale(.9)">{monogram("f",gap=12)}</g></g>'
    open('mono2.svg','w').write(s+'</svg>')
