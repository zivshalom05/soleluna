import os,math,re
from typo import text_path, path_bounds
from mono3 import monogram, ring
N='#1E2C4A'; B='#EAE0CE'; C='#A98C66'; TAUPE='#C8B596'
PF='PlayfairDisplay-VF.ttf'; PFI='PlayfairDisplay-Italic-VF.ttf'; JO='Jost-VF.ttf'
OUT='/home/user/soleluna/brand/logo'
COL={'navy':(N,C),'navy-mono':(N,N),'bone':(B,TAUPE),'black':('#000','#000'),'white':('#fff','#fff')}
WS=100
CAPH=path_bounds('S',PF,500,WS)[3]-path_bounds('S',PF,500,WS)[1]
KERN={'LU':-0.012,'UN':0.004,'NA':-0.018}
def wordmark(fill,amp,x=0,y=0,size=WS,track=.16,w=500):
    out=''; cx=x
    def word(t):
        nonlocal out,cx
        for i,ch in enumerate(t):
            d,adv=text_path(ch,PF,w,size,x=cx,y=y); out+=f'<path d="{d}"/>'
            k=KERN.get(t[i:i+2],0) if i<len(t)-1 else 0
            cx+=adv+(track+k)*size if i<len(t)-1 else adv
    word('SOLE'); cx+=size*.36
    d,adv=text_path('&',PFI,w-60,size*1.0,x=cx,y=y); amp_p=f'<path fill="{amp}" d="{d}"/>'; cx+=adv+size*.36
    word('LUNA')
    return f'<g fill="{fill}">{out}{amp_p}</g>', cx-x
def mono_box(fill,uid,box=300): return monogram(uid,fill,box=box,gap=box*.032)
def seal(fill,uid,box=300):
    o=box*.15; return f'<path fill-rule="evenodd" fill="{fill}" d="{ring(box/2,box/2,box/2-.5,box*.05,box*.008)}"/><g transform="translate({o},{o-box*.012})">{monogram(uid,fill,box=box*.7,gap=box*.7*.032)}</g>'
def tag(fill,x,y,size,txt='NATURALLY COMFORTABLE',track=.42):
    d,w=text_path(txt,JO,420,size,x=x,y=y,track=track,anchor='middle'); return f'<path fill="{fill}" d="{d}"/>',w
def textarc(fill,cx,cy,r,size,txt,where='top',track=.34):
    from typo import font
    fo=font(JO,450); gs=fo.getGlyphSet(); cm=fo.getBestCmap(); sc=size/fo['head'].unitsPerEm
    cap=size*.7; advs=[gs[cm[ord(c)]].width*sc+size*track for c in txt]; advs[-1]-=size*track
    rr=r if where=='top' else r+cap; tot=sum(advs)
    out=[]
    if where=='top':
        a=-math.pi/2-(tot/rr)/2
        for ch,adv in zip(txt,advs):
            mid=a+(adv/2)/rr; d,gw=text_path(ch,JO,450,size)
            out.append(f'<path transform="translate({cx+rr*math.cos(mid):.2f},{cy+rr*math.sin(mid):.2f}) rotate({math.degrees(mid)+90:.2f}) translate({-gw/2:.2f},0)" d="{d}"/>'); a+=adv/rr
    else:
        a=math.pi/2+(tot/rr)/2
        for ch,adv in zip(txt,advs):
            mid=a-(adv/2)/rr; d,gw=text_path(ch,JO,450,size)
            out.append(f'<path transform="translate({cx+rr*math.cos(mid):.2f},{cy+rr*math.sin(mid):.2f}) rotate({math.degrees(mid)-90:.2f}) translate({-gw/2:.2f},0)" d="{d}"/>'); a-=adv/rr
    return f'<g fill="{fill}">{"".join(out)}</g>'
def badge(fill,uid,box=400):
    c=box/2; sz=box*.05; r=c*.80-sz*.35
    out=f'<path fill-rule="evenodd" fill="{fill}" d="{ring(c,c,c-.5,box*.022,box*.006)}"/><circle cx="{c}" cy="{c}" r="{c*.62}" fill="none" stroke="{fill}" stroke-width="{box*.0028}"/>'
    out+=textarc(fill,c,c,r,sz,'SOLE & LUNA','top',.42)+textarc(fill,c,c,r,sz,'LYOCELL & LINEN','bottom',.30)
    for sgn in (-1,1):
        x=c+sgn*(r+sz*.35); out+=f'<circle cx="{x:.2f}" cy="{c:.2f}" r="{box*.007}" fill="{fill}"/>'
    m=box*.42; out+=f'<g transform="translate({c-m/2},{c-m/2-box*.004})">{mono_box(fill,uid,m)}</g>'
    return out
def doc(w,h,body,pad): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad:.1f} {-pad:.1f} {w+2*pad:.1f} {h+2*pad:.1f}" width="{w+2*pad:.0f}" height="{h+2*pad:.0f}">{body}</svg>'
def build():
    os.makedirs(OUT+'/svg',exist_ok=True)
    for f in os.listdir(OUT+'/svg'): os.remove(OUT+'/svg/'+f)
    for c,(f,a) in COL.items():
        u=c.replace('-','')
        wm,ww=wordmark(f,a,y=CAPH); files={}
        files['wordmark']=doc(ww,CAPH,wm,CAPH*.6)
        files['monogram']=doc(300,300,mono_box(f,'m'+u),10)
        files['seal']=doc(300,300,seal(f,'s'+u),6)
        files['badge']=doc(400,400,badge(f,'b'+u),4)
        # primary: seal over wordmark + tagline
        sh=CAPH*2.9; wm2,_=wordmark(f,a,y=sh+CAPH*1.0+CAPH)
        tg,_=tag(a if c in('navy','bone') else f,ww/2,sh+CAPH*2+CAPH*.95,WS*.15)
        s=f'<g transform="translate({(ww-sh)/2:.2f},0) scale({sh/300:.4f})">{seal(f,"p"+u)}</g>'
        files['primary']=doc(ww,sh+CAPH*2+CAPH*.95+WS*.04,s+wm2+tg,CAPH*.8)
        files['stacked']=doc(ww,sh+CAPH*2,s+wm2,CAPH*.8)
        # horizontal: monogram | wordmark with hairline divider
        mh=CAPH*1.9; my=(CAPH-mh)/2; gx=mh+CAPH*.7
        wm3,_=wordmark(f,a,x=gx+CAPH*.7,y=CAPH)
        hb=f'<g transform="translate(0,{my:.2f}) scale({mh/300:.4f})">{mono_box(f,"h"+u)}</g><rect x="{gx:.2f}" y="{my+mh*.12:.2f}" width="{WS*.012:.2f}" height="{mh*.76:.2f}" fill="{a}"/>'+wm3
        files['horizontal']=doc(gx+CAPH*.7+ww,mh,f'<g transform="translate(0,{-my:.2f})">{hb}</g>',CAPH*.6)
        for k,v in files.items(): open(f'{OUT}/svg/soleluna-{k}-{c}.svg','w').write(v)
    def icon(bg,fg,rad=0,k=.62,size=512):
        m=size*k; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}"><rect width="{size}" height="{size}" rx="{rad}" fill="{bg}"/><g transform="translate({(size-m)/2},{(size-m)/2})">{mono_box(fg,"ic"+bg[1:],m)}</g></svg>'
    open(f'{OUT}/svg/soleluna-icon-navy.svg','w').write(icon(N,B))
    open(f'{OUT}/svg/soleluna-icon-bone.svg','w').write(icon(B,N))
    open(f'{OUT}/svg/favicon.svg','w').write(icon(N,B,rad=96,k=.74))
if __name__=='__main__': build(); print(len(os.listdir(OUT+'/svg')))
