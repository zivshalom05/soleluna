from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F='/tmp/claude-0/s/142778881203/scratchpad/fonts/'
_cache={}
def font(name,wght):
    k=(name,wght)
    if k not in _cache:
        f=TTFont(F+name)
        if 'fvar' in f:
            ax={'wght':wght}
            if any(a.axisTag=='opsz' for a in f['fvar'].axes): ax['opsz']=96
            f=instantiateVariableFont(f,ax,inplace=False)
        _cache[k]=f
    return _cache[k]
def text_path(txt,name,wght,size,x=0,y=0,track=0.0,anchor='start',kern=None):
    """returns (svg path d, width). y is baseline. track in em."""
    f=font(name,wght); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    s=size/upm; kern=kern or {}
    names=[cmap[ord(c)] for c in txt]
    adv=[gs[n].width*s for n in names]
    total=sum(adv)+track*size*(len(txt)-1)+sum(kern.get(i,0)*size for i in range(len(txt)))
    if anchor=='middle': x-=total/2
    elif anchor=='end': x-=total
    pen=SVGPathPen(gs); cx=x
    for i,(n,a) in enumerate(zip(names,adv)):
        cx+=kern.get(i,0)*size
        gs[n].draw(TransformPen(pen,(s,0,0,-s,cx,y)))
        cx+=a+track*size
    return pen.getCommands(),total
def glyph_bounds(ch,name,wght):
    f=font(name,wght); gs=f.getGlyphSet(); n=f.getBestCmap()[ord(ch)]
    bp=BoundsPen(gs); gs[n].draw(bp); return bp.bounds, f['head'].unitsPerEm
def path_bounds(txt,name,wght,size,x=0,y=0):
    from fontTools.pens.boundsPen import BoundsPen
    f=font(name,wght); gs=f.getGlyphSet(); n=f.getBestCmap()[ord(txt)]; s=size/f['head'].unitsPerEm
    bp=BoundsPen(gs); gs[n].draw(TransformPen(bp,(s,0,0,-s,x,y))); return bp.bounds
