import json, html, datetime
S = json.load(open('specs.json'))
SIZES = S['SIZES']
DATE = '2026-12-16'
e = html.escape

def fmt(v):
    if isinstance(v, (int, float)):
        return ('%g' % v)
    return e(str(v))

def pom_table(spec, graded):
    rows = []
    for code, en, zh, he, base, gr, tol, tbc in spec['poms']:
        cells = ''.join(
            f'<td class="num{" base" if z == spec["base"] else ""}">{fmt(graded[z][code])}</td>' for z in SIZES)
        flag = '<span class="tbc">TBC 待确认</span>' if tbc else ''
        rows.append(f'<tr><td class="code">{code}</td><td class="pom"><b>{e(en)}</b> {flag}<br><span class="zh">{e(zh)}</span> <span class="he" dir="rtl">{e(he)}</span></td>'
                    f'{cells}<td class="num">{fmt(gr) if isinstance(base,(int,float)) else "–"}</td><td class="num">±{fmt(tol)}</td></tr>')
    head = ''.join(f'<th class="{"base" if z == spec["base"] else ""}">{z}{" ★" if z == spec["base"] else ""}</th>' for z in SIZES)
    return f'''<table class="spec"><thead><tr><th>POM</th><th>Point of measure 测量部位</th>{head}<th>Grade<br>档差</th><th>Tol.<br>公差</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table>'''

def header(title, zh, style, page, sub=''):
    return f'''<header><div class="brand">sole<span>&amp;</span>luna</div>
<div class="ttl"><h1>{e(title)} <span class="zh">{e(zh)}</span></h1><div class="sub">{e(sub)}</div></div>
<div class="meta"><div>Style 款号 <b>{style}</b></div><div>Version 版本 <b>v1.1</b> · {DATE}</div><div>Page 页 {page}</div></div></header>'''

def views(g, labels):
    figs = ''.join(f'<figure><img src="img/{g}_{v}.jpg"><figcaption>{a}<br><span class="zh">{b}</span></figcaption></figure>' for v, a, b in labels)
    return f'<div class="views">{figs}</div>'

VIEWS = [('front', 'Front', '正面'), ('back', 'Back', '背面'), ('left', 'Side (left)', '侧面（左）'), ('q_front', '3/4 front', '前45°'), ('q_back', '3/4 back', '后45°')]

def li(items):
    return '<ul>' + ''.join(f'<li><b>{e(a)}</b><br><span class="zh">{e(b)}</span></li>' for a, b in items) + '</ul>'

def bom(rows):
    body = ''.join(f'<tr><td>{e(a)}<br><span class="zh">{e(b)}</span></td><td>{e(c)}</td><td>{e(d)}</td><td class="num">{e(q)}</td><td>{"<span class=tbc>TBC</span>" if t else "✓"}</td></tr>' for a, b, c, d, q, t in rows)
    return f'<table class="bom"><thead><tr><th>Item 物料</th><th>Description 描述</th><th>Colour 颜色</th><th>Qty/pc 用量</th><th>Status</th></tr></thead><tbody>{body}</tbody></table>'

pages = []

# ---------------- cover
pages.append(f'''<section class="page cover">
<div class="brand big">sole<span>&amp;</span>luna</div>
<h1>Technical Package · 工艺单 (Tech Pack)</h1>
<h2>Women's Tailored Set — Shirt &amp; Trousers<br><span class="zh">女装套装 — 修身衬衫 &amp; 细条纹西裤</span></h2>
<div class="coverimgs"><img src="img/shirt_q_front.jpg"><img src="img/pants_q_front.jpg"></div>
<table class="kv">
<tr><td>Styles 款号</td><td><b>SL-W-SH01</b> Fitted button-down shirt 修身长袖衬衫 · <b>SL-W-PT01</b> Pinstripe tailored trousers 细条纹西裤</td></tr>
<tr><td>Size range 尺码</td><td>XS · S · M · L · XL &nbsp;(sample size 样衣码: shirt <b>M</b>, trousers <b>L</b>)</td></tr>
<tr><td>Units 单位</td><td>cm, finished garment measurements 成衣尺寸 (cm)</td></tr>
<tr><td>Request 要求</td><td>1 proto sample per style in sample size → fit approval → size set (XS–XL) → PP sample → bulk<br><span class="zh">每款先做1件样衣（样衣码）→ 确认版型 → 齐码样 (XS–XL) → 产前样 → 大货</span></td></tr>
<tr><td>3D files 3D文件</td><td>GLB per size (SL-W-SH01_shirt_XS…XL.glb, SL-W-PT01_trousers_XS…XL.glb) + OBJ of sample size (OBJ_sample_sizes.zip). Reference shape only — patterns must be drafted from the spec tables. <span class="zh">3D模型仅供外观参考，纸样请按尺寸表制作。</span></td></tr>
<tr><td>Contact 联系人</td><td>sole&amp;luna — name / phone / e-mail: ______________________________ &nbsp; Factory 工厂: ______________________________</td></tr>
<tr><td>Status 状态</td><td>v1.1 for quotation &amp; proto sample. Items marked <span class="tbc">TBC 待确认</span> are proposals — factory please confirm or comment. <span class="zh">标注“待确认”的项目为建议值，请工厂确认或提出意见。</span></td></tr>
</table></section>''')

# ---------------- SHIRT
sp, gs = S['SHIRT'], S['gs']
pages.append(f'''<section class="page">{header("Shirt — 3D views", "衬衫 — 3D 视图", sp['style'], 2, "Sample size M · fitted, long sleeve, pointed collar on stand")}
{views('shirt', VIEWS)}
<div class="cols2"><div><h3>Design details 款式细节</h3>{li([
 ("Pointed shirt collar on separate collar stand, 1 button on stand", "尖领，独立领座，领座1粒扣"),
 ("Front placket 3 cm, 6 buttons (vertical buttonholes). Women's closure: buttonholes on wearer's right, buttons on wearer's left", "前门襟宽3cm，6粒扣（竖扣眼）。女装门襟：扣眼在右片，纽扣在左片"),
 ("Armhole princess seams front (corset look), topstitched 0.1 cm", "前片袖窿公主线（收腰效果），压0.1cm明线"),
 ("Back: yoke + 2 vertical fish-eye darts", "后片：育克 + 2个枣核省"),
 ("Long set-in sleeve, 2 pleats into cuff, sleeve placket, 1-button cuff 6 cm", "装袖长袖，袖口2个褶，袖衩，6cm袖头1粒扣"),
 ("Fitted body, length to high hip; straight hem, 2 cm hem allowance, double-turned 1 cm", "修身款，衣长至上臀，平下摆，折边2cm（双折1cm）")])}</div>
<div><h3>Original sketch 原始草图</h3><img class="sk" src="img/sk-1.jpg"></div></div></section>''')

pages.append(f'''<section class="page">{header("Shirt — Measurement spec & grading", "衬衫 — 尺寸表及放码", sp['style'], 3, "Finished garment, cm · ★ = sample size")}
<div class="cols-spec"><div class="measimg"><img src="img/shirt_measure.jpg"><p class="note">Measure flat, buttoned, circumferences = 2 × flat width. <span class="zh">平铺扣好测量，围度 = 平铺宽 × 2。</span></p></div>
<div>{pom_table(sp, gs)}
<p class="note"><b>Note E (sleeve 74):</b> measured from shoulder point to cuff edge per sketch. 74 is long vs. inner sleeve 52 — if 74 was taken from centre back neck, please tell us; factory to check on proto. <span class="zh">E 袖长74cm按肩点至袖口测量；若为后中领点量起请告知，打样时核对。</span></p></div></div></section>''')

pages.append(f'''<section class="page">{header("Shirt — Size set & pattern pieces", "衬衫 — 齐码对比及裁片", sp['style'], 4, "Same scale, XS → XL")}
<img class="lineup" src="img/shirt_sizes.jpg">
<div class="cols2"><div><h3>Pattern pieces (size M, net) 裁片（M码，净样）</h3><img class="sk" src="img/sk-2.jpg"></div>
<div><h3>Cutting list 裁片清单</h3><table class="bom"><thead><tr><th>#</th><th>Piece 裁片</th><th>Qty 数量</th><th>Fusing 粘衬</th></tr></thead><tbody>
<tr><td>1</td><td>Back (on fold) 后片（连折）</td><td>1</td><td>–</td></tr>
<tr><td>–</td><td>Back yoke 育克 <span class="tbc">TBC</span></td><td>2 (self + lining)</td><td>–</td></tr>
<tr><td>2</td><td>Front side panel 前侧片</td><td>2</td><td>–</td></tr>
<tr><td>3</td><td>Front centre panel 前中片</td><td>2</td><td>–</td></tr>
<tr><td>4</td><td>Sleeve 袖片</td><td>2</td><td>–</td></tr>
<tr><td>5</td><td>Cuff 袖头 25 × 6</td><td>4</td><td>✓</td></tr>
<tr><td>6</td><td>Collar 领面/领里</td><td>2</td><td>✓</td></tr>
<tr><td>7</td><td>Collar stand 领座</td><td>2</td><td>✓</td></tr>
<tr><td>8</td><td>Button placket 门襟 50.5 × 3</td><td>2</td><td>✓</td></tr>
</tbody></table><p class="note">Add 1 cm seam allowance, 2 cm hem allowance. Grain line parallel to CF. Pattern pieces show sample size M; grade per spec table. <span class="zh">缝份1cm，下摆2cm。丝缕与前中线平行。按尺寸表放码。</span></p></div></div></section>''')

pages.append(f'''<section class="page">{header("Shirt — Construction & BOM", "衬衫 — 工艺及物料", sp['style'], 5)}
<div class="cols2"><div><h3>Construction 工艺要求</h3>{li([
 ("Stitch density 14–16 SPI, thread colour-matched", "针距每英寸14–16针，配色线"),
 ("Side, princess & sleeve seams: 1 cm, 3-thread overlock, pressed to back; princess seams edge-stitched 0.1 cm", "侧缝、公主线、袖底缝：1cm 三线包缝，倒向后片；公主线压0.1cm明线"),
 ("Collar & cuffs: edge topstitch 0.6 cm; collar points sharp and symmetrical", "领子、袖头压0.6cm明线；领尖对称尖挺"),
 ("Buttonholes 1.5 cm: placket vertical, collar stand & cuff horizontal", "扣眼1.5cm：门襟竖眼，领座与袖头横眼"),
 ("Sleeve placket: continuous bound placket 10 cm (TBC)", "袖衩：包边袖衩10cm（待确认）"),
 ("Hem: 2 cm allowance, double-turned 1 cm, edge-stitched", "下摆：折边2cm，双折1cm，压边线"),
 ("Final press, no shine, no fusing bubbles; 1 spare button sewn on care label", "成品整烫，无极光、无起泡；备用扣1粒缝于洗水唛")])}</div>
<div><h3>Bill of materials 物料清单</h3>{bom([
 ("Shell fabric", "面料", "Lyocell (Tencel™) or lyocell-linen poplin, 110–130 g/m², pre-shrunk ≤3%", "Off-white (Pantone TBC)", "≈1.4 m @ 145 cm", True),
 ("Fusible interlining", "粘合衬", "Woven fusible, light weight — collar, stand, cuffs, placket", "White", "0.3 m", False),
 ("Buttons", "纽扣", "4-hole, 11.5 mm (18L), shell-effect", "Match fabric", "6+1+2+1 spare = 10", True),
 ("Sewing thread", "缝纫线", "100% polyester core-spun Tex 27", "Match", "—", False),
 ("Main label", "主标", "sole&luna woven label, CB neck inside stand", "Brand", "1", True),
 ("Size label", "尺码标", "Woven, under main label", "Brand", "1", True),
 ("Care / content label", "洗水唛", "Left side seam, 8 cm above hem — content, care, origin", "White", "1", True),
 ("Hang tag + polybag", "吊牌 + 胶袋", "Brand hang tag, 1 pc per bag, suffocation warning", "—", "1", True)])}</div></div></section>''')

# ---------------- TROUSERS
pp, gp = S['PANTS'], S['gp']
pages.append(f'''<section class="page">{header("Trousers — 3D views", "西裤 — 3D 视图", pp['style'], 6, "Sample size L (42) · straight-wide leg, full length, navy pinstripe")}
{views('pants', VIEWS)}
<div class="cols2"><div><h3>Design details 款式细节</h3>{li([
 ("Navy pinstripe suiting; stripes run on the straight grain and must match at CF, CB and side seams", "藏青细条纹西装面料；条纹沿直丝，前中、后中、侧缝须对条"),
 ("Waistband 4 cm, 1 button + front zip fly (wearer's left)", "腰头4cm，1粒扣 + 前门襟拉链（门襟在左）"),
 ("5 belt loops: CB, 2 back, 2 front", "5个裤袢：后中1个，后片2个，前片2个"),
 ("Back: 2 darts + 2 double-welt pockets (TBC)", "后片：2个省 + 2个双嵌线口袋（待确认）"),
 ("Straight-wide leg, permanent pressed crease front & back", "直筒阔腿，前后挺缝线永久定型"),
 ("Hem 4 cm turn-up, blind stitched", "脚口4cm折边，暗缲针")])}</div>
<div><h3>Original sketch 原始草图</h3><img class="sk" src="img/sk-3.jpg"></div></div></section>''')

pages.append(f'''<section class="page">{header("Trousers — Measurement spec & grading", "西裤 — 尺寸表及放码", pp['style'], 7, "Finished garment, cm · ★ = sample size")}
<div class="cols-spec"><div class="measimg two"><img src="img/pants_measure.jpg"><img src="img/pants_measure_side.jpg"><p class="note">Measure flat, closed; circumferences = 2 × flat width. <span class="zh">平铺扣好测量，围度 = 平铺宽 × 2。</span></p></div>
<div>{pom_table(pp, gp)}
<p class="note"><b>Inseam</b> kept at 85 cm for all sizes (one leg length). <b>Waist 94</b> was given on the L/XL sample; please check the XS waist (82) on the fit model before the size set. <span class="zh">内长全码统一85cm。腰围94为L码样衣尺寸，齐码前请在试穿模特上核对XS腰围(82)。</span></p></div></div></section>''')

pages.append(f'''<section class="page">{header("Trousers — Size set & pattern pieces", "西裤 — 齐码对比及裁片", pp['style'], 8, "Same scale, XS → XL")}
<img class="lineup" src="img/pants_sizes.jpg">
<div class="cols2"><div><h3>Pattern pieces (size L, net) 裁片（L码，净样）</h3><img class="sk" src="img/sk-4.jpg"></div>
<div><h3>Cutting list 裁片清单</h3><table class="bom"><thead><tr><th>#</th><th>Piece 裁片</th><th>Qty 数量</th><th>Fusing 粘衬</th></tr></thead><tbody>
<tr><td>1</td><td>Front leg 前片</td><td>2</td><td>–</td></tr>
<tr><td>2</td><td>Back leg (3 cm CB inlay) 后片（后中留3cm）</td><td>2</td><td>–</td></tr>
<tr><td>3</td><td>Waistband 98 × 4 腰头</td><td>2</td><td>✓</td></tr>
<tr><td>4</td><td>Fly facing 18 × 5 门襟贴</td><td>1</td><td>✓</td></tr>
<tr><td>5</td><td>Fly shield 18 × 6 (folded) 里襟</td><td>1</td><td>✓</td></tr>
<tr><td>6</td><td>Belt loops 8 × 1 finished 裤袢</td><td>5</td><td>–</td></tr>
<tr><td>7</td><td>Back pocket bag 16 × 18 后袋布 <span class="tbc">TBC</span></td><td>2</td><td>–</td></tr>
<tr><td>8</td><td>Welt 15 × 3 嵌线 <span class="tbc">TBC</span></td><td>2</td><td>✓</td></tr>
</tbody></table><p class="note">Add 1 cm seam allowance, 4 cm hem. Grain arrow parallel to pinstripes. Front/back split of thigh, knee and hem is a proposal (thigh 32+36, knee 28+32, hem 26+30). <span class="zh">缝份1cm，脚口4cm。丝缕与条纹平行。前后片分配为建议值。</span></p></div></div></section>''')

pages.append(f'''<section class="page">{header("Trousers — Construction & BOM", "西裤 — 工艺及物料", pp['style'], 9)}
<div class="cols2"><div><h3>Construction 工艺要求</h3>{li([
 ("Stitch density 11–12 SPI, thread colour-matched", "针距每英寸11–12针，配色线"),
 ("All seams 1 cm, 3-thread overlock each edge separately, pressed open (tailored finish)", "所有缝份1cm，单边三线包缝，分缝烫平（西装做法）"),
 ("CB seam with 3 cm inlay for alteration", "后中缝留3cm放量"),
 ("Stripe matching at CF, CB, side seams, waistband — max. 0.2 cm offset", "前中、后中、侧缝、腰头对条，误差≤0.2cm"),
 ("Zip fly with J-stitch 3.5 cm from CF; bar-tack at bottom", "门襟J形明线距前中3.5cm，底部打枣"),
 ("Belt loops & welt pocket ends bar-tacked", "裤袢及嵌线袋两端打枣"),
 ("Permanent crease, final press with press cloth — no shine", "挺缝线定型，垫布整烫，无极光"),
 ("Hem 4 cm blind stitch", "脚口4cm暗缲")])}</div>
<div><h3>Bill of materials 物料清单</h3>{bom([
 ("Shell fabric", "面料", "Pinstripe suiting, 240–280 g/m², stripe ≈1.3 cm apart (match photo)", "Navy / light stripe", "≈1.3 m @ 150 cm", True),
 ("Pocketing", "袋布", "Poly-cotton pocketing", "Navy", "0.3 m", False),
 ("Fusible interlining", "粘合衬", "Waistband, fly, welts", "Black/navy", "0.2 m", False),
 ("Zipper", "拉链", "YKK #3 closed-end, auto-lock, 18 cm", "Navy", "1", True),
 ("Waistband button", "腰头扣", "4-hole 20 mm (32L), horn-effect; + inner hook & bar (TBC)", "Navy", "1", True),
 ("Sewing thread", "缝纫线", "100% polyester core-spun Tex 40", "Navy", "—", False),
 ("Main + size label", "主标 + 尺码标", "sole&luna woven, CB waistband inside", "Brand", "1+1", True),
 ("Care / content label", "洗水唛", "Left side seam inside, 10 cm below waistband", "White", "1", True),
 ("Hang tag + hanger/polybag", "吊牌 + 衣架/胶袋", "Folded or on trouser hanger (TBC)", "—", "1", True)])}</div></div></section>''')

# ---------------- open items
pages.append(f'''<section class="page">{header("Open items, quality & packing", "待确认事项、质量及包装", "SH01 / PT01", 10)}
<div class="cols2"><div><h3>To confirm before proto 打样前待确认</h3><ol class="open">
<li>Fabric composition, weight and colour (swatch / Pantone) for both styles. <span class="zh">两款面料成分、克重、颜色（色卡/潘通号）。</span></li>
<li>Shirt: across shoulder 38, neck 37, CB length 56, cuff 6 — proposed values. <span class="zh">衬衫肩宽、领围、后中长、袖头高为建议值。</span></li>
<li>Shirt: sleeve length 74 — measuring start point (shoulder point or CB neck). <span class="zh">袖长74的起量点。</span></li>
<li>Shirt front: sketch shows 2 seams per side, pattern shows 1 princess seam — pattern (1 seam) is followed unless advised. <span class="zh">前片：草图每边2条线，纸样为1条公主线，暂按纸样。</span></li>
<li>Trousers: hip 108 proposed; front pockets yes/no; back welt pockets yes/no. <span class="zh">西裤臀围108为建议值；是否有前袋、后嵌线袋。</span></li>
<li>Labels, hang tags, packaging artwork — supplied by sole&amp;luna. <span class="zh">商标、吊牌、包装设计由品牌提供。</span></li>
<li>Order quantity per size, target FOB price, delivery date — to follow. <span class="zh">各码数量、目标价格、交期另行通知。</span></li>
<li>Sample sizes: shirt measured on S/M sample → set as M; trousers on L/XL sample → set as L. Trousers waist 94 gives XS waist 82 — check on fit model. <span class="zh">样衣码：衬衫按M，西裤按L；西裤腰围94推出XS为82，请在试穿模特上核对。</span></li>
</ol></div>
<div><h3>Quality 质量要求</h3>{li([
 ("Measurements within tolerance shown in spec tables", "尺寸在尺寸表公差范围内"),
 ("Fabric shrinkage test before cutting (≤3% shirt, ≤2% trousers)", "裁剪前做缩水测试（衬衫≤3%，西裤≤2%）"),
 ("Colour fastness ≥ grade 4; no shade difference within one garment", "色牢度≥4级；同件无色差"),
 ("Clean finish inside, no loose threads, no needle marks", "内里干净，无线头、无针孔")])}
<h3>Packing 包装</h3>{li([
 ("1 pc per polybag, folded with tissue; shirt buttoned on board (TBC)", "每件独立胶袋，拷贝纸折叠；衬衫扣好衬板（待确认）"),
 ("Cartons by size ratio, carton marks: style, colour, size breakdown, qty, gross/net weight", "按尺码配比装箱，箱唛：款号、颜色、尺码、数量、毛净重")])}
<h3>Sample submission 样衣提交</h3>{li([
 ("Proto sample + measurement report + photos (front/back/side on mannequin)", "样衣 + 尺寸报告 + 人台正/背/侧照片")])}
<table class="sign"><tr><th>Approval 确认</th><th>Name 姓名</th><th>Signature 签名</th><th>Date 日期</th></tr>
<tr><td>sole&amp;luna</td><td></td><td></td><td></td></tr><tr><td>Factory 工厂</td><td></td><td></td><td></td></tr></table></div></div></section>''')

for i,(t,zh) in enumerate([('Shirt sketch — open','衬衫草图'),('Shirt sketch — pattern pieces','衬衫裁片草图'),('Trousers sketch — open','西裤草图'),('Trousers sketch — pattern pieces','西裤裁片草图')]):
    pages.append(f'<section class="page">{header("Appendix — original sketch (Hebrew)", "附录 — 原始草图（希伯来语）", "SH01 / PT01", 11+i, t+" · "+zh+" · letters A–H match the POM codes in the spec tables 字母与尺寸表POM代码对应")}<img class="appx" src="img/sk-{i+1}.jpg"></section>')
CSS = open('pack.css').read()
doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>sole&luna Tech Pack SH01 PT01</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
open('techpack.html', 'w').write(doc)
print('ok', len(pages))
