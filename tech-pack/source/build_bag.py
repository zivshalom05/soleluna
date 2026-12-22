import html
DATE, VER, STYLE = '2026-12-22', 'v1.0', 'SL-PK-TB01'
e = html.escape; pages = []
def page(title, zh, sub, body, cls=''):
    n = len(pages) + 1
    pages.append(f'''<section class="page {cls}"><header><div class="brand bcap">SOLE <span>&amp;</span> LUNA</div>
<div class="ttl"><h1>{e(title)} <span class="zh">{e(zh)}</span></h1><div class="sub">{e(sub)}</div></div>
<div class="meta"><div>Style 款号 <b>{STYLE}</b></div><div>Version 版本 <b>{VER}</b> · {DATE}</div><div>Page 页 {n}</div></div></header>{body}</section>''')
def li(items, tag='ul'): return f'<{tag}>' + ''.join(f'<li><b>{e(a)}</b><br><span class="zh">{e(b)}</span></li>' for a, b in items) + f'</{tag}>'
TBC = ' <span class="tbc">TBC 待确认</span>'
def fig(src, en, zh, cls=''): return f'<figure class="{cls}"><img src="img/{src}.jpg"><figcaption>{en} <span class="zh">{zh}</span></figcaption></figure>'

# ---------------- page 1: 3D views ----------------
VIEWS = [('front', 'Front', '正面'), ('back', 'Back', '背面'), ('left', 'Side', '侧面'), ('q_front', '3/4 front', '前45°'), ('q_back', '3/4 back', '后45°')]
views = '<div class="views">' + ''.join(f'<figure><img src="img/bag_{v}.jpg"><figcaption>{a} <span class="zh">{b}</span></figcaption></figure>' for v, a, b in VIEWS) + '</div>'
page("Fabric tote bag (garment packaging) — 3D views", "布袋（服装包装袋）— 3D 视图", "Reusable bag that every customer order is packed in · made from the SAME fabric as the garments · 每个订单的包装袋，使用与服装相同的面料",
f'''{views}<div class="cols2"><div><h3>Design details 款式细节</h3>{li([
 ("SAME FABRIC AS THE GARMENTS — same linen / linen-lyocell quality, cut from the same rolls (cutting-room remnants may be used). Not canvas, not non-woven", "与服装相同的面料 — 同品质亚麻/亚麻天丝，可用同批面料及裁床余料。不是帆布，不是无纺布"),
 ("Flat tote with boxed bottom: 42 cm wide × 45 cm high (flat), 10 cm bottom gusset — stands 32 × 10 cm at the base, 40 cm high", "方底托特袋：平铺宽42 × 高45cm，底宽10cm — 撑开后底32×10cm，高40cm"),
 ("ONE body piece folded at the bottom — no bottom seam. Two side seams only, FRENCH SEAMS (no overlock visible inside)", "袋身一片，底部对折无缝；仅两条侧缝，来去缝（内部不见包缝）"),
 ("Two self-fabric handles 2.5 cm wide, 4-ply, shoulder length (56 cm visible). Ends caught under the top hem, handle folded up over the hem and box-X stitched", "两条本布提手，宽2.5cm，四层，可肩背（可见长56cm）；端头压在袋口折边下，提手向上翻折后车方框交叉线"),
 ("Top edge: 3 cm double-fold hem, 2 rows of topstitching. Open top, no closure, no lining", "袋口：3cm双折边，压两道线；敞口，无扣，无里布"),
 ("Logo screen-printed: full logo on the FRONT, small SL monogram on the BACK (page 4)", "丝网印花：正面完整标志，背面小SL徽标（见第4页）")])}</div>
<div><h3>Inside and bottom 内部及底部</h3><div class="two-img b">{fig('bag_top_in', 'Open top, inside', '袋口及内部')}{fig('bag_bottom_c', 'Bottom: fold line in the middle (no seam), boxed corner seam at each end', '袋底：中间为底折线（无缝），两端为方底角缝')}</div>
<p class="note">3D model = shape reference. Dimensions on page 2 are binding. Colour shown: natural / ecru — final colour per brand.{TBC} <span class="zh">3D模型仅供外观参考，尺寸以第2页为准。图示颜色为本色/米色，最终颜色由品牌确认。</span></p></div></div>''')

# ---------------- page 2: measurements + capacity ----------------
POM = [
 ('A', "Width, flat (side seam to side seam)", "袋宽（平铺，侧缝至侧缝）", "רוחב (שטוח)", '42', '±1'),
 ('B', "Height, flat (top edge to bottom fold) — standing height when boxed ≈ 40", "袋高（平铺，袋口至底折）— 撑开后高约40", "גובה (שטוח)", '45', '±1'),
 ('C', "Bottom gusset depth (boxed corners)", "底宽（方底角）", "עומק תחתית", '10', '±0.5'),
 ('H', "Base width when boxed (= A − C)", "撑开后底长（= A − C）", "רוחב הבסיס", '32', '±1'),
 ('K', "Handle length, visible (top edge to top edge, along the handle)", "提手可见长度（袋口至袋口，沿提手量）", "אורך ידית גלוי", '56', '±1'),
 ('D', "Handle drop (top edge to top of handle) — reference", "提手高度（袋口至提手顶）— 参考", "גובה ידית", '≈26', '—'),
 ('E', "Between the two legs of one handle, centre to centre (each leg 14 cm from side seam)", "同一提手两端中心距（各距侧缝14cm）", "מרחק בין רגלי הידית", '14', '±0.5'),
 ('F', "Handle width, finished (4-ply)", "提手成品宽（四层）", "רוחב ידית", '2.5', '±0.2'),
 ('G', "Top hem depth (double fold)", "袋口折边宽（双折）", "מכפלת עליונה", '3', '±0.2'),
 ('P', "FRONT print width (full logo; height ≈ 12.5)", "正面印花宽（完整标志，高约12.5）", "רוחב הדפס קדמי", '22', '±0.5'),
 ('Q', "Top edge to top of FRONT print", "袋口至正面印花上沿", "מרחק מהשפה להדפס", '12.5', '±0.5'),
 ('R', "BACK print: SL monogram diameter", "背面印花：SL徽标直径", "קוטר מונוגרמה בגב", '7', '±0.3'),
 ('S', "Top edge to centre of BACK monogram (centred left–right)", "袋口至背面徽标中心（左右居中）", "מרחק מהשפה למרכז המונוגרמה", '31', '±0.5'),
]
rows = ''.join(f'<tr><td class="code">{c}</td><td class="pom"><b>{e(en)}</b><br><span class="zh">{e(zh)}</span> <span class="he" dir="rtl">{e(he)}</span></td><td class="num base">{v}</td><td class="num">{t}</td></tr>' for c, en, zh, he, v, t in POM)
page("Tote bag — Measurements & capacity", "尺寸及容量", "Finished bag, cm, measured flat and empty · one size · 成品尺寸，平铺空袋测量，均码",
f'''<div class="m-top"><div><div class="mimg"><img src="img/bag_measure.jpg"><img src="img/bag_measure_side.jpg"></div><p class="note">Letters = codes in the table. Measure flat and empty. <span class="zh">字母=表中代码；平铺空袋测量。</span></p></div>
<div><table class="spec compact"><thead><tr><th>Code</th><th>Point of measure 测量部位</th><th class="base">cm</th><th>Tol. 公差</th></tr></thead><tbody>{rows}</tbody></table></div></div>
<h3>What must fit inside 需装入的物品</h3><div class="fitrow"><div class="fit">{fig('bag_xray', 'Front panel shown transparent', '前片透明显示')}{fig('bag_xray_front', 'Front: shirt in front, trousers behind', '正面：衬衫在前，长裤在后')}{fig('bag_xray_top', 'From above', '俯视')}</div>
<div><p class="note big"><b>Typical order = 1 shirt + 1 trousers, folded.</b><br>Shirt ≈ 26 × 34 × 3 cm (light blue, in front)<br>Trousers ≈ 28 × 38 × 3.5 cm (navy, behind)<br><span class="zh">常规订单 = 1件衬衫 + 1条长裤（折叠）：衬衫约 26×34×3cm（浅蓝，在前），长裤约 28×38×3.5cm（藏青，在后）。</span></p>
<p class="note">Both stand upright inside: ≈ 4 cm spare in width, the folded trousers end 1–2 cm below the top edge. The bag holds up to 3–4 folded garments (stack ≤ 10 cm deep). Folded sizes are estimates — check on the proto bag with real garments; if more headroom is wanted, raise height B to 48.{TBC} <span class="zh">两件可竖放：宽度余约4cm，长裤上沿距袋口1–2cm；最多可装3–4件折叠服装（总厚≤10cm）。折叠尺寸为估算，请用实物在样袋上确认；如需更多余量，袋高B可加至48cm。</span></p></div></div>''')

# ---------------- SVG diagrams ----------------
SV = 'font-family="DejaVu Sans, WenQuanYi Zen Hei, sans-serif"'
def T(x, y, s, size=9, anchor='middle', fill='#1b2233', w='normal'): return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{w}">{e(s)}</text>'
FAB, STC, RED, BLUE = '#b59a6c', '#c41e2c', '#c41e2c', '#1f4fd1'
def hem_svg():
    s = f'<svg viewBox="0 0 300 380" {SV}>' + T(150, 18, 'A · Top hem + handle end', 13, w='bold') + T(150, 34, '袋口折边及提手端（剖面 section）', 10.5, fill='#5a6275')
    s += T(66, 62, 'OUTSIDE 外', 10.5, fill='#5a6275') + T(250, 62, 'INSIDE 内', 10.5, fill='#5a6275')
    s += f'<path d="M134 330 L134 96 Q134 82 150 82 Q168 82 168 96 L168 236 Q168 246 162 246 Q156 246 156 236 L156 208" fill="none" stroke="{FAB}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<path d="M145 150 L145 250 Q145 262 162 262 Q180 262 180 250 L180 44" fill="none" stroke="#6f5a3a" stroke-width="6.500" stroke-linecap="round" stroke-linejoin="round"/>'
    for y, l1, l2 in ((104, 'row 1', '0.3 cm'), (228, 'row 2', '2.7 cm')):
        s += f'<line x1="122" y1="{y}" x2="192" y2="{y}" stroke="{STC}" stroke-width="2" stroke-dasharray="5 2.500"/><line x1="122" y1="{y}" x2="98" y2="{y}" stroke="{STC}" stroke-width=".8"/>' + T(94, y - 1, l1, 11, 'end', STC, 'bold') + T(94, y + 12, l2, 10.5, 'end', STC)
    s += f'<rect x="124" y="118" width="66" height="96" fill="none" stroke="{STC}" stroke-width="1.500" stroke-dasharray="4 2.500"/><line x1="124" y1="166" x2="98" y2="166" stroke="{STC}" stroke-width=".8"/>' + T(94, 159, 'BOX-X', 11, 'end', STC, 'bold') + T(94, 172, 'all layers', 10.5, 'end', STC) + T(94, 185, '方框交叉线', 10, 'end', STC)
    s += f'<line x1="206" y1="82" x2="206" y2="246" stroke="{BLUE}" stroke-width="1.300"/><line x1="200" y1="82" x2="212" y2="82" stroke="{BLUE}" stroke-width="1.300"/><line x1="200" y1="246" x2="212" y2="246" stroke="{BLUE}" stroke-width="1.300"/>' + T(214, 158, 'hem 3 cm', 12, 'start', BLUE, 'bold') + T(214, 173, '折边 3cm', 11, 'start', BLUE)
    s += T(294, 46, 'handle 提手 (4-ply)', 11, 'end', '#6f5a3a', 'bold') + T(214, 112, 'handle folded', 10.5, 'start', '#6f5a3a') + T(214, 125, 'UP over hem', 10.5, 'start', '#6f5a3a')
    s += f'<line x1="145" y1="276" x2="145" y2="268" stroke="#6f5a3a" stroke-width=".8"/>' + T(150, 288, 'handle end tucked 3 cm UNDER the hem', 10.5, fill='#6f5a3a', w='bold') + T(150, 301, '提手端塞入折边内 3cm', 10, fill='#6f5a3a')
    s += T(126, 326, 'body 袋身', 11, 'end', '#6f5a3a')
    s += f'<rect x="14" y="338" width="272" height="36" rx="6" fill="#fff" stroke="#e6dfcc"/>' + T(150, 353, 'Hem raw edge turned under 1 cm — no raw edges', 10) + T(150, 367, '折边毛边内折 1cm，不露毛边', 10, fill='#5a6275')
    return s + '</svg>'
def french_svg():
    s = f'<svg viewBox="0 0 300 380" {SV}>' + T(150, 18, 'B · Side seam = French seam', 13, w='bold') + T(150, 34, '侧缝 = 来去缝', 10.5, fill='#5a6275')
    s += T(20, 66, 'Step 1  第一步', 12, 'start', w='bold') + T(20, 82, 'WRONG sides together, sew 0.5 cm, trim', 10.5, 'start') + T(20, 96, '反面相对，车 0.5cm，修边', 10, 'start', '#5a6275')
    s += f'<path d="M30 124 L200 124 M30 134 L200 134" stroke="{FAB}" stroke-width="5" fill="none"/><line x1="178" y1="108" x2="178" y2="150" stroke="{STC}" stroke-width="2" stroke-dasharray="5 2.500"/>' + T(178, 164, '0.5', 11, fill=STC, w='bold') + T(210, 127, 'raw edge', 10, 'start', '#5a6275') + T(210, 140, '毛边', 10, 'start', '#5a6275')
    s += T(20, 196, 'Step 2  第二步', 12, 'start', w='bold') + T(20, 212, 'Turn. RIGHT sides together, sew 1.0 cm', 10.5, 'start') + T(20, 226, '翻转，正面相对，车 1cm，包住毛边', 10, 'start', '#5a6275')
    s += f'<path d="M50 254 L222 254 Q238 254 238 259 Q238 264 222 264 L50 264" stroke="{FAB}" stroke-width="5" fill="none"/><path d="M230 259 L196 259" stroke="{FAB}" stroke-width="6"/><line x1="186" y1="238" x2="186" y2="280" stroke="{STC}" stroke-width="2" stroke-dasharray="5 2.500"/>' + T(186, 294, '1.0', 11, fill=STC, w='bold') + T(246, 262, 'fold 折', 10, 'start', '#5a6275')
    s += f'<rect x="14" y="310" width="272" height="60" rx="6" fill="#fff" stroke="#e6dfcc"/>' + T(150, 328, 'Raw edges fully enclosed.', 11) + T(150, 343, 'NO overlock anywhere on the bag.', 11.5, w='bold') + T(150, 360, '毛边全部包住；全袋不得有包缝线。', 10.5, fill='#5a6275')
    return s + '</svg>'
def corner_svg():
    s = f'<svg viewBox="0 0 300 380" {SV}>' + T(150, 18, 'C · Boxed corner (inside view)', 13, w='bold') + T(150, 34, '方底角（袋内视图）', 10.5, fill='#5a6275')
    s += f'<path d="M30 282 L150 62 L270 282" fill="#efe6d2" stroke="{FAB}" stroke-width="3"/><path d="M30 282 Q90 272 150 282 Q210 292 270 282" fill="none" stroke="{FAB}" stroke-width="1.500" stroke-dasharray="6 4"/><line x1="150" y1="62" x2="150" y2="282" stroke="{FAB}" stroke-width="4"/>'
    s += f'<line x1="90" y1="172" x2="210" y2="172" stroke="{STC}" stroke-width="2.400" stroke-dasharray="6 3"/><line x1="90" y1="177" x2="210" y2="177" stroke="{STC}" stroke-width="1.400" stroke-dasharray="6 3"/>'
    s += f'<line x1="90" y1="150" x2="210" y2="150" stroke="{BLUE}" stroke-width="1.300"/><line x1="90" y1="144" x2="90" y2="156" stroke="{BLUE}" stroke-width="1.300"/><line x1="210" y1="144" x2="210" y2="156" stroke="{BLUE}" stroke-width="1.300"/>' + T(118, 144, '10 cm', 12, fill=BLUE, w='bold')
    s += f'<line x1="244" y1="62" x2="244" y2="172" stroke="{BLUE}" stroke-width="1.300"/><line x1="238" y1="62" x2="250" y2="62" stroke="{BLUE}" stroke-width="1.300"/><line x1="238" y1="172" x2="250" y2="172" stroke="{BLUE}" stroke-width="1.300"/>' + T(254, 120, '5 cm', 12, 'start', BLUE, 'bold')
    s += T(142, 84, 'corner point', 10, 'end', '#6f5a3a') + T(142, 96, '角尖', 10, 'end', '#6f5a3a') + T(156, 250, 'side seam on top,', 10, 'start', '#6f5a3a') + T(156, 263, 'bottom fold under it', 10, 'start', '#6f5a3a') + T(144, 257, '侧缝对齐底折线', 9.5, 'end', '#6f5a3a')
    s += T(150, 196, 'stitch across TWICE + backtack', 11, fill=STC, w='bold') + T(150, 210, '横车两道并回针', 10.5, fill=STC)
    s += f'<rect x="14" y="310" width="272" height="60" rx="6" fill="#fff" stroke="#e6dfcc"/>' + T(150, 328, 'Do NOT cut the triangle off —', 11, w='bold') + T(150, 343, 'fold it flat to the bottom and tack.', 11) + T(150, 360, '三角不剪，折向袋底并固定。', 10.5, fill='#5a6275')
    return s + '</svg>'

# ---------------- page 3: construction ----------------
page("Tote bag — Construction & seams", "工艺及缝制", "Close-up views of the 3D model + sections · 3D模型局部图及剖面图",
f'''<div class="det3">{fig('bag_detail_c', 'Outside: handle attachment and top hem', '外侧：提手固定及袋口折边')}{fig('bag_detail_in_c', 'Inside: hem and handle ends', '内侧：折边及提手端头')}{fig('bag_left_c', 'Side seam and gusset', '侧缝及底宽')}</div>
<div class="cols-con"><div class="dbox">{hem_svg()}</div><div class="dbox">{french_svg()}</div><div class="dbox">{corner_svg()}</div>
<div><h3>Sewing order 缝制顺序</h3>{li([
 ("Print the logos on the flat cut body panel BEFORE sewing (positions page 4)", "缝制前先在裁片上印花（位置见第4页）"),
 ("Handles: fold each 10 cm strip in 4 → 2.5 cm, edge-stitch both edges at 0.2 cm", "提手：10cm布条折成四层→2.5cm，两边各压0.2cm边线"),
 ("Side seams: French seams (diagram B). Body is folded at the bottom — no bottom seam", "侧缝：来去缝（图B）；袋身底部对折，无底缝"),
 ("Boxed corners 10 cm (diagram C)", "方底角10cm（图C）"),
 ("Top hem: turn 1 cm + 3 cm to the inside. Slide each handle end 3 cm UP under the hem from its lower edge (handle hanging down), then topstitch 2 rows — the lower row catches the handle ends", "袋口：内折1cm+3cm；提手端从折边下沿向上塞入3cm（提手朝下），压两道线，下面一道线压住提手端"),
 ("Fold each handle UP over the hem and stitch a box-X 2 × 2 cm through handle + hem + body (diagram A)", "提手向上翻折盖住折边，车2×2cm方框交叉线，穿过提手、折边及袋身（图A）"),
 ("Thread tone-on-tone, 3.5–4 stitches/cm; no raw edges, no overlock, no loose threads; press flat", "配色线，针距3.5–4针/cm；不露毛边，不包缝，无线头；整烫平整")], 'ol')}</div></div>''')

# ---------------- page 4: cutting, print, BOM ----------------
def cut_svg():
    k = 4.2; ox, oy = 40, 46; Wc, Lc = 45, 98
    X = lambda c: ox + c * k; Y = lambda c: oy + c * k
    s = f'<svg viewBox="0 0 520 400" {SV}>' + T(260, 14, 'Cutting plan 裁剪图 — 1 bag = 1 body + 2 handles (cm, incl. seam allowance 含缝份)', 9.5, w='bold')
    s += f'<rect x="{X(0)}" y="{Y(0)}" width="{Lc*k}" height="{Wc*k}" fill="#efe6d2" stroke="{FAB}" stroke-width="2"/>'
    for c in (4, Lc - 4): s += f'<line x1="{X(c)}" y1="{Y(0)}" x2="{X(c)}" y2="{Y(Wc)}" stroke="{STC}" stroke-width="1" stroke-dasharray="4 3"/>'
    for c in (1, Lc - 1): s += f'<line x1="{X(c)}" y1="{Y(0)}" x2="{X(c)}" y2="{Y(Wc)}" stroke="{STC}" stroke-width=".6" stroke-dasharray="2 2"/>'
    for c in (1.5, Wc - 1.5): s += f'<line x1="{X(0)}" y1="{Y(c)}" x2="{X(Lc)}" y2="{Y(c)}" stroke="#8a90a0" stroke-width=".7" stroke-dasharray="3 3"/>'
    s += f'<line x1="{X(49)}" y1="{Y(-2)}" x2="{X(49)}" y2="{Y(Wc+2)}" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="8 3 2 3"/>' + T(X(49), Y(Wc) + 20, 'BOTTOM FOLD 底折线 (no seam)', 8, fill=BLUE, w='bold')
    # prints: front half = left of fold (top edge at c=4), back half = right (top edge at c=94)
    px0 = 4 + 12.5; s += f'<rect x="{X(px0)}" y="{Y(22.5-11)}" width="{12.5*k}" height="{22*k}" fill="none" stroke="#1e2b4a" stroke-width="1.4"/>' + f'<text x="{X(px0+6.25)}" y="{Y(22.5)}" font-size="7.5" text-anchor="middle" fill="#1e2b4a" font-weight="bold" transform="rotate(-90 {X(px0+6.25)} {Y(22.5)})">FRONT 22 × 12.5</text>'
    bx = 94 - 31; s += f'<circle cx="{X(bx)}" cy="{Y(22.5)}" r="{3.5*k}" fill="none" stroke="#1e2b4a" stroke-width="1.4"/>' + T(X(bx), Y(22.5) + 3, 'SL', 8, fill='#1e2b4a', w='bold') + T(X(bx), Y(22.5) + 3.5 * k + 11, 'BACK Ø 7', 7.5, fill='#1e2b4a')
    s += T(X(px0) - 3, Y(22.5 + 11) + 11, '← TOP of logo 标志上方', 7.5, 'start', '#1e2b4a', 'bold') + T(X(bx) + 3.5 * k + 5, Y(22.5) + 3, 'TOP →', 7.5, 'start', '#1e2b4a', 'bold')
    s += T(X(26.5), Y(3.6), 'FRONT half 前片', 8, fill='#6f5a3a', w='bold') + T(X(72), Y(3.6), 'BACK half 后片', 8, fill='#6f5a3a', w='bold')
    s += f'<text x="{X(2.5)}" y="{Y(22.5)}" font-size="7" text-anchor="middle" fill="{STC}" transform="rotate(-90 {X(2.5)} {Y(22.5)})">top hem 1 + 3 袋口折边</text><text x="{X(Lc-2.2)}" y="{Y(22.5)}" font-size="7" text-anchor="middle" fill="{STC}" transform="rotate(-90 {X(Lc-2.2)} {Y(22.5)})">top hem 1 + 3 袋口折边</text>'
    s += f'<line x1="{X(4)}" y1="{Y(22.5)}" x2="{X(px0)}" y2="{Y(22.5)}" stroke="{BLUE}" stroke-width=".9"/>' + T(X(10.2), Y(22.5) - 3, '12.5', 7.5, fill=BLUE, w='bold')
    s += f'<line x1="{X(bx)}" y1="{Y(22.5)-3.5*k-6}" x2="{X(94)}" y2="{Y(22.5)-3.5*k-6}" stroke="{BLUE}" stroke-width=".9"/>' + T(X(79), Y(22.5) - 3.5 * k - 9, '31 to top edge', 7.5, fill=BLUE, w='bold')
    s += f'<line x1="{X(0)}" y1="{Y(-3)}" x2="{X(Lc)}" y2="{Y(-3)}" stroke="{BLUE}" stroke-width="1"/>' + T(X(49), Y(-3) - 3, 'cut length 98 = 2 × (45 + 4)', 8.5, fill=BLUE, w='bold')
    s += f'<line x1="{X(-3)}" y1="{Y(0)}" x2="{X(-3)}" y2="{Y(Wc)}" stroke="{BLUE}" stroke-width="1"/><text x="{X(-3)-4}" y="{Y(22.5)}" font-size="8.5" text-anchor="middle" fill="{BLUE}" font-weight="bold" transform="rotate(-90 {X(-3)-4} {Y(22.5)})">cut width 45 = 42 + 2 × 1.5</text>'
    s += T(X(49) + 4, Y(Wc) - 3, 'side seam allowance 1.5 (French seam) 侧缝缝份1.5', 6.8, 'start', '#5a6275')
    hy = Y(Wc) + 36
    for i in range(2):
        y = hy + i * (10 * k + 10); s += f'<rect x="{X(0)}" y="{y}" width="{68*k}" height="{10*k}" fill="#efe6d2" stroke="{FAB}" stroke-width="2"/>'
        for c in (2.5, 5, 7.5): s += f'<line x1="{X(0)}" y1="{y + c*k}" x2="{X(68)}" y2="{y + c*k}" stroke="#8a90a0" stroke-width=".7" stroke-dasharray="3 3"/>'
        s += T(X(34), y + 5 * k + 3, f'HANDLE {i+1} 提手 — cut 68 × 10, fold in 4 → 2.5 wide', 8, fill='#6f5a3a', w='bold')
    s += T(X(68) + 8, hy + 10 * k - 12, '68 = 56 visible', 7.5, 'start', BLUE) + T(X(68) + 8, hy + 10 * k - 1, '+ 2 × (3 on hem', 7.5, 'start', BLUE) + T(X(68) + 8, hy + 10 * k + 10, '+ 3 under hem)', 7.5, 'start', BLUE) + T(X(68) + 8, hy + 10 * k + 26, 'Grain: lengthwise', 7.5, 'start') + T(X(68) + 8, hy + 10 * k + 37, '直丝', 7.5, 'start', '#5a6275')
    return s + '</svg>'
def bom(rows):
    body = ''.join(f'<tr><td>{e(a)}<br><span class="zh">{e(b)}</span></td><td>{e(c)}</td><td>{e(d)}</td><td class="num">{e(q)}</td><td>{"<span class=tbc>TBC</span>" if t else "✓"}</td></tr>' for a, b, c, d, q, t in rows)
    return f'<table class="bom"><thead><tr><th>Item 物料</th><th>Description 描述</th><th>Colour 颜色</th><th>Qty/bag 用量</th><th>Status</th></tr></thead><tbody>{body}</tbody></table>'
page("Tote bag — Cutting plan, logo print & materials", "裁剪图、印花及物料", "Print on the flat panel before sewing · 缝制前在裁片上印花",
f'''<div class="cols-cut"><div><div class="dbox cut">{cut_svg()}</div>
<div class="art"><figure><img src="img/logo_front.jpg"><figcaption>FRONT artwork 正面图稿 — 22 cm wide</figcaption></figure><figure class="sm"><img src="img/logo_back.jpg"><figcaption>BACK 背面 — Ø 7 cm</figcaption></figure>
<div class="sw"><div><i style="background:#1e2b4a"></i>Navy 藏青 ≈ #1E2B4A</div><div><i style="background:#a98c66"></i>Camel 驼色 ≈ #A98C66</div><p>Pantone refs by brand{TBC}</p></div></div></div>
<div><h3>Logo print 印花</h3>{li([
 ("Water-based screen print, soft hand, 2 colours: navy (monogram + SOLE LUNA) and camel (“&” + tagline)", "水性丝网印，手感柔软，2色：藏青（徽标及SOLE LUNA）、驼色（“&”及标语）"),
 ("FRONT: full logo 22 cm wide, centred left–right, top of artwork 12.5 cm below the top edge", "正面：完整标志宽22cm，左右居中，上沿距袋口12.5cm"),
 ("BACK: SL monogram in ring Ø 7 cm, centred, centre 31 cm below the top edge", "背面：SL圆环徽标直径7cm，居中，中心距袋口31cm"),
 ("TOP of each logo faces the TOP EDGE of the bag (see arrows on the cutting plan) — the two prints point in opposite directions on the flat panel", "两个标志的上方都朝向袋口（见裁剪图箭头）— 在平铺裁片上两个印花方向相反"),
 ("Use ONLY the vector artwork sent by the brand; images here show placement and size only", "只使用品牌提供的矢量文件；本页图片仅表示位置及大小"),
 ("Wash test: no cracking, no bleeding onto the natural fabric", "水洗测试：不开裂，不渗色")])}
<h3>Materials 物料</h3>{bom([
 ("Main fabric", "主面料", "SAME quality as the garments (linen / linen-lyocell), pre-shrunk", "Natural / ecru", "≈ 0.45 m (140 cm wide)", True),
 ("Thread", "缝线", "Tex 40", "Tone-on-tone", "—", False),
 ("Print ink", "印花油墨", "Water-based, 2 colours", "Navy + camel", "—", True),
 ("Interlining / lining / labels", "衬/里布/标", "None", "—", "0", False)])}
<p class="note"><b>Open items:</b> bag colour (natural, or same colour as the garment in the order); fabric consumption per factory marker; Pantone numbers; one proto bag for approval before bulk — pack 1 shirt + 1 trousers inside and send photos. <span class="zh">待确认：袋子颜色（本色，或与订单服装同色）；用料按工厂排料；潘通色号；大货前先做1个样袋确认，并装入1件衬衫+1条长裤拍照。</span></p>
<table class="bom sign"><thead><tr><th>Approval 确认</th><th>Name 姓名</th><th>Signature 签名</th><th>Date 日期</th></tr></thead><tbody><tr><td>SOLE &amp; LUNA</td><td></td><td></td><td></td></tr><tr><td>Factory 工厂</td><td></td><td></td><td></td></tr></tbody></table></div></div>''')

CSS = open('pack.css').read() + open('bag.css').read()
open('bag.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>SOLE & LUNA tote bag tech pack {VER}</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
print('ok', len(pages))
