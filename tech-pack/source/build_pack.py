import json, html
J = json.load(open('specs.json')); ST, G = J['STYLES'], J['g']
DATE, VER = '2026-12-16', 'v2.1'
e = html.escape
def fmt(v): return ('%g' % v) if isinstance(v, (int, float)) else e(str(v))
FLAG = {'': '', 'tbc': ' <span class="tbc">TBC 待确认</span>', 'measure': ' <span class="msr">TO MEASURE 待测量</span>'}

def pom_table(k):
    sp = ST[k]; rows = []
    for code, key, en, zh, he, vals, gr, tol, stt in sp['poms']:
        cells = ''.join(f'<td class="num{" base" if z == sp["base"] else ""}{" ph" if stt == "measure" else ""}">{"≈" if stt == "measure" else ""}{fmt(v)}</td>' for z, v in zip(sp['sizes'], vals))
        rows.append(f'<tr><td class="code">{code}</td><td class="pom"><b>{e(en)}</b>{FLAG[stt]}<br><span class="zh">{e(zh)}</span> <span class="he" dir="rtl">{e(he)}</span></td>{cells}<td class="num">{e(gr)}</td><td class="num">±{fmt(tol)}</td></tr>')
    head = ''.join(f'<th class="{"base" if z == sp["base"] else ""}">{z}{" ★" if z == sp["base"] else ""}</th>' for z in sp['sizes'])
    return f'<table class="spec compact"><thead><tr><th>POM</th><th>Point of measure 测量部位</th>{head}<th>Grade<br>档差</th><th>Tol.<br>公差</th></tr></thead><tbody>{"".join(rows)}</tbody></table>'

pages = []
def page(title, zh, style, sub, body, cls=''):
    n = len(pages) + 1
    pages.append(f'''<section class="page {cls}"><header><div class="brand">sole<span>&amp;</span>luna</div>
<div class="ttl"><h1>{e(title)} <span class="zh">{e(zh)}</span></h1><div class="sub">{e(sub)}</div></div>
<div class="meta"><div>Style 款号 <b>{style}</b></div><div>Version 版本 <b>{VER}</b> · {DATE}</div><div>Page 页 {n}</div></div></header>{body}</section>''')

VIEWS = [('front', 'Front', '正面'), ('back', 'Back', '背面'), ('left', 'Side', '侧面'), ('q_front', '3/4 front', '前45°'), ('q_back', '3/4 back', '后45°')]
def views(g): return '<div class="views">' + ''.join(f'<figure><img src="img/{g}_{v}.jpg"><figcaption>{a} <span class="zh">{b}</span></figcaption></figure>' for v, a, b in VIEWS) + '</div>'
def li(items): return '<ul>' + ''.join(f'<li><b>{e(a)}</b><br><span class="zh">{e(b)}</span></li>' for a, b in items) + '</ul>'
def bom(rows):
    body = ''.join(f'<tr><td>{e(a)}<br><span class="zh">{e(b)}</span></td><td>{e(c)}</td><td>{e(d)}</td><td class="num">{e(q)}</td><td>{"<span class=tbc>TBC</span>" if t else "✓"}</td></tr>' for a, b, c, d, q, t in rows)
    return f'<table class="bom"><thead><tr><th>Item 物料</th><th>Description 描述</th><th>Colour 颜色</th><th>Qty/pc 用量</th><th>Status</th></tr></thead><tbody>{body}</tbody></table>'

# ================= SVG diagrams =================
def zig(x0, x1, y, amp=4, n=10):
    pts = [f'{x0 + (x1 - x0) * i / n:.1f},{y + (amp if i % 2 else -amp):.1f}' for i in range(n + 1)]
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="#c0392b" stroke-width="1.6"/>'
def waist_svg(relaxed, stretched, zh=True):
    def band(y, w, label, lab2, gathered):
        x0 = 200 - w / 2; x1 = 200 + w / 2; ez = w * 0.24
        s = f'<rect x="{x0}" y="{y}" width="{w}" height="26" fill="#e9dfc8" stroke="#1b2233" stroke-width="1.2"/>'
        for a, b in ((x0, x0 + ez), (x1 - ez, x1)):
            s += f'<rect x="{a}" y="{y}" width="{b-a}" height="26" fill="#f6d9d3" stroke="#c0392b" stroke-dasharray="3 2"/>' + zig(a + 2, b - 2, y + 13, 5, 12 if gathered else 6)
            if gathered: s += ''.join(f'<line x1="{a + (b-a)*i/9:.1f}" y1="{y+2}" x2="{a + (b-a)*i/9:.1f}" y2="{y+24}" stroke="#8f8266" stroke-width=".7"/>' for i in range(1, 9))
        for lx in (200, 200 - w * 0.17, 200 + w * 0.17): s += f'<rect x="{lx-2.5}" y="{y-3}" width="5" height="32" fill="#d5c7a6" stroke="#1b2233" stroke-width=".8"/>'
        s += f'<line x1="{x0}" y1="{y+40}" x2="{x1}" y2="{y+40}" stroke="#1f4fd1" stroke-width="1.2"/><line x1="{x0}" y1="{y+35}" x2="{x0}" y2="{y+45}" stroke="#1f4fd1"/><line x1="{x1}" y1="{y+35}" x2="{x1}" y2="{y+45}" stroke="#1f4fd1"/>'
        s += f'<text x="200" y="{y+54}" text-anchor="middle" font-size="11" fill="#1f4fd1" font-weight="bold">{label}</text><text x="200" y="{y-9}" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#1b2233">{lab2}</text>'
        s += f'<text x="{x0+ez/2}" y="{y+68}" text-anchor="middle" font-size="8.5" fill="#c0392b">elastic 松紧</text><text x="{x1-ez/2}" y="{y+68}" text-anchor="middle" font-size="8.5" fill="#c0392b">elastic 松紧</text><text x="200" y="{y+68}" text-anchor="middle" font-size="8.5" fill="#5a6275">CB flat 后中平整</text>'
        return s
    return f'''<svg viewBox="0 0 400 222" class="diag">{band(26, 250, f"relaxed 放松 — total waist 腰围 {relaxed}", "① RELAXED 放松 — gathers at both back sides 两侧起碎褶", True)}
{band(140, 310, f"stretched 拉开 — total waist 腰围 {stretched}  (+{stretched-relaxed} cm)", "② STRETCHED 拉开 — elastic extends 松紧拉伸", False)}
</svg>'''
WB_SECTION = '''<svg viewBox="0 0 400 150" class="diag">
<text x="200" y="14" text-anchor="middle" font-size="10.5" font-weight="bold">TOP VIEW of waistband 腰头俯视图 — where the elastic sits 松紧位置</text>
<ellipse cx="200" cy="82" rx="150" ry="52" fill="none" stroke="#1b2233" stroke-width="7"/>
<path d="M 50 82 A 150 52 0 0 1 108 41" fill="none" stroke="#c0392b" stroke-width="7"/>
<path d="M 350 82 A 150 52 0 0 0 292 41" fill="none" stroke="#c0392b" stroke-width="7"/>
<circle cx="200" cy="134" r="5" fill="#5a4a35"/><line x1="200" y1="126" x2="200" y2="142" stroke="#fff" stroke-width="1"/>
<text x="200" y="108" text-anchor="middle" font-size="9">FRONT 前 — button + zip, flat 扣+拉链，平整</text>
<text x="200" y="62" text-anchor="middle" font-size="9">BACK 后 — CB flat 后中平整</text>
<text x="46" y="30" font-size="9" fill="#c0392b" font-weight="bold">ELASTIC 松紧 (left 左)</text><text x="262" y="30" font-size="9" fill="#c0392b" font-weight="bold">ELASTIC 松紧 (right 右)</text>
<text x="8" y="86" font-size="8.5">side 侧缝</text><text x="356" y="86" font-size="8.5">side 侧缝</text></svg>'''
def hem_svg(shorten=6):
    Wd = 84
    def wall(x, folded):
        s = f'<line x1="{x-12}" y1="170" x2="{x+Wd+12}" y2="170" stroke="#5a6275" stroke-dasharray="3 2"/>'
        if not folded:
            s += f'<line x1="{x}" y1="26" x2="{x}" y2="170" stroke="#1b2233" stroke-width="4"/><line x1="{x+Wd}" y1="26" x2="{x+Wd}" y2="170" stroke="#1b2233" stroke-width="4"/>'
            for xx, sg in ((x, 1), (x + Wd, -1)):
                s += f'<circle cx="{xx+sg*7}" cy="110" r="5" fill="#5a4a35" stroke="#000"/><path d="M {xx+sg*2} 168 q {sg*9} -8 0 -14" fill="none" stroke="#c0392b" stroke-width="2"/>'
            s += f'<line x1="{x-18}" y1="110" x2="{x-18}" y2="170" stroke="#1f4fd1"/><line x1="{x-23}" y1="110" x2="{x-13}" y2="110" stroke="#1f4fd1"/><line x1="{x-23}" y1="170" x2="{x-13}" y2="170" stroke="#1f4fd1"/><text x="{x-24}" y="143" text-anchor="end" font-size="10" fill="#1f4fd1" font-weight="bold">{2*shorten} cm</text>'
            s += f'<text x="{x+Wd/2}" y="96" text-anchor="middle" font-size="8.5">2 buttons 纽扣</text><text x="{x+Wd/2}" y="160" text-anchor="middle" font-size="8.5" fill="#c0392b">2 loops 扣袢</text><text x="{x+Wd/2}" y="184" text-anchor="middle" font-size="8.5" fill="#5a6275">hem edge 脚口边</text>'
            s += f'<text x="{x-6}" y="40" text-anchor="end" font-size="8" fill="#5a6275">inseam 内缝</text><text x="{x+Wd+6}" y="40" font-size="8" fill="#5a6275">outseam 外缝</text>'
        else:
            s += f'<path d="M {x} 26 L {x} 140 q 6 6 10 0 L {x+10} 110" fill="none" stroke="#1b2233" stroke-width="4"/><path d="M {x+Wd} 26 L {x+Wd} 140 q -6 6 -10 0 L {x+Wd-10} 110" fill="none" stroke="#1b2233" stroke-width="4"/>'
            s += f'<circle cx="{x+12}" cy="110" r="5" fill="#5a4a35" stroke="#c0392b" stroke-width="2"/><circle cx="{x+Wd-12}" cy="110" r="5" fill="#5a4a35" stroke="#c0392b" stroke-width="2"/>'
            s += f'<line x1="{x+Wd+20}" y1="143" x2="{x+Wd+20}" y2="170" stroke="#1f4fd1"/><line x1="{x+Wd+15}" y1="143" x2="{x+Wd+25}" y2="143" stroke="#1f4fd1"/><line x1="{x+Wd+15}" y1="170" x2="{x+Wd+25}" y2="170" stroke="#1f4fd1"/><text x="{x+Wd+28}" y="160" font-size="10" fill="#1f4fd1" font-weight="bold">-{shorten} cm</text>'
            s += f'<text x="{x+Wd/2}" y="92" text-anchor="middle" font-size="8.5" fill="#c0392b">loops on buttons</text><text x="{x+Wd/2}" y="102" text-anchor="middle" font-size="8.5" fill="#c0392b">袢扣上</text><text x="{x+Wd/2}" y="158" text-anchor="middle" font-size="8.5">new hem 新脚口</text><text x="{x+Wd/2}" y="184" text-anchor="middle" font-size="8.5" fill="#5a6275">original hem level 原脚口位置</text>'
        return s
    return f'''<svg viewBox="0 0 460 192" class="diag"><defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8z" fill="#b08a4a"/></marker></defs>
<text x="122" y="13" text-anchor="middle" font-size="10" font-weight="bold">① FULL LENGTH 全长</text><text x="342" y="13" text-anchor="middle" font-size="10" font-weight="bold">② HEM FOLDED UP INSIDE 向内折起</text>
<text x="230" y="24" text-anchor="middle" font-size="8" fill="#5a6275">cross-section through the leg 裤腿剖面</text>
{wall(80, False)}{wall(300, True)}<path d="M 205 100 L 255 100" stroke="#b08a4a" stroke-width="3" marker-end="url(#ar)"/></svg>'''

# ================= cover =================
pages.append(f'''<section class="page cover"><div class="brand big">sole<span>&amp;</span>luna</div>
<h1>Technical Package · 工艺单 (Tech Pack) — {VER}</h1>
<h2>4 styles: Women's shirt &amp; trousers · Men's shirt &amp; trousers &nbsp;<span class="zh">共4款：女装衬衫、女装长裤、男装衬衫、男装长裤</span></h2>
<div class="coverimgs"><img src="img/wshirt_q_front.jpg"><img src="img/wpants_q_front.jpg"><img src="img/mshirt_q_front.jpg"><img src="img/mpants_q_front.jpg"></div>
<table class="kv">
<tr><td>Styles 款号</td><td><b>SL-W-SH01</b> women's shirt 女衬衫 (XS–XL, sample S) · <b>SL-W-PT01</b> women's trousers 女裤 (XS–XL, sample L/EU42) · <b>SL-M-SH01</b> men's shirt 男衬衫 (S–XL, sample L) · <b>SL-M-PT01</b> men's trousers 男裤 (S–XL, sample L)</td></tr>
<tr><td>New in v2.1 更新</td><td>All 3D images re-made as real cloth-simulated 3D models (Blender); both trouser features are now shown in 3D — page 18. Measurements are unchanged from v2.0. <span class="zh">全部3D图改用真实布料模拟3D模型重新制作；长裤两项特殊设计以3D展示（第18页）。尺寸与v2.0一致。</span></td></tr>
<tr><td>New in v2.0 新增</td><td><b>①</b> Hidden expanding elastic waistband on BOTH trousers (replaces belt) 两款长裤均加暗藏松紧腰 · <b>②</b> Inside button to fold the leg up and shorten the length, on BOTH trousers 两款长裤均加裤脚内扣调节长度 · <b>③</b> Men's styles + women/men comparison 新增男装及男女对比 — see pages 15–20</td></tr>
<tr><td>Units 单位</td><td>cm, finished garment measurements, measured flat 成衣尺寸，平铺测量 (cm). ★ = measured sample size 样衣码</td></tr>
<tr><td>Legend 图例</td><td>no mark = given by brand 品牌提供 · <span class="tbc">TBC 待确认</span> = proposal, factory please confirm 建议值请确认 · <span class="msr">TO MEASURE 待测量</span> = not measured yet, value is a placeholder only — do NOT cut bulk from it 尚未测量，仅为占位值，不可用于大货</td></tr>
<tr><td>Request 要求</td><td>1 proto sample per style in sample size → fit approval → size set → PP sample → bulk <span class="zh">每款先做1件样衣 → 确认版型 → 齐码样 → 产前样 → 大货</span></td></tr>
<tr><td>3D files 3D文件</td><td>GLB per style and size + OBJ of sample sizes. Reference shape only — patterns must be drafted from the spec tables. <span class="zh">3D模型仅供外观参考，纸样请按尺寸表制作。</span></td></tr>
<tr><td>Contact 联系人</td><td>sole&amp;luna — name / phone / e-mail: __________________________ &nbsp; Factory 工厂: __________________________</td></tr>
</table></section>''')

# ================= general notes =================
page("General requirements — lessons from the last samples", "总体要求 — 上批样衣问题", "ALL 全部", "Applies to all 4 styles · 适用于全部4款",
f'''<div class="cols2"><div><h3>Must fix vs. previous samples 必须改进</h3>{li([
 ("SEAMS OPENED on the previous samples. All seams must be strong: correct stitch density, back-tack at every seam end, bar-tacks at stress points. Factory to do seam-strength (pull) test on proto.", "上批样衣出现开线。所有缝份必须牢固：针距正确，缝口回针，受力点打枣。样衣需做缝口强力测试。"),
 ("MEN'S SHIRT: NO overlock visible. Inner seams are flat-felled (clean inside).", "男衬衫：不可见包缝线，内缝全部用埋夹（外包缝），内里干净。"),
 ("FABRIC IS DYED: check colour fastness (washing, rubbing, light) and that the colour matches the approved sample. No fading.", "面料为染色布：检查色牢度（水洗、摩擦、日晒），颜色须与确认样一致，不得褪色。"),
 ("SIZES RAN TOO BIG: follow the spec tables in this pack exactly (already reduced one size). Do not add extra ease.", "上批尺码偏大：严格按本工艺单尺寸表（已缩小一码），不得另加松量。"),
 ("WOMEN'S SHIRT was cut diagonally (bias) instead of straight down from the armhole. Cut on STRAIGHT grain; shape only with seams and darts (page 4).", "女衬衫上批为斜裁。必须直丝裁剪，仅用缝线和省道收腰（见第4页）。"),
 ("WOMEN'S TROUSERS were wide at the top and tight at the waist → hidden elastic added at the waist (page 16).", "女裤上批上部宽、腰紧 → 腰部加暗藏松紧（见第16页）。"),
 ("MEN'S TROUSERS were too wide from the thigh down → leg narrowed, tapered to the ankle (page 12).", "男裤上批大腿以下过宽 → 裤腿改窄，锥形收至脚口（见第12页）。")])}</div>
<div><h3>Contents 目录</h3><table class="bom"><tbody>
<tr><td>3–5</td><td><b>SL-W-SH01</b> Women's shirt 女衬衫 — 3D, spec, construction/BOM</td></tr>
<tr><td>6–8</td><td><b>SL-W-PT01</b> Women's trousers 女裤</td></tr>
<tr><td>9–11</td><td><b>SL-M-SH01</b> Men's shirt 男衬衫</td></tr>
<tr><td>12–14</td><td><b>SL-M-PT01</b> Men's trousers 男裤</td></tr>
<tr><td>15</td><td><b>Trouser features overview 长裤两项特殊设计总览</b> (both trousers)</td></tr>
<tr><td>16</td><td>Feature ① Hidden expanding elastic waistband 暗藏松紧腰</td></tr>
<tr><td>17</td><td>Feature ② Inside-button adjustable length 裤脚内扣调节长度</td></tr>
<tr><td>18</td><td><b>Features ① + ② in 3D 两项设计3D图</b></td></tr>
<tr><td>19–20</td><td>Women vs. men comparison 男女款对比 — trousers, shirts</td></tr>
<tr><td>21</td><td>Open items, quality, packing, sign-off 待确认事项、质量、包装、签字</td></tr>
<tr><td>22–25</td><td>Appendix: original sketches (women's) 附录：原始草图（女款）</td></tr></tbody></table>
<h3>Fabric 面料</h3>{li([
 ("Linen / linen-lyocell, garment or piece dyed, pre-shrunk. Exact quality and colour per approved swatch from sole&luna.", "亚麻/亚麻天丝，染色，预缩。具体品质及颜色以品牌确认色卡为准。"),
 ("Linen stretches on the bias — keep grain straight on all main pieces; stay-tape necklines, armholes and pocket openings.", "亚麻斜向易拉伸 — 主要裁片保持直丝；领口、袖窿、袋口加牵条。")])}</div></div>''')

# ================= style sections =================
SK = {'wshirt': 1, 'wpants': 3}
def style_pages(k, sub, details, cons, bomrows, specnote, twoimg):
    sp = ST[k]; nm = sp['name']
    right = f'<div><h3>Original sketch (earlier version) 原始草图（旧版）</h3><img class="sk" src="img/sk-{SK[k]}.jpg"><p class="note">Sketch is from the first version. Where it differs (e.g. front seams, measurements), THIS tech pack is valid. <span class="zh">草图为第一版；如有出入（如前片分割线、尺寸），以本工艺单为准。</span></p></div>' if k in SK else f'<div><h3>Size set, same scale 齐码对比（同比例）</h3><img class="sk" src="img/{k}_sizes.jpg"><p class="note">No sketch was supplied for this style — the 3D model is built from the measurement table only. <span class="zh">本款无草图，3D模型仅按尺寸表生成。</span></p></div>'
    page(nm['en'].split(' — ')[0] + " — 3D views", nm['zh'] + " — 3D 视图", sp['style'], sub, f'{views(k)}<div class="cols2"><div><h3>Design details 款式细节</h3>{li(details)}</div>{right}</div>')
    imgs = ''.join(f'<img src="img/{k}_{s}.jpg">' for s in twoimg)
    page(nm['en'].split(' — ')[0] + " — Measurement spec & grading", "尺寸表及放码", sp['style'], f"Finished garment, cm · ★ = measured sample size {sp['base']}",
         f'<div class="cols-spec"><div class="measimg two">{imgs}<p class="note">Measure flat, closed; circumferences = 2 × flat width. Letters = POM codes. <span class="zh">平铺扣好测量，围度 = 平铺宽 × 2。字母=POM代码。</span></p></div><div>{pom_table(k)}<p class="note">{specnote}</p></div></div>')
    page(nm['en'].split(' — ')[0] + " — Size set, construction & BOM", "齐码、工艺及物料", sp['style'], "Same scale size set · " + ' → '.join(sp['sizes']),
         f'<img class="lineup" src="img/{k}_sizes.jpg"><div class="cols2 tight"><div><h3>Construction 工艺要求</h3>{li(cons)}</div><div><h3>Bill of materials 物料清单</h3>{bom(bomrows)}</div></div>')

LABELS = [("Main + size label", "主标 + 尺码标", "sole&luna woven label + size", "Brand", "1+1", True), ("Care / content label", "洗水唛", "Content, care, origin — inside left side seam", "White", "1", True), ("Hang tag + polybag", "吊牌 + 胶袋", "1 pc per bag, suffocation warning", "—", "1", True)]

style_pages('wshirt', "Sample size S · relaxed hourglass, long sleeve, pointed collar on stand · linen",
 [("HOURGLASS BUT NOT TIGHT: shaped by (1) curved side seams, (2) two vertical darts in the BACK at the waist, (3) small bust dart from the side seam", "沙漏廓形但不紧身：(1) 弧形侧缝 (2) 后片腰部2个竖省 (3) 侧缝小胸省"),
  ("FRONT STAYS CLEAN — no princess seams, no front waist darts", "前片保持干净 — 无公主线、无前腰省"),
  ("Cut on STRAIGHT grain. Do NOT cut on the bias — linen stretches and distorts the placket", "直丝裁剪，不可斜裁 — 亚麻会拉伸导致门襟变形"),
  ("Keep at least 8–10 cm ease over the body waist", "腰部至少保留8–10cm松量"),
  ("Pointed collar on separate stand; front placket 3 cm, 6 buttons; women's closure (buttonholes on wearer's right)", "尖领+独立领座；门襟3cm，6粒扣；女装门襟（扣眼在右片）"),
  ("Long set-in sleeve, 1-button cuff 6 cm, sleeve placket; straight hem", "装袖长袖，6cm袖头1粒扣，袖衩；平下摆")],
 [("Stitch density 14–16 SPI, colour-matched thread; back-tack every seam end", "针距14–16针/英寸，配色线；缝口回针"),
  ("Side and sleeve seams: French seam or flat-felled 0.6 cm (preferred for linen); if overlock is used: 4-thread + topstitch", "侧缝、袖底缝：来去缝或埋夹0.6cm（亚麻优先）；如用包缝须四线并压明线"),
  ("Back waist darts: 2 fish-eye darts, approx. 16 cm long, 1.5 cm intake each (TBC on proto); pressed to CB", "后腰省：2个枣核省，长约16cm，每个省量1.5cm（打样确认），倒向后中"),
  ("Bust dart from side seam approx. 7 cm long, 5 cm below armhole (TBC on proto); pressed down", "侧缝胸省长约7cm，袖窿下5cm（打样确认），向下倒"),
  ("Collar, stand, cuffs, placket fused; edge topstitch 0.6 cm on collar and cuffs", "领、领座、袖头、门襟粘衬；领及袖头压0.6cm明线"),
  ("Hem double-turned 1 cm, edge-stitched; 1 spare button on care label", "下摆双折1cm压边线；洗水唛附备用扣1粒")],
 [("Shell fabric", "面料", "Linen or linen-lyocell shirting, 120–150 g/m², pre-shrunk ≤3%", "Per swatch", "≈1.4 m @ 145 cm", True),
  ("Fusible interlining", "粘合衬", "Light woven fusible — collar, stand, cuffs, placket", "White", "0.3 m", False),
  ("Buttons", "纽扣", "4-hole 11.5 mm (18L)", "Match", "6+1+2+1 spare", True),
  ("Thread", "缝纫线", "Polyester core-spun Tex 27", "Match", "—", False)] + LABELS,
 "<b>D (side length 34 at S)</b> is the brand's “inner waist length” — measured armhole → hem along the side seam; please confirm. <b>I (CB body length)</b> was NOT supplied: 56 at S is a placeholder for the 3D model only. XS column is graded one step below S. <span class='zh'>D为品牌提供的“内侧腰长”，按袖窿底至下摆沿侧缝量，请确认。I后中长未提供，S码56仅为3D占位值。XS为S码下推一档。</span>",
 ['measure', 'back'])

style_pages('wpants', "Sample size L (EU 42) · straight-wide leg · hidden elastic waist · inside-button adjustable length",
 [("Waistband 4 cm, button + front zip fly, 5 belt loops", "腰头4cm，纽扣+前门襟拉链，5个裤袢"),
  ("NEW ① Hidden elastic inside the back waistband, from both side seams toward CB — waist expands 94 → 102 cm at size L (page 16)", "新增① 后腰头内两侧暗藏松紧，由侧缝向后中 — L码腰围94可拉至102cm（第16页）"),
  ("NEW ② Inside buttons at inseam and outseam: fold the hem up inside and button it → 6 cm shorter (page 17)", "新增② 内缝及外缝内侧钉扣：裤脚向内折起扣上 → 缩短6cm（第17页）"),
  ("Back: 2 darts + 2 welt pockets (TBC)", "后片：2个省 + 2个嵌线袋（待确认）"),
  ("Straight-wide leg, pressed crease front and back; inseam 85 cm for all sizes", "直筒阔腿，前后挺缝线；全码内长85cm"),
  ("Fabric per sketch: navy pinstripe — stripes on straight grain, matched at CF/CB/side seams (fabric TBC by brand)", "面料按草图：藏青细条纹，直丝，前中/后中/侧缝对条（面料由品牌确认）")],
 [("Stitch density 11–12 SPI; all seams 1 cm, overlocked separately, pressed open; back-tack seam ends", "针距11–12针/英寸；缝份1cm单边包缝分缝烫平；缝口回针"),
  ("Crotch seam double-stitched (2 rows) — seam must not open", "裆缝双线（两道）— 不得开线"),
  ("Waistband: front part fused and flat; back side sections = elastic channel (page 16)", "腰头：前段粘衬平整；后侧段为松紧通道（第16页）"),
  ("Zip fly with J-stitch, bar-tack at bottom; belt loops and pocket ends bar-tacked", "门襟J形线，底部打枣；裤袢及袋口两端打枣"),
  ("Hem 4 cm blind stitch; hem buttons and loops per page 17", "脚口4cm暗缲；裤脚纽扣及扣袢见第17页")],
 [("Shell fabric", "面料", "Per brand swatch (sketch: navy pinstripe suiting / linen blend), 220–280 g/m²", "Per swatch", "≈1.35 m @ 150 cm", True),
  ("Elastic", "松紧带", "Woven elastic 3.5 cm wide, 2 pieces (cut length page 16)", "Match", "2", True),
  ("Zipper + button", "拉链 + 腰扣", "YKK #3 closed-end 18 cm; 4-hole 20 mm waistband button", "Match", "1 + 1", True),
  ("Hem buttons", "裤脚内扣", "Flat 4-hole 11.5 mm (18L), 2 per leg, + 4 loops", "Match", "4", True),
  ("Pocketing / fusing / thread", "袋布/粘衬/线", "Poly-cotton pocketing; fusible for waistband front, fly, welts; Tex 40", "Match", "—", False)] + LABELS,
 "<b>A2 (stretched waist)</b> = relaxed + 8 cm, proposal — confirm on proto. <b>I (hip)</b> not supplied, proposal. Inseam 85 is longer than the reference (82.5) — brand to confirm it is intentional. XS column graded one step below S. <span class='zh'>A2拉开腰围=放松+8cm，为建议值，打样确认。I臀围为建议值。内长85比参考样(82.5)长，品牌确认。XS为S下推一档。</span>",
 ['measure', 'measure_side'])

style_pages('mshirt', "Sample size L (custom fit) · long sleeve, collar on stand, curved hem · linen",
 [("Classic men's button-down front: collar on stand, front placket, 7 buttons, men's closure (buttonholes on wearer's left)", "经典男衬衫：领座领，明门襟，7粒扣，男装门襟（扣眼在左片）"),
  ("Back yoke; curved shirt-tail hem — back longer than front (CB 85 / front 76 at L)", "后育克；弧形下摆，后长前短（L码后中85/前长76）"),
  ("Long set-in sleeve, 1-button cuff 6 cm; sleeve SHORTENED vs. last sample: outer 70 → 67, underarm 57 → 54 (size L)", "装袖长袖，6cm袖头1粒扣；袖长较上批改短：外侧70→67，袖底57→54（L码）"),
  ("NO OVERLOCK: all inner seams flat-felled", "不用包缝：内缝全部埋夹"),
  ("Chest, shoulder width and hem sweep are NOT measured yet (page 10) — brand will send them before pattern making", "胸围、肩宽、下摆围尚未测量（第10页）— 品牌将在制版前提供")],
 [("Stitch density 16–18 SPI, colour-matched thread; back-tack seam ends", "针距16–18针/英寸，配色线；缝口回针"),
  ("Side seams, sleeve seams, armholes: FLAT-FELLED 0.6 cm, 2 rows. No overlock anywhere", "侧缝、袖底缝、袖窿：埋夹0.6cm双线，全件不可包缝"),
  ("Yoke: double layer, clean finished (burrito method)", "育克：双层，内包做法"),
  ("Collar, stand, cuffs, placket fused; collar points sharp and symmetrical; topstitch 0.6 cm", "领、领座、袖头、门襟粘衬；领尖对称；压0.6cm明线"),
  ("Hem: narrow rolled hem 0.6 cm following the curve; side gusset optional (TBC)", "下摆：沿弧线0.6cm卷边；侧缝三角贴可选（待确认）"),
  ("1 spare button on care label", "洗水唛附备用扣1粒")],
 [("Shell fabric", "面料", "Linen shirting, dyed, 130–160 g/m², pre-shrunk ≤3%", "Per swatch", "≈1.9 m @ 145 cm", True),
  ("Fusible interlining", "粘合衬", "Collar, stand, cuffs, placket", "White", "0.35 m", False),
  ("Buttons", "纽扣", "4-hole 11.5 mm (18L)", "Match", "7+1+2+1 spare", True),
  ("Thread", "缝纫线", "Polyester core-spun Tex 27", "Match", "—", False)] + LABELS,
 "<b>A, C, D are NOT measured yet</b> — values with ≈ are placeholders used only to draw the 3D model (chest ≈ waist + 5). Grading steps are given by the brand (+8/9/10, +2/2/2.5). <b>J (bicep 60 at L)</b> is very wide for size L — brand to re-measure and confirm. <span class='zh'>A、C、D尚未测量，带≈的数值仅为3D占位。档差由品牌提供。J袖肥L码60偏大，品牌复核。</span>",
 ['measure', 'measure_back'])

style_pages('mpants', "Sample size L · flat front, tapered leg · hidden elastic waist · inside-button adjustable length · linen",
 [("Flat front, NO crease; leg narrowed from thigh down and TAPERED to the ankle (thigh 63 / knee 50 / opening 40 at L)", "平腰无褶，无挺缝线；大腿以下改窄并锥形收至脚口（L码：大腿63/膝50/脚口40）"),
  ("Waistband 4 cm, button + zip fly, belt loops", "腰头4cm，纽扣+拉链门襟，裤袢"),
  ("① Hidden elastic in the BACK waistband from both sides (as on the previous men's sample) — waist 85 → 93 cm at L (page 16)", "① 后腰头两侧暗藏松紧（同上批男裤样）— L码腰围85可拉至93cm（第16页）"),
  ("NEW ② Inside buttons at inseam and outseam to fold the hem up and shorten 6 cm (page 17)", "新增② 内外缝内侧钉扣，裤脚内折缩短6cm（第17页）"),
  ("Slant side pockets, opening 16 / 16 / 17 / 17 cm; back welt pockets per Master Tech Pack v2.13 (TBC)", "斜插侧袋，袋口16/16/17/17cm；后嵌线袋按 Master Tech Pack v2.13（待确认）"),
  ("All details not shown here: follow sole&luna Master Tech Pack v2.13", "本页未列明的细节：按 sole&luna Master Tech Pack v2.13")],
 [("Stitch density 11–12 SPI; seams 1 cm; back-tack seam ends", "针距11–12针/英寸；缝份1cm；缝口回针"),
  ("Inseam and crotch seam double-stitched; side seams overlocked + topstitched 0.6 cm (or flat-felled)", "内缝及裆缝双线；侧缝包缝并压0.6cm明线（或埋夹）"),
  ("Waistband: front fused and flat; back side sections = elastic channel (page 16)", "腰头：前段粘衬平整；后侧段为松紧通道（第16页）"),
  ("Zip fly J-stitch, bar-tack at bottom; pockets and belt loops bar-tacked", "门襟J形线，底部打枣；袋口及裤袢打枣"),
  ("Hem 3 cm double-turned, topstitched; hem buttons and loops per page 17", "脚口3cm双折压线；裤脚纽扣及扣袢见第17页")],
 [("Shell fabric", "面料", "Linen / linen blend, dyed, 200–260 g/m², pre-shrunk ≤3%", "Per swatch", "≈1.5 m @ 150 cm", True),
  ("Elastic", "松紧带", "Woven elastic 3.5 cm wide, 2 pieces (cut length page 16)", "Match", "2", True),
  ("Zipper + button", "拉链 + 腰扣", "YKK #4 closed-end; 4-hole 20 mm waistband button", "Match", "1 + 1", True),
  ("Hem buttons", "裤脚内扣", "Flat 4-hole 11.5 mm (18L), 2 per leg, + 4 loops", "Match", "4", True),
  ("Pocketing / fusing / thread", "袋布/粘衬/线", "Cotton pocketing; fusible for waistband front, fly; Tex 40", "Match", "—", False)] + LABELS,
 "<b>A2 (stretched waist)</b> = relaxed + 8 cm, proposal — confirm against the previous men's sample. Front rise 31 at L is higher than the reference (29) — brand to confirm. Grades are estimates — check on a second size. <span class='zh'>A2拉开腰围=放松+8cm，为建议值，请对照上批男裤样确认。L码前裆31高于参考样(29)，品牌确认。档差为估算，请用另一尺码核对。</span>",
 ['measure', 'measure_side'])

# ================= features =================
gw, gm = G['wpants']['L'], G['mpants']['L']
page("Trouser features — overview (how it must look)", "长裤两项特殊设计 — 总览（成品效果）", "SL-W-PT01 + SL-M-PT01", "Both features are on BOTH trousers, women's and men's · 两项设计男女裤均有",
f'''<div class="feat"><div class="fbox"><h2><span class="no">①</span> Expanding hidden elastic waistband — instead of a belt <span class="zh">暗藏松紧腰 — 代替腰带</span></h2>
<div class="frow"><div class="fsvg">{waist_svg(gm['waist'], gm['waistStr'])}</div><div class="fimg one"><img src="img/mpants_waist_states.jpg"><p class="cap">3D back view: relaxed (gathers at the back sides) vs. stretched (flat) <span class="zh">3D背面：放松（后腰两侧碎褶）与拉开（平整）</span></p></div></div>
<p class="how"><b>How it must look:</b> from the FRONT a normal tailored waistband (flat, button + zip, belt loops). At the BACK, an elastic is hidden inside the waistband on the left and right side; the centre back is flat. The waist stretches +8 cm and returns. <span class="zh">成品效果：正面为普通西裤腰头（平整，扣+拉链，裤袢）；后腰左右两侧腰头内暗藏松紧，后中平整；腰围可拉开+8cm并回弹。</span></p></div>
<div class="fbox"><h2><span class="no">②</span> Inside button — fold the hem up INSIDE to shorten the length <span class="zh">裤脚内扣 — 向内折起缩短裤长</span></h2>
<div class="frow"><div class="fsvg">{hem_svg(6)}</div><div class="fimg one"><img src="img/wpants_hem3d.jpg"><p class="cap">3D inside view: buttons + loops, full length vs. buttoned up (−6 cm) <span class="zh">3D内部视图：纽扣与扣袢，全长与内扣后（−6cm）</span></p></div></div>
<p class="how"><b>How it must look:</b> nothing visible from outside. INSIDE each leg: 2 flat buttons (one on the inseam allowance, one on the outseam allowance) 12 cm above the hem edge, and 2 loops at the hem edge. Fold the hem up inside, hook the loops on the buttons → trousers are 6 cm shorter with a clean folded edge. Unbutton → full length. <span class="zh">成品效果：外面看不到任何东西。每条裤腿内侧：距脚口边12cm处，内缝及外缝缝份上各钉1粒平扣；脚口边2个扣袢。裤脚向内折起，袢扣在纽扣上 → 裤长缩短6cm，折边干净。解开 → 恢复全长。</span></p></div></div>''', 'featpage')

def wrow(k):
    sp = ST[k]; g = G[k]
    return ''.join(f'<tr><td class="num"><b>{k[0].upper()}·{z}</b></td><td class="num">{fmt(g[z]["waist"])}</td><td class="num">{fmt(g[z]["waistStr"])}</td><td class="num">≈{fmt(round(g[z]["waist"]*0.12,1))}</td><td class="num">≈{fmt(round(g[z]["waist"]*0.12+4,1))}</td><td class="num">≈{fmt(round(g[z]["waist"]*0.12*0.85+2,1))}</td></tr>' for z in sp['sizes'])
page("Feature ① — Hidden expanding elastic waistband", "设计① — 暗藏松紧腰", "SL-W-PT01 + SL-M-PT01", "Replaces the belt: the waist expands and recovers · 代替腰带：腰围可伸缩",
f'''<div class="cols2"><div><div class="dbox">{WB_SECTION}</div><div class="dbox">{waist_svg(gw['waist'], gw['waistStr'])}</div><p class="note">Diagram numbers: women's size L (94 → 102). Men's size L: 85 → 93. <span class="zh">图中数值为女裤L码(94→102)；男裤L码为85→93。</span></p></div>
<div><h3>Construction 做法</h3>{li([
 ("Waistband 4 cm finished. FRONT half: fused, flat, normal tailored waistband with button, zip fly and belt loops", "腰头成品4cm。前半段：粘衬，平整，普通西裤腰头，有纽扣、拉链及裤袢"),
 ("BACK: two elastic sections, one at each side. Each starts AT the side seam and runs toward centre back. Centre back section stays flat (no elastic)", "后腰：左右各一段松紧，由侧缝起向后中；后中段平整无松紧"),
 ("Elastic 3.5 cm wide, fully enclosed inside the waistband channel (hidden — not visible inside or outside)", "松紧带宽3.5cm，完全包在腰头通道内（内外均不可见）"),
 ("Elastic is fixed ONLY at its two ends (vertical stitch + bar-tack through the waistband). Do NOT stitch through the elastic along its length", "松紧仅在两端固定（竖线+打枣）；中间不可压线穿过松紧"),
 ("Waistband fabric in the elastic section is cut LONGER (stretched length) so it gathers when relaxed and lies flat when stretched", "松紧段腰头面料按拉开长度裁，放松时起碎褶，拉开时平整"),
 ("Belt loops stay (5 women's / per Master Tech Pack men's) — placed outside the elastic sections or at their ends", "裤袢保留，位置避开松紧段或在其两端"),
 ("Elastic quality: must recover 100% after 20 stretches and after washing; no twisting inside the channel", "松紧品质：拉伸20次及水洗后须完全回弹；通道内不得扭转")])}
<h3>Sizes 尺寸 <span class="tbc">TBC 待确认</span></h3><table class="spec compact"><thead><tr><th>Size</th><th>Waist relaxed<br>放松腰围</th><th>Waist stretched<br>拉开腰围</th><th>Elastic section relaxed (each)<br>单段松紧放松长</th><th>…stretched (each)<br>拉开长</th><th>Elastic cut length (each)<br>松紧裁长</th></tr></thead><tbody>{wrow('wpants')}{wrow('mpants')}</tbody></table>
<p class="note">W = women's, M = men's. Elastic section lengths and cut lengths are proposals — factory to adjust to the elastic quality so that the relaxed and stretched waist match the table. Men's: match the previous men's sample. <span class="zh">W=女裤，M=男裤。松紧段长度及裁长为建议值，工厂按松紧品质调整，保证放松/拉开腰围符合表格。男裤参照上批男裤样。</span></p></div></div>''')

page("Feature ② — Inside-button adjustable length", "设计② — 裤脚内扣调节长度", "SL-W-PT01 + SL-M-PT01", "Fold the leg up inside and button it to shorten by 6 cm · 裤脚向内折起扣上，缩短6cm",
f'''<div class="cols2"><div><div class="dbox tall">{hem_svg(6)}</div><div class="two-img"><figure><img src="img/wpants_shorten.jpg"><figcaption>Women's 女裤</figcaption></figure><figure><img src="img/mpants_shorten.jpg"><figcaption>Men's 男裤</figcaption></figure></div></div>
<div><h3>How it works 使用方式</h3>{li([
 ("Normal wear: full length, buttons and loops are inside and not visible", "正常穿着：全长，纽扣和扣袢在内侧，外面看不到"),
 ("To shorten: turn the hem up to the INSIDE of the leg and hook the 2 loops at the hem edge onto the 2 buttons. The fold becomes the new hem, 6 cm higher", "缩短：把裤脚向裤腿内侧折起，脚口边2个扣袢扣到2粒纽扣上；折线成为新脚口，高6cm"),
 ("Purpose: one garment fits different heights / flat shoes vs. heels, without alteration", "目的：同一条裤子适合不同身高/平底鞋与高跟鞋，无需改裤长")])}
<h3>Specs 规格 <span class="tbc">TBC 待确认</span></h3>{li([
 ("2 buttons per leg: flat 4-hole 11.5 mm (18L). Position: 12 cm above the finished hem edge — one on the INSEAM allowance, one on the OUTSEAM allowance", "每条裤腿2粒：四眼平扣11.5mm(18L)。位置：距成品脚口边12cm，内缝缝份及外缝缝份上各1粒"),
 ("Sew buttons ONLY to the seam allowance (with a small fused patch) — no stitches visible on the outside of the leg", "纽扣只钉在缝份上（加小块粘衬）— 裤腿正面不得见线迹"),
 ("2 loops per leg at the hem edge, at inseam and outseam: thread loop or self-fabric loop, inner length 1.4 cm, sewn into the hem allowance, bar-tacked", "每条裤腿脚口边2个扣袢（内缝、外缝处）：线袢或本布袢，内长1.4cm，缝在折边内并打枣"),
 ("Shortening = half of the button height: 12 cm → 6 cm shorter (POM “shorten”)", "缩短量=纽扣高度的一半：12cm → 缩短6cm"),
 ("Men's tapered leg: the leg is wider at 12 cm (≈ +1.5 cm) than at the hem, so the folded part sits loosely — acceptable; check on proto that it lies flat", "男裤锥形：12cm处比脚口略宽（约+1.5cm），折起部分略松属正常；打样检查是否平服"),
 ("Hem finish stays as specified (women's 4 cm blind stitch, men's 3 cm topstitched); press a light crease at the 6 cm fold line only if brand approves", "脚口做法不变（女裤4cm暗缲，男裤3cm压线）；6cm折线是否烫痕由品牌确认")])}
<table class="spec compact"><thead><tr><th>Style</th><th>Inseam full 内长全长</th><th>Inseam buttoned 内扣后</th><th>Button height 纽扣高度</th></tr></thead><tbody>
<tr><td><b>Women's 女裤</b> (all sizes)</td><td class="num">85</td><td class="num">79</td><td class="num">12</td></tr>
<tr><td><b>Men's 男裤</b> S / M / L / XL</td><td class="num">76 / 76.5 / 77 / 77.5</td><td class="num">70 / 70.5 / 71 / 71.5</td><td class="num">12</td></tr></tbody></table></div></div>''')

# ================= comparison =================
page("Features ① + ② in 3D — how it must look", "两项设计3D图 — 成品效果", "SL-W-PT01 + SL-M-PT01", "Real 3D models of both trousers, sample size L · 两款长裤真实3D模型，样衣L码",
f'''<div class="f3d"><h3><span class="no">①</span> Elastic waistband — back view, relaxed vs. stretched <span class="zh">松紧腰 — 背面，放松与拉开</span></h3>
<div class="f3row"><figure><img src="img/wpants_waist_states.jpg"><figcaption>Women's 女裤 SL-W-PT01</figcaption></figure><figure><img src="img/mpants_waist_states.jpg"><figcaption>Men's 男裤 SL-M-PT01</figcaption></figure></div>
<p class="note">Gathers ONLY at the two back side sections; centre back and the whole front stay flat. Stretched = fabric lies flat, +8 cm. <span class="zh">仅后腰左右两段有碎褶；后中及整个前腰平整。拉开后面料平整，腰围+8cm。</span></p>
<h3><span class="no">②</span> Inside-button hem — inside view of the leg bottom, full length vs. buttoned up <span class="zh">裤脚内扣 — 裤脚内部视图，全长与内扣后</span></h3>
<div class="f3row"><figure><img src="img/wpants_hem3d.jpg"><figcaption>Women's 女裤 SL-W-PT01</figcaption></figure><figure><img src="img/mpants_hem3d.jpg"><figcaption>Men's 男裤 SL-M-PT01</figcaption></figure></div>
<div class="f3row"><figure><img class="lo" src="img/wpants_shorten.jpg"><figcaption>Outside: women's full length / buttoned up 外观：女裤全长／内扣后</figcaption></figure><figure><img class="lo" src="img/mpants_shorten.jpg"><figcaption>Outside: men's full length / buttoned up 外观：男裤全长／内扣后</figcaption></figure></div>
<p class="note">Loops shown red and enlarged for clarity only — make them in matching thread / self fabric (page 17). Nothing is visible from outside. <span class="zh">图中扣袢为便于识别以红色放大显示，实际用配色线袢或本布袢（见第17页）。外观看不到任何痕迹。</span></p></div>''')

def cmp_table(a, b, rows):
    szs = ST[b]['sizes']
    head = ''.join(f'<th colspan="2">{z}</th>' for z in szs) + '<th>Diff. at L<br>L码差</th>'
    sub = ''.join('<th class="w">W 女</th><th class="m">M 男</th>' for _ in szs)
    body = ''
    for key, en, zh in rows:
        cells = ''.join(f'<td class="num w">{fmt(G[a][z].get(key, "–"))}</td><td class="num m">{fmt(G[b][z].get(key, "–"))}</td>' for z in szs)
        va, vb = G[a]['L'].get(key), G[b]['L'].get(key)
        d = ('%+g' % round(vb - va, 1)) if va is not None and vb is not None else '–'
        body += f'<tr><td class="pom"><b>{en}</b> <span class="zh">{zh}</span></td>{cells}<td class="num"><b>{d}</b></td></tr>'
    return f'<table class="spec compact cmp"><thead><tr><th rowspan="2">Measurement 部位 (cm)</th>{head}</tr><tr>{sub}<th>M − W</th></tr></thead><tbody>{body}</tbody></table>'
def qual(rows):
    return '<table class="bom"><thead><tr><th></th><th>Women\'s 女款</th><th>Men\'s 男款</th></tr></thead><tbody>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</tbody></table>'

page("Comparison — women's vs. men's trousers", "对比 — 女裤与男裤", "SL-W-PT01 / SL-M-PT01", "Same scale, both size L, waistbands aligned · 同比例，均为L码，腰线对齐",
f'''<div class="cols-cmp"><div class="cmpimgs"><figure><img src="img/cmp_pants_front.jpg"><figcaption>Front 正面</figcaption></figure><figure><img src="img/cmp_pants_back.jpg"><figcaption>Back 背面</figcaption></figure></div>
<div>{cmp_table('wpants', 'mpants', [('waist', 'Waist relaxed', '腰围放松'), ('waistStr', 'Waist stretched', '腰围拉开'), ('hip', 'Hip / seat', '臀围'), ('thigh', 'Thigh', '大腿围'), ('knee', 'Knee', '膝围'), ('leg', 'Leg opening', '脚口围'), ('frontRise', 'Front rise', '前裆'), ('backRise', 'Back rise', '后裆'), ('inseam', 'Inseam', '内长'), ('outseam', 'Outseam', '外长')])}
{qual([('Leg shape 裤型', 'Straight-wide, same width knee to hem 直筒阔腿', 'Tapered to ankle 锥形收脚'), ('Crease 挺缝线', 'Pressed crease 有', 'No crease 无'), ('Front 前片', 'Flat front, no side pockets (TBC) 平腰', 'Flat front, slant side pockets 斜插袋'), ('① Elastic waist 松紧腰', 'YES — back sides, +8 cm 有', 'YES — back sides, +8 cm 有'), ('② Adjustable length 内扣调长', 'YES — −6 cm 有', 'YES — −6 cm 有'), ('Fly 门襟', "Women's direction 女装方向", "Men's direction 男装方向")])}
<p class="note">Women's hip (I) is a proposal. The same construction is used for both features so the factory can use one method for both styles. <span class="zh">女裤臀围为建议值。两项特殊设计男女裤做法相同，工厂可统一工艺。</span></p></div></div>''')

page("Comparison — women's vs. men's shirt", "对比 — 女衬衫与男衬衫", "SL-W-SH01 / SL-M-SH01", "Same scale, both size M, hems aligned · 同比例，均为M码，下摆对齐",
f'''<div class="cols-cmp"><div class="cmpimgs"><figure><img src="img/cmp_shirt_front.jpg"><figcaption>Front 正面</figcaption></figure><figure><img src="img/cmp_shirt_back.jpg"><figcaption>Back 背面</figcaption></figure></div>
<div>{cmp_table('wshirt', 'mshirt', [('chest', 'Chest', '胸围'), ('waist', 'Waist', '腰围'), ('hem', 'Hem', '下摆围'), ('shoulder', 'Shoulder width', '肩宽'), ('cb', 'CB length', '后中长'), ('sleeveOut', 'Sleeve outer', '袖长外侧'), ('sleeveIn', 'Sleeve underarm', '袖底缝'), ('bicep', 'Bicep', '袖肥'), ('cuff', 'Cuff', '袖口围'), ('neck', 'Neck', '领围')])}
{qual([('Fit 版型', 'Relaxed hourglass (waist 13 cm smaller than chest) 宽松沙漏', 'Straight custom fit 直身'), ('Shaping 收腰', 'Side seams + 2 back darts + bust dart 侧缝+后省+胸省', 'None 无'), ('Hem 下摆', 'Straight 平下摆', 'Curved shirt-tail, back longer 弧形后长'), ('Seams 缝型', 'French / flat-felled 来去缝或埋夹', 'Flat-felled only, no overlock 仅埋夹'), ('Closure 门襟', "Buttonholes on wearer's right 扣眼在右", "Buttonholes on wearer's left 扣眼在左")])}
<p class="note">Men's chest, hem, shoulder and women's CB length / shoulder / neck are placeholders or proposals (see spec pages) — the comparison of those rows is indicative only. <span class="zh">男衬衫胸围、下摆、肩宽及女衬衫后中长/肩宽/领围为占位或建议值，该几行对比仅供参考。</span></p></div></div>''')

# ================= open items =================
page("Open items, quality & packing", "待确认事项、质量及包装", "ALL 全部", "",
f'''<div class="cols2"><div><h3>Brand to supply before pattern making 品牌制版前提供</h3><ol class="open">
<li><b>Men's shirt:</b> chest, shoulder width, hem sweep (not measured); re-measure sleeve; confirm bicep 60 at L. <span class="zh">男衬衫：胸围、肩宽、下摆围（未量）；复量袖长；确认L码袖肥60。</span></li>
<li><b>Women's shirt:</b> CB body length (missing); confirm what “inner waist length 34” measures (from/to). <span class="zh">女衬衫：后中长（缺）；确认“内侧腰长34”的起止点。</span></li>
<li><b>Women's trousers:</b> inseam 85 is longer than reference 82.5 — intentional? Hip value. Pockets yes/no. <span class="zh">女裤：内长85长于参考82.5，是否有意？臀围。是否有口袋。</span></li>
<li><b>Men's trousers:</b> front rise 31 at L is higher than reference 29 — intentional? <span class="zh">男裤：L码前裆31高于参考29，是否有意？</span></li>
<li>Grading steps are estimates — check one more size on a sample before bulk. <span class="zh">档差为估算，大货前须用另一尺码样衣核对。</span></li>
<li>Fabric quality, weight, colour (swatch / Pantone), labels, hang tags, packaging artwork. <span class="zh">面料品质、克重、颜色、商标、吊牌、包装稿。</span></li>
<li>Quantities per size, target price, delivery date. <span class="zh">各码数量、目标价、交期。</span></li></ol>
<h3>Factory to confirm on proto 工厂打样确认</h3><ol class="open">
<li>Elastic waistband: section lengths and elastic quality so that relaxed / stretched waist match page 16. <span class="zh">松紧腰：段长及松紧品质，保证腰围符合第16页。</span></li>
<li>Adjustable hem: button height 12 cm, loop type, lies flat when buttoned. <span class="zh">裤脚内扣：纽扣高度12cm、扣袢形式、扣上后平服。</span></li>
<li>Women's shirt dart lengths and positions. <span class="zh">女衬衫省道长度及位置。</span></li></ol></div>
<div><h3>Quality 质量要求</h3>{li([
 ("Measurements within tolerance shown in spec tables", "尺寸在尺寸表公差范围内"),
 ("Seam strength: no seam opening under normal pull; seam slippage test on linen", "缝口强力：正常拉力下不开线；亚麻做缝口滑移测试"),
 ("Shrinkage test before cutting ≤3%; colour fastness ≥ grade 4 (wash, rub, light); no shade difference within a garment", "裁前缩水≤3%；色牢度≥4级（水洗/摩擦/日晒）；同件无色差"),
 ("Clean finish inside, no loose threads", "内里干净，无线头")])}
<h3>Packing 包装</h3>{li([("1 pc per polybag; cartons by size ratio with carton marks: style, colour, size breakdown, qty, weights", "每件独立胶袋；按配比装箱，箱唛：款号、颜色、尺码、数量、毛净重")])}
<h3>Sample submission 样衣提交</h3>{li([("Proto sample + measurement report vs. this spec + photos (front/back/side, waistband stretched, hem buttoned)", "样衣 + 对照本表的尺寸报告 + 照片（正/背/侧，腰头拉开，裤脚内扣）")])}
<table class="sign"><tr><th>Approval 确认</th><th>Name 姓名</th><th>Signature 签名</th><th>Date 日期</th></tr><tr><td>sole&amp;luna</td><td></td><td></td><td></td></tr><tr><td>Factory 工厂</td><td></td><td></td><td></td></tr></table></div></div>''')

for i, (t, zh, st) in enumerate([("Women's shirt sketch", '女衬衫草图', 'SL-W-SH01'), ("Women's shirt — pattern pieces sketch", '女衬衫裁片草图', 'SL-W-SH01'), ("Women's trousers sketch", '女裤草图', 'SL-W-PT01'), ("Women's trousers — pattern pieces sketch", '女裤裁片草图', 'SL-W-PT01')]):
    page("Appendix — " + t, "附录 — " + zh, st, "Original hand sketch (Hebrew), earlier version — where it differs, the spec tables in this pack are valid · 早期手绘草图（希伯来语），如有出入以本工艺单尺寸表为准", f'<img class="appx" src="img/sk-{i+1}.jpg">')

CSS = open('pack.css').read()
open('techpack.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>sole&luna Tech Pack {VER}</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
print('ok', len(pages))
