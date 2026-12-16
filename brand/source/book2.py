import json,sys
from build2 import mono_box, seal, badge, N as NAVY, B as BONE, C as CAMEL
from mono3 import ring
import itertools
_u=itertools.count()
R='/home/user/soleluna/brand/logo/svg/'
import re
def f(n): return re.sub(r' width="[\d.]+" height="[\d.]+"',' width="100%"',open(R+n).read(),count=1)
def sym(fill,cls='',style=''):
    return f'<svg class="{cls}" style="{style}" viewBox="0 0 300 300">{mono_box(fill,"k"+str(next(_u)))}</svg>'
def sealsvg(fill,style=''): return f'<svg style="{style}" viewBox="0 0 300 300">{seal(fill,"q"+str(next(_u)))}</svg>'
def badgesvg(fill,style=''): return f'<svg style="{style}" viewBox="0 0 400 400">{badge(fill,"r"+str(next(_u)))}</svg>'
IMG='../../img/'   # relative from brand/brand-book.html? brand/ -> ../img
IMG='../img/'
PAPER='#F3ECDC'; INK='#141A24'; CLAY='#6E5742'; TAUPE='#C8B596'
construction=f'''<svg viewBox="-20 -20 340 340" class="constr">
<g fill="none" stroke="{CAMEL}" stroke-width=".8" stroke-dasharray="3 2.5">
<circle cx="150" cy="150" r="149.5"/><circle cx="150" cy="143.85" r="137.15"/>
<line x1="-20" y1="108" x2="320" y2="108"/><line x1="-20" y1="186" x2="320" y2="186"/></g>
{seal(NAVY,"cons")}
<g font-family="Jost" font-size="8" fill="{CAMEL}" letter-spacing=".6"><text x="-16" y="104">L OVER S</text><text x="-16" y="146">S OVER L</text><text x="-16" y="200">L OVER S</text>
<text x="210" y="-6">MOON · OFFSET RING</text></g></svg>'''
tee='M120,22 C150,44 250,44 280,22 L372,58 L402,150 L344,172 L332,140 L334,432 L66,432 L68,140 L56,172 L-2,150 L28,58 Z'
def teesvg(color,inner):
    return f'''<svg viewBox="-10 0 420 450" class="tee"><defs><linearGradient id="tg{color[1:]}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".07"/><stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".08"/></linearGradient></defs>
<path d="{tee}" fill="{color}"/><path d="{tee}" fill="url(#tg{color[1:]})"/><path d="M150,26 Q200,66 250,26" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="4"/>
<path d="M68,140 L56,172 M332,140 L344,172" stroke="#000" stroke-opacity=".1" stroke-width="2"/>{inner}</svg>'''
def mark_at(x,y,h,fill): return f'<g transform="translate({x-h/2},{y-h/2}) scale({h/300})">{mono_box(fill,"t"+str(next(_u)))}</g>'
def emb(fill): return f'<svg class="emb" viewBox="0 0 300 300">{mono_box(fill,"e"+str(next(_u)))}</svg>'
wm_bone=f('soleluna-wordmark-bone.svg'); wm_navy=f('soleluna-wordmark-navy.svg')
pri_navy=f('soleluna-primary-navy.svg'); pri_bone=f('soleluna-primary-bone.svg')
hor_navy=f('soleluna-horizontal-navy.svg'); hor_bone=f('soleluna-horizontal-bone.svg')
st_bone=f('soleluna-stacked-bone.svg'); st_navy=f('soleluna-stacked-navy.svg')
hor_mono=f('soleluna-horizontal-navy-mono.svg')
def sw(name,hexv,rgb,role,dark=False,extra=''):
    return f'<div class="sw" style="background:{hexv};color:{"#EAE0CE" if dark else "#141A24"}"><b>{name}</b><span>{role}</span><code>{hexv}<br>RGB {rgb}{extra}</code></div>'
html=f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>sole&amp;luna — ספר מותג</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;600&family=Playfair+Display:ital,wght@0,500;1,500&family=Frank+Ruhl+Libre:wght@400;500&family=Jost:wght@400;500&display=swap" rel="stylesheet">
<style>
@font-face{{font-family:Assistant;src:url(file:///tmp/claude-0/s/142778881203/scratchpad/fonts/Assistant-VF.ttf)}}
@font-face{{font-family:Jost;src:url(file:///tmp/claude-0/s/142778881203/scratchpad/fonts/Jost-VF.ttf)}}
@font-face{{font-family:"Playfair Display";src:url(file:///tmp/claude-0/s/142778881203/scratchpad/fonts/PlayfairDisplay-VF.ttf)}}
@font-face{{font-family:"Playfair Display";font-style:italic;src:url(file:///tmp/claude-0/s/142778881203/scratchpad/fonts/PlayfairDisplay-Italic-VF.ttf)}}
@font-face{{font-family:"Frank Ruhl Libre";src:url(file:///tmp/claude-0/s/142778881203/scratchpad/fonts/FrankRuhlLibre-VF.ttf)}}
@page{{size:1600px 1000px;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#cfc6b4;font-family:Assistant,sans-serif;color:{INK};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:1600px;height:1000px;position:relative;overflow:hidden;background:{PAPER};margin:0 auto 24px;page-break-after:always;break-after:page;padding:90px 110px}}
@media print{{body{{background:none}}.pg{{margin:0}}}}
.navy{{background:{NAVY};color:{BONE}}}
.folio{{position:absolute;bottom:44px;left:110px;right:110px;display:flex;justify-content:space-between;font-family:Jost;font-size:12px;letter-spacing:.35em;text-transform:uppercase;opacity:.55;direction:ltr}}
.eyebrow{{font-family:Jost;font-size:13px;letter-spacing:.42em;text-transform:uppercase;color:{CAMEL};direction:ltr;text-align:right;margin-bottom:22px}}
h1{{font-family:"Frank Ruhl Libre";font-weight:500;font-size:64px;line-height:1.05;margin-bottom:26px}}
h2{{font-family:"Frank Ruhl Libre";font-weight:500;font-size:28px;margin-bottom:10px}}
p{{font-size:20px;line-height:1.65;font-weight:400;max-width:560px}}
.small{{font-size:15px;line-height:1.6;opacity:.8}}
.cap{{font-family:Jost;font-size:12px;letter-spacing:.3em;text-transform:uppercase;opacity:.6;direction:ltr;margin-top:14px}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:60px;height:100%}}
.c{{display:grid;place-items:center}}
svg{{display:block}}
.tile{{display:grid;place-items:center;position:relative}}
.tile .cap{{position:absolute;bottom:18px;right:24px;margin:0}}
.sw{{padding:28px;display:flex;flex-direction:column;justify-content:flex-end;gap:6px}}
.sw b{{font-family:Jost;font-weight:500;letter-spacing:.25em;text-transform:uppercase;font-size:15px;direction:ltr;text-align:right}}
.sw span{{font-size:15px;opacity:.8}} .sw code{{font-family:Jost;font-size:13px;letter-spacing:.08em;direction:ltr;text-align:right;opacity:.85;line-height:1.6}}
.card{{width:510px;height:330px;border-radius:6px;box-shadow:0 30px 60px -20px rgba(20,26,36,.45),0 2px 6px rgba(20,26,36,.15);position:absolute}}
.emb{{position:absolute;filter:drop-shadow(0 .6px .4px rgba(0,0,0,.45)) drop-shadow(0 -.4px .3px rgba(255,255,255,.25))}}
.photo{{position:relative;overflow:hidden}} .photo img{{width:100%;height:100%;object-fit:cover;display:block}}
.dont{{display:grid;grid-template-rows:1fr auto;gap:12px}} .dont .box{{overflow:hidden;background:#fff;display:grid;place-items:center;position:relative;height:200px}}
.dont .box::after{{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - 1px),#B4533B calc(50% - 1px),#B4533B calc(50% + 1px),transparent calc(50% + 1px));opacity:.6}}
</style></head><body>

<!-- 1 COVER -->
<section class="pg navy c" style="padding:0">
  <div style="width:720px">{pri_bone}</div>
  <div class="folio" style="color:{BONE}"><span>Brand Identity · 2026</span><span>sole &amp; luna</span><span>ספר מותג · גרסה 1.0</span></div>
</section>

<!-- 2 REFERENCES -->
<section class="pg">
 <div class="eyebrow">01 — References</div><h1>ללמוד מהבתים הגדולים.</h1>
 <p style="max-width:900px">לא מעתיקים — לומדים את העקרונות. מותגי ה-Quiet Luxury שמובילים את הקטגוריה של פשתן וריזורט בנויים על שלוש שכבות זהות:</p>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:56px">
  <div style="border-top:1px solid {NAVY};padding-top:26px"><div style="font-family:'Playfair Display';font-size:34px;letter-spacing:.14em;direction:ltr;text-align:right">WORDMARK</div><div class="cap" style="margin:8px 0 18px">Loro Piana · The Row · Celine</div><p class="small">שם המותג באותיות סריף מדויקות, עם ריווח שכוונן ידנית בין כל זוג אותיות. השם הוא הלוגו — בלי אייקון מצויר.</p></div>
  <div style="border-top:1px solid {NAVY};padding-top:26px"><div style="font-family:'Playfair Display';font-style:italic;font-size:34px;direction:ltr;text-align:right">Monogram</div><div class="cap" style="margin:8px 0 18px">Loewe · Fendi · Chanel</div><p class="small">ראשי תיבות שזורים זה בזה — הסמל שעובר לרקמה, לכפתורים, לתוויות ולאריזה. מזוהה בלי לקרוא מילה.</p></div>
  <div style="border-top:1px solid {NAVY};padding-top:26px"><div style="font-family:Jost;font-size:22px;letter-spacing:.4em;direction:ltr;text-align:right;padding-top:10px">SEAL</div><div class="cap" style="margin:16px 0 18px">Casablanca · Vilebrequin · Ralph Lauren</div><p class="small">חותם עגול עם טקסט מסביב — לתגיות, מדבקות, חותמות שעווה והטבעה על אריזות.</p></div>
 </div>
 <div class="folio"><span>02</span><span>sole &amp; luna</span><span>References</span></div>
</section>

<section class="pg">
 <div class="grid2">
  <div style="padding-top:40px">
   <div class="eyebrow">02 — The Concept</div>
   <h1>הירח מחבק, הבד נשזר.</h1>
   <p>S של sole (השמש) נטויה ונעה, L של luna (הירח) זקופה ויציבה. הן נשזרות זו בזו פעם מעל ופעם מתחת — בדיוק כמו חוטי שתי וערב באריג פשתן.</p>
   <p style="margin-top:18px">סביבן טבעת סהר: שני מעגלים בהסטה, דקה כחוט בראש ומלאה בתחתית — הירח שמחבק את השמש, באותה ניגודיות עבה-דקה של אותיות ה-Didone בשם.</p>
  </div>
  <div class="c" style="background:{BONE};margin:-90px 0 -90px -110px">{sealsvg(NAVY,"width:440px")}</div>
 </div>
 <div class="folio"><span>03</span><span>sole &amp; luna</span><span>Concept</span></div>
</section>

<!-- 3 LOGO SYSTEM -->
<section class="pg" style="padding:0;display:grid;grid-template-columns:1.25fr 1fr;grid-template-rows:1fr 1fr">
  <div class="tile" style="grid-row:span 2;background:{PAPER}"><div style="width:560px">{pri_navy}</div><div class="cap">Primary · לוגו ראשי</div>
   <div style="position:absolute;top:80px;right:100px"><div class="eyebrow">03 — Logo System</div></div></div>
  <div class="tile" style="background:#fff"><div style="width:520px">{hor_navy}</div><div class="cap">Horizontal · אופקי — אתר, כותרות, חשבוניות</div></div>
  <div style="display:grid;grid-template-columns:1fr 1fr">
    <div class="tile navy">{sym(BONE,style="width:170px")}<div class="cap">Monogram · מונוגרמה</div></div>
    <div class="tile" style="background:{BONE}">{badgesvg(NAVY,"width:230px")}<div class="cap">Seal · חותם</div></div>
  </div>
</section>

<!-- 4 CONSTRUCTION -->
<section class="pg">
 <div class="grid2" style="grid-template-columns:1fr 1.2fr">
  <div>
   <div class="eyebrow">04 — Construction &amp; Clear Space</div>
   <h1>שזירה, לא הדבקה.</h1>
   <p>המונוגרמה מחולקת לשלוש רצועות: L מעל S, S מעל L, ושוב L מעל S — עם רווח חיתוך אחיד ביניהן. הטבעת היא שני מעגלים בהסטה אנכית. הכול נבנה בגאומטריה מדויקת, כך שהקובץ נקי ברקמה, בהטבעה ובחריטה.</p>
   <h2 style="margin-top:40px">מרחב נשימה</h2>
   <p class="small">סביב הלוגו נשמר שטח ריק בגובה X — גובה האות L במונוגרמה. שום טקסט, קצה או גרפיקה לא נכנסים לתחום הזה.</p>
   <h2 style="margin-top:30px">גודל מינימלי</h2>
   <p class="small">מונוגרמה: 7 מ״מ / 20px · חותם: 18 מ״מ / 64px · לוגו אופקי: 35 מ״מ / 140px · לוגו ראשי: 30 מ״מ / 150px.</p>
  </div>
  <div style="display:grid;grid-template-rows:1.25fr 1fr;gap:30px">
   <div class="c" style="background:#fff">{construction.replace('class="constr"','style="width:360px"')}</div>
   <div class="c" style="background:#fff;position:relative">
     <div style="position:relative;padding:44px;outline:1px dashed {CAMEL}"><div style="width:380px">{hor_navy}</div>
       <span style="position:absolute;top:8px;right:50%;font-family:Jost;font-size:13px;color:{CAMEL}">X</span>
       <span style="position:absolute;bottom:8px;right:50%;font-family:Jost;font-size:13px;color:{CAMEL}">X</span>
       <span style="position:absolute;top:45%;left:14px;font-family:Jost;font-size:13px;color:{CAMEL}">X</span>
       <span style="position:absolute;top:45%;right:14px;font-family:Jost;font-size:13px;color:{CAMEL}">X</span></div>
   </div>
  </div>
 </div>
 <div class="folio"><span>04</span><span>sole &amp; luna</span><span>Construction</span></div>
</section>

<!-- 5 COLOR -->
<section class="pg" style="display:grid;grid-template-rows:auto 1fr;gap:40px">
 <div><div class="eyebrow">05 — Colour</div><h1 style="margin:0">צבעי האופק.</h1></div>
 <div style="display:grid;grid-template-columns:2.2fr 1.6fr 1fr 1fr 1fr;gap:0">
  {sw("Dusk Navy","#1E2C4A","30 44 74","צבע ראשי — לוגו, טקסט, רקעים",True,"<br>Pantone ≈ 533 C")}
  {sw("Bone","#EAE0CE","234 224 206","רקע ראשי, לוגו על כהה")}
  {sw("Camel","#A98C66","169 140 102","האמפרסנד, הדגשות")}
  {sw("Paper","#F3ECDC","243 236 220","משטחים, כרטיסים").replace("class=\"sw\" style=\"","class=\"sw\" style=\"box-shadow:inset 0 0 0 1px rgba(20,26,36,.12);")}
  {sw("Clay","#6E5742","110 87 66","משני — אריזה, תוויות",True)}
 </div>
 <p class="small" style="max-width:none">יחס שימוש מומלץ: 60% Bone/Paper · 30% Navy · 10% Camel. גווני Pantone ו-CMYK יש לאשר מול הגהת דפוס/דוגמית רקמה — הבד (לייוסל-פשתן) משנה את הגוון.</p>
</section>

<!-- 6 TYPOGRAPHY -->
<section class="pg">
 <div class="eyebrow">06 — Typography</div>
 <div style="display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:70px;margin-top:20px">
  <div><div style="font-family:'Playfair Display';font-size:150px;line-height:1;direction:ltr;text-align:right;font-weight:500">Aa<i style="color:{CAMEL}">&amp;</i></div>
   <h2 style="margin-top:20px">Playfair Display</h2><p class="small">Didone של הלוגו וכותרות לטיניות. Medium, ריווח 0.16em באותיות גדולות. האמפרסנד באיטליק.</p>
   <div style="font-family:'Playfair Display';font-size:30px;letter-spacing:.16em;direction:ltr;text-align:right;margin-top:22px">RESORT · LINEN</div></div>
  <div><div style="font-family:'Frank Ruhl Libre';font-size:150px;line-height:1;font-weight:500">אב</div>
   <h2 style="margin-top:20px">Frank Ruhl Libre</h2><p class="small">כותרות עריכה בעברית. Medium, ריווח שורות הדוק.</p>
   <div style="font-family:'Frank Ruhl Libre';font-size:30px;margin-top:22px">נושם. קליל. מחויט.</div></div>
  <div><div style="font-family:Assistant;font-size:150px;line-height:1;font-weight:300">אב</div>
   <h2 style="margin-top:20px">Assistant · Jost</h2><p class="small">Assistant לגוף טקסט ולממשק בעברית. Jost באותיות גדולות במרווח רחב — לתוויות, תגיות וסלוגן.</p>
   <div style="font-family:Jost;font-size:16px;letter-spacing:.42em;margin-top:30px;direction:ltr;text-align:right;color:{CAMEL}">NATURALLY COMFORTABLE</div></div>
 </div>
<div style="position:absolute;left:110px;right:110px;bottom:110px;background:{NAVY};color:{BONE};padding:46px 56px;display:grid;grid-template-columns:1.4fr 1fr;gap:60px;align-items:end">
   <div><div class="eyebrow" style="margin-bottom:14px">Collection 01</div><div style="font-family:'Frank Ruhl Libre';font-size:64px;line-height:1.05">שמש, ירח, ופשתן.</div></div>
   <p style="font-size:17px;opacity:.85">בד לייוסל 70% ופשתן 30% — נושם ביום, מחזיק צורה בערב. גזרות נקיות שעוברות מהמשרד אל הריזורט בלי להחליף בגד.</p></div>
 <div class="folio"><span>06</span><span>sole &amp; luna</span><span>Typography</span></div>
</section>

<!-- 7 GARMENTS (real product photos) -->
<section class="pg" style="padding:0;display:grid;grid-template-columns:1fr 1fr 1.1fr">
  <div class="photo"><img src="{IMG}products/m-shirt-01-navy.webp">{emb(BONE).replace('class="emb"','class="emb" style="width:8%;left:62.6%;top:27.6%"')}</div>
  <div class="photo"><img src="{IMG}products/m-shirt-01-white.webp">{emb(NAVY).replace('class="emb"','class="emb" style="width:8%;left:62.6%;top:27.6%"')}</div>
  <div style="padding:90px 80px;display:flex;flex-direction:column;justify-content:center">
   <div class="eyebrow">07 — On the Garment</div><h1>רקמה שקטה.</h1>
   <p>המונוגרמה לבדה, רקומה בטון-על-טון קרוב, בגובה 16–20 מ״מ על הכיס או מעל הלב. בלי שם, בלי צעקה — מי שיודע, מזהה.</p>
   <p class="small" style="margin-top:20px">חוט Bone על Navy · חוט Navy על לבן ובז׳ · חוט Camel על Sage וחום. רקמה צפופה (satin stitch) — מתחת ל-12 מ״מ — לרקום את המונוגרמה בלי הטבעת.</p>
  </div>
</section>

<!-- 8 MERCH + LABELS -->
<section class="pg" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:40px;align-items:center">
  <div class="c">{teesvg(BONE, mark_at(225,92,26,NAVY))}<div class="cap">Tee · front — סמל בחזה</div></div>
  <div class="c">{teesvg(NAVY, f'<g transform="translate(95,150) scale(.62)">'+st_bone.replace('width="100%"','width="340" height="230"',1)+'</g>')}<div class="cap">Tee · back — לוגו בגב</div></div>
  <div style="display:grid;gap:50px;justify-items:center">
    <div style="position:relative;width:210px;height:340px;background:{NAVY};border-radius:4px;box-shadow:0 24px 40px -18px rgba(0,0,0,.5);display:grid;place-items:center;transform:rotate(-4deg)">
      <div style="position:absolute;top:22px;width:16px;height:16px;border-radius:50%;background:{PAPER};box-shadow:inset 0 1px 2px rgba(0,0,0,.4)"></div>
      <div style="position:absolute;top:-70px;left:50%;width:1.5px;height:100px;background:{CAMEL}"></div>
      <div style="width:150px;margin-top:10px">{st_bone}</div>
      <div style="position:absolute;bottom:26px;font-family:Jost;font-size:9px;letter-spacing:.3em;color:{TAUPE};direction:ltr">70% LYOCELL · 30% LINEN</div>
    </div>
    <div style="width:300px;height:78px;background:{BONE};display:grid;place-items:center;position:relative;box-shadow:0 10px 20px -10px rgba(0,0,0,.35);background-image:repeating-linear-gradient(90deg,rgba(0,0,0,.035) 0 1px,transparent 1px 3px)">
      <div style="position:absolute;inset:6px;border:1px dashed rgba(30,44,74,.35)"></div><div style="width:200px">{hor_mono}</div></div>
    <div class="cap" style="margin:0">Hang tag · Woven neck label</div>
  </div>
  <div class="folio"><span>08</span><span>sole &amp; luna</span><span>Merchandise &amp; Labels</span></div>
</section>

<!-- 9 BUSINESS CARDS -->
<section class="pg" style="background:#DCD2BF">
  <div class="eyebrow">08 — Stationery</div><h1>כרטיס ביקור.</h1>
  <p class="small">85×55 מ״מ · נייר כותנה 600 גר׳ · החותם בהטבעה עיוורת או בהדפסת חום-זהב (foil) ב-Camel.</p>
  <div class="card navy" style="left:180px;top:330px;transform:rotate(-6deg);display:grid;place-items:center">{sealsvg(BONE,"width:150px")}</div>
  <div class="card" style="left:560px;top:460px;transform:rotate(3deg);background:{PAPER};padding:42px 46px;display:flex;flex-direction:column;justify-content:space-between">
    <div style="width:250px;direction:ltr">{hor_navy}</div>
    <div style="display:flex;justify-content:space-between;align-items:flex-end">
      <div><div style="font-family:'Frank Ruhl Libre';font-size:24px">שם מלא</div><div style="font-size:14px;opacity:.7;margin-top:2px">מייסדת ומנהלת קריאייטיב</div></div>
      <div style="font-family:Jost;font-size:12px;letter-spacing:.12em;line-height:1.9;direction:ltr;text-align:left;color:{NAVY}">SOLELUNA.CO.IL<br>@SOLE.LUNA<br>+972 50 000 0000</div>
    </div>
  </div>
  <div class="card" style="left:1030px;top:250px;transform:rotate(-2deg);background:{BONE};display:grid;place-items:center">{badgesvg(NAVY,"width:190px")}</div>
  <div class="folio"><span>09</span><span>sole &amp; luna</span><span>Stationery</span></div>
</section>

<!-- 10 DIGITAL -->
<section class="pg" style="display:grid;grid-template-columns:1.7fr 1fr;gap:60px;align-items:center">
  <div style="border-radius:10px;overflow:hidden;box-shadow:0 30px 60px -25px rgba(0,0,0,.45);background:#fff">
    <div style="height:34px;background:#E5DED0;display:flex;align-items:center;gap:7px;padding:0 14px;direction:ltr"><i style="width:10px;height:10px;border-radius:50%;background:#C9BFAD"></i><i style="width:10px;height:10px;border-radius:50%;background:#C9BFAD"></i><i style="width:10px;height:10px;border-radius:50%;background:#C9BFAD"></i><span style="margin-left:20px;font-family:Jost;font-size:11px;opacity:.6">soleluna.co.il</span></div>
    <div style="height:70px;background:{PAPER};display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:0 30px;font-size:14px">
      <div style="display:flex;gap:26px">נשים <span>גברים</span> <span>הסיפור</span></div><div style="width:190px">{hor_navy}</div><div style="text-align:left;font-family:Jost;font-size:12px;letter-spacing:.2em">⌕ &nbsp; ♡ &nbsp; BAG (0)</div></div>
    <div class="photo" style="height:420px"><img src="{IMG}hero-beach.webp" style="object-position:center 40%">
      <div style="position:absolute;inset:0;background:linear-gradient(to top,rgba(20,26,36,.55),transparent 55%)"></div>
      <div style="position:absolute;bottom:40px;right:44px;color:{BONE}"><div style="font-family:'Frank Ruhl Libre';font-size:44px">מהמשרד ועד הריזורט.</div><div style="font-family:Jost;letter-spacing:.4em;font-size:12px;margin-top:10px;direction:ltr;text-align:right">NEW COLLECTION</div></div></div>
  </div>
  <div style="display:grid;gap:40px;justify-items:center">
    <div style="width:300px;background:#fff;border-radius:22px;padding:26px;box-shadow:0 20px 40px -22px rgba(0,0,0,.4)">
      <div style="display:flex;gap:18px;align-items:center;direction:ltr"><div style="width:84px;height:84px;border-radius:50%;background:{NAVY};display:grid;place-items:center">{sym(BONE,style="width:44px")}</div>
      <div style="font-family:Jost;font-size:14px;font-weight:500">sole.luna<div style="font-weight:400;opacity:.6;font-size:12px;margin-top:3px">Lyocell &amp; Linen · Israel</div></div></div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px;margin-top:18px">
        <div class="photo" style="aspect-ratio:1"><img src="{IMG}editorial-warm-women.webp"></div><div style="aspect-ratio:1;background:{NAVY};display:grid;place-items:center">{sym(BONE,style="width:36px")}</div><div class="photo" style="aspect-ratio:1"><img src="{IMG}fabric-closeup.webp"></div>
        <div style="aspect-ratio:1;background:{BONE};display:grid;place-items:center;padding:10px">{wm_navy}</div><div class="photo" style="aspect-ratio:1"><img src="{IMG}editorial-warm-men.webp"></div><div class="photo" style="aspect-ratio:1"><img src="{IMG}lifestyle.webp"></div></div></div>
    <div style="display:flex;gap:22px;align-items:flex-end">
      <img src="logo/favicon/favicon.svg" style="width:72px"><img src="logo/favicon/favicon.svg" style="width:32px"><img src="logo/favicon/favicon.svg" style="width:16px"></div>
    <div class="cap" style="margin:0">Instagram · Favicon · App icon</div>
  </div>
  <div class="folio"><span>10</span><span>sole &amp; luna</span><span>Digital</span></div>
</section>

<!-- 11 DON'TS -->
<section class="pg">
 <div class="eyebrow">09 — Misuse</div><h1>מה לא עושים.</h1>
 <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:26px;margin-top:40px">
  <div class="dont"><div class="box"><div style="width:220px;transform:scaleX(1.35)">{hor_navy}</div></div><p class="small">לא למתוח או לעוות</p></div>
  <div class="dont"><div class="box"><div style="width:220px;filter:hue-rotate(140deg) saturate(3)">{hor_navy}</div></div><p class="small">לא לשנות צבעים</p></div>
  <div class="dont"><div class="box"><div style="width:220px;transform:rotate(-14deg)">{hor_navy}</div></div><p class="small">לא לסובב</p></div>
  <div class="dont"><div class="box"><div style="width:220px;filter:drop-shadow(4px 5px 3px rgba(0,0,0,.6))">{hor_navy}</div></div><p class="small">בלי צללים ואפקטים</p></div>
  <div class="dont"><div class="box" style="background:url({IMG}lifestyle.webp) center/cover"><div style="width:220px">{hor_navy}</div></div><p class="small">לא על רקע עמוס</p></div>
 </div>
 <p style="margin-top:70px;max-width:900px">הלוגו מגיע כקבצים מוכנים בכל הצבעים. תמיד משתמשים בקובץ המקורי — לא מקלידים מחדש את השם בפונט.</p>
 <div class="folio"><span>11</span><span>sole &amp; luna</span><span>Misuse</span></div>
</section>

<section class="pg navy c"><div>{sealsvg(BONE,"width:150px;margin:0 auto 40px")}<div style="font-family:Jost;letter-spacing:.45em;font-size:14px;color:{TAUPE};text-align:center;direction:ltr">NATURALLY COMFORTABLE</div></div></section>
</body></html>'''
open('/home/user/soleluna/brand/brand-book.html','w').write(html)
