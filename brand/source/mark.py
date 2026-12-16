import math,sys
sys.path.insert(0,'/tmp/claude-0/s/142778881203/scratchpad/brand')
from typo import text_path
NAVY='#1E2C4A'; BONE='#EAE0CE'; CAMEL='#A98C66'; INK='#141A24'
CG='CormorantGaramond-VF.ttf'; CGI='CormorantGaramond-Italic-VF.ttf'; JO='Jost-VF.ttf'
def mark_d(R=64, off=19, r=37, base_dy=12, cx=100, cy=100):
    """Horizon mark in a 200 box. crescent circle centre (cx,cy); sun dome base at tipsY+base_dy"""
    h=off/2; dx=math.sqrt(R*R-h*h); yi=cy-h
    cres=f"M{cx-dx:.2f},{yi:.2f}A{R},{R} 0 1 0 {cx+dx:.2f},{yi:.2f}A{R},{R} 0 0 1 {cx-dx:.2f},{yi:.2f}Z"
    by=yi+base_dy
    dome=f"M{cx-r:.2f},{by:.2f}A{r},{r} 0 0 1 {cx+r:.2f},{by:.2f}Z"
    return cres+dome
def mark_bbox(R=64, off=19, r=37, base_dy=12, cx=100, cy=100):
    yi=cy-off/2; return (cx-R, yi+base_dy-r, cx+R, cy+R)
