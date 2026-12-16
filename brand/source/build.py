import os,json
from words import *
from typo import text_path
MP=dict(R=64,off=23,r=39,base_dy=14)
MD=mark_d(**MP); MB=mark_bbox(**MP)   # x0,y0,x1,y1
OUT='/home/user/soleluna/brand/logo'
os.makedirs(OUT+'/svg',exist_ok=True); os.makedirs(OUT+'/png',exist_ok=True)
COL={'navy':(NAVY,CAMEL),'bone':(BONE,'#C8B596'),'black':('#000','#000'),'white':('#fff','#fff'),'navy-mono':(NAVY,NAVY)}
WS=100; CAP=63.5   # wordmark size, approx cap height of Cormorant @100
def symbol_at(x,y,h,fill):
    s=h/(MB[3]-MB[1]); return f'<path fill="{fill}" transform="translate({x-MB[0]*s:.2f},{y-MB[1]*s:.2f}) scale({s:.4f})" d="{MD}"/>', (MB[2]-MB[0])*s
def word_parts(x,y,size,fill,amp_fill,anchor='middle',track=.22,weight=520):
    d1,w1=text_path('SOLE',CG,weight,size,track=track)
    da,wa=text_path('&',CGI,weight+40,size*1.04)
    d2,w2=text_path('LUNA',CG,weight,size,track=track)
    gap=size*track*1.55; tot=w1+gap+wa+gap+w2
    x0=x-tot/2 if anchor=='middle' else x
    g=(f'<g fill="{fill}"><path transform="translate({x0:.2f},{y})" d="{d1}"/>'
       f'<path fill="{amp_fill}" transform="translate({x0+w1+gap:.2f},{y})" d="{da}"/>'
       f'<path transform="translate({x0+w1+gap+wa+gap:.2f},{y})" d="{d2}"/></g>')
    return g,tot
def tagline(x,y,size,fill,anchor='middle',txt='NATURALLY COMFORTABLE'):
    d,w=text_path(txt,JO,420,size,x=x,y=y,track=.42,anchor=anchor); return f'<path fill="{fill}" d="{d}"/>',w
def svgdoc(w,h,body,pad):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {w+2*pad:.1f} {h+2*pad:.1f}" width="{w+2*pad:.0f}" height="{h+2*pad:.0f}">{body}</svg>'
def lockups(c):
    f,a=COL[c]; L={}
    # symbol
    sh=200; s,sw=symbol_at(0,0,sh,f); L['symbol']=svgdoc(sw,sh,s,sh*.12)
    # wordmark
    g,tw=word_parts(0,CAP,WS,f,a,anchor='start'); L['wordmark']=svgdoc(tw,CAP,g,CAP*.6)
    # stacked primary (symbol + wordmark + tagline)
    g,tw=word_parts(0,0,WS,f,a,anchor='start')
    symh=CAP*1.95; s,sw=symbol_at(0,0,symh,f)
    gap=CAP*0.95; ty=symh+gap+CAP; tsz=WS*.165
    tg,tgw=tagline(tw/2,ty+CAP*.62+tsz*.72,tsz,a if c not in('navy-mono',) else f)
    body=f'<g transform="translate({(tw-sw)/2:.2f},0)">{s}</g><g transform="translate(0,{ty:.2f})">{g}</g>'
    L['primary']=svgdoc(tw,ty+CAP*.62+tsz*.72,body+tg,CAP*.7)
    L['stacked']=svgdoc(tw,ty,body,CAP*.7)   # no tagline
    # horizontal
    symh=CAP*1.5; s,sw=symbol_at(0,0,symh,f); gx=sw+CAP*.75
    g,tw=word_parts(gx,0,WS,f,a,anchor='start')
    oy=(symh-CAP)/2+CAP*0.06
    body=s+f'<g transform="translate(0,{oy+CAP:.2f})">{g}</g>'
    L['horizontal']=svgdoc(gx+tw,symh,body,CAP*.6)
    return L
def main():
  for c in COL:
    for k,v in lockups(c).items():
        open(f'{OUT}/svg/soleluna-{k}-{c}.svg','w').write(v)
# app icon / favicon
def icon(size=512,bg=NAVY,fg=BONE,rad=0,k=.42):
    h=size*k; s,sw=symbol_at((size-(MB[2]-MB[0])*h/(MB[3]-MB[1]))/2,(size-h)/2+size*.01,h,fg)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}"><rect width="{size}" height="{size}" rx="{rad}" fill="{bg}"/>{s}</svg>'
if __name__=='__main__':
  main()
  open(f'{OUT}/svg/soleluna-icon-navy.svg','w').write(icon())
  open(f'{OUT}/svg/soleluna-icon-bone.svg','w').write(icon(bg=BONE,fg=NAVY))
  open(f'{OUT}/svg/favicon.svg','w').write(icon(rad=96,k=.56))
  json.dump({'mark_d':MD,'mark_bbox':MB},open('markdata.json','w'))
