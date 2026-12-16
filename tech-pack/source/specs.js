// sole&luna — measurement specs, 4 styles. Finished garment, cm. Source: "SOLENLUNA – מידות לדגמים הבאים" (13.12.2026)
// pom: [code, modelKey, en, zh, he, values (aligned to sizes), grade text, tolerance, status]
// status: '' given by brand · 'tbc' proposed, to confirm · 'measure' missing, placeholder for the 3D model only
const W = ['XS', 'S', 'M', 'L', 'XL'], M = ['S', 'M', 'L', 'XL'];
const c = (v) => Array(5).fill(v), c4 = (v) => Array(4).fill(v);

export const STYLES = {
  wshirt: {
    style: 'SL-W-SH01', base: 'S', sizes: W, gender: 'W', kind: 'shirt',
    name: { en: "Women's linen shirt — relaxed hourglass", zh: '女士亚麻衬衫（宽松沙漏廓形）', he: 'חולצת נשים' },
    poms: [
      ['A', 'chest', 'Chest circumference (1 cm below armhole)', '胸围（袖窿下1cm）', 'היקף חזה', [90, 95, 100, 105, 111], '+5/5/6', 1, ''],
      ['B', 'waist', 'Waist circumference (hourglass, narrowest point)', '腰围（最细处）', 'היקף מותן', [77, 82, 87, 92, 98], '+5/5/6', 1, ''],
      ['C', 'hem', 'Hem circumference', '下摆围', 'היקף תחתית', [90, 95, 100, 105, 111], '+5/5/6', 1, ''],
      ['D', 'side', 'Side length (armhole to hem) — "inner waist length"', '侧缝长（袖窿底至下摆）', 'אורך מותן פנימי', [33, 34, 35, 36, 37], '+1', 0.5, 'tbc'],
      ['E', 'sleeveOut', 'Sleeve length, outer', '袖长（外侧）', 'אורך זרוע חיצוני', [73, 74, 75, 76, 77], '+1', 1, ''],
      ['F', 'sleeveIn', 'Sleeve length, underarm (to cuff edge)', '袖底缝长（至袖口边）', 'אורך זרוע פנימי', [51.5, 52, 52.5, 53, 53.5], '+0.5', 1, ''],
      ['G', 'bicep', 'Bicep circumference', '袖肥', 'היקף זרוע עליונה', [32.5, 34, 35.5, 37, 38.5], '+1.5', 0.5, ''],
      ['H', 'cuff', 'Sleeve opening / cuff circumference', '袖口围', 'היקף זרוע תחתון', [22, 23, 24, 25, 26], '+1', 0.5, ''],
      ['I', 'cb', 'Body length, centre back (HPS to hem)', '后中长', 'אורך גוף – מרכז גב', [54, 56, 58, 60, 62], '+2', 1, 'measure'],
      ['J', 'shoulder', 'Across shoulder', '肩宽', 'רוחב כתפיים', [35.8, 37, 38.2, 39.4, 40.6], '+1.2', 0.5, 'tbc'],
      ['K', 'neck', 'Neck circumference (collar stand, buttoned)', '领围（领座，扣好）', 'היקף צווארון', [35, 36, 37, 38, 39], '+1', 0.5, 'tbc'],
      ['L', 'cuffH', 'Cuff height', '袖口高', 'גובה חפת', c(6), '0', 0.3, 'tbc'],
      ['M', 'collarPt', 'Collar point length', '领尖长', 'אורך חוד צווארון', c(7), '0', 0.3, 'tbc'],
      ['N', 'stand', 'Collar stand height (CB)', '领座高（后中）', 'גובה עומד צווארון', c(3), '0', 0.2, 'tbc'],
      ['O', 'placket', 'Placket width', '门襟宽', 'רוחב פס כפתורים', c(3), '0', 0.2, 'tbc'],
    ],
  },
  wpants: {
    style: 'SL-W-PT01', base: 'L', sizes: W, gender: 'W', kind: 'pants',
    name: { en: "Women's tailored trousers — straight-wide leg", zh: '女士直筒阔腿西裤', he: 'מכנס נשים' },
    poms: [
      ['A', 'waist', 'Waist circumference, relaxed (elastic not stretched)', '腰围（放松，松紧不拉开）', 'היקף מותניים', [82, 86, 90, 94, 98], '+4', 1, ''],
      ['A2', 'waistStr', 'Waist circumference, elastic fully stretched', '腰围（松紧拉开）', 'היקף מותן כשהגומי מתוח', [90, 94, 98, 102, 106], '+4', 1, 'tbc'],
      ['B', 'frontRise', 'Front rise (incl. waistband, button to crotch seam)', '前裆长（含腰头）', 'אורך קדמי (כפתור עד מפשעה)', [28.5, 29, 29.5, 30, 30.5], '+0.5', 0.5, ''],
      ['C', 'backRise', 'Back rise (incl. waistband)', '后裆长（含腰头）', 'אורך אחורי, קו ישבן', [37, 38, 39, 40, 41], '+1', 0.5, ''],
      ['D', 'inseam', 'Inseam (same for all sizes)', '内长（全码相同）', 'אורך רגל פנימי', c(85), '0', 1, ''],
      ['E', 'outseam', 'Outseam (incl. waistband)', '外长（含腰头）', 'אורך רגל חיצוני', [110.5, 111, 111.5, 112, 112.5], '+0.5', 1, ''],
      ['F', 'thigh', 'Thigh circumference (2.5 cm below crotch)', '大腿围（裆下2.5cm）', 'היקף ירך עליונה', [60.5, 63, 65.5, 68, 70.5], '+2.5', 1, ''],
      ['G', 'knee', 'Knee circumference', '膝围', 'היקף ברך', [54, 56, 58, 60, 62], '+2', 0.5, ''],
      ['H', 'leg', 'Leg opening circumference', '脚口围', 'היקף רגל תחתונה', [50, 52, 54, 56, 58], '+2', 0.5, ''],
      ['I', 'hip', 'Hip / seat circumference (18 cm below waist)', '臀围（腰下18cm）', 'היקף אגן', [96, 100, 104, 108, 112], '+4', 1, 'tbc'],
      ['J', 'wb', 'Waistband height', '腰头高', 'גובה חגורה', c(4), '0', 0.2, ''],
      ['K', 'hemAllow', 'Hem allowance (turn-up inside)', '脚口折边', 'מכפלת', c(4), '0', 0.2, ''],
      ['L', 'zip', 'Zip opening length', '门襟拉链长', 'אורך רוכסן', c(18), '0', 0.5, 'tbc'],
      ['M', 'shorten', 'Length shortened when hem is buttoned up inside', '裤脚内扣后缩短量', 'קיצור האורך בקיפול לכפתור', c(6), '0', 0.5, 'tbc'],
    ],
  },
  mshirt: {
    style: 'SL-M-SH01', base: 'L', sizes: M, gender: 'M', kind: 'shirt',
    name: { en: "Men's linen shirt — custom fit", zh: '男士亚麻衬衫', he: 'חולצת גברים' },
    poms: [
      ['A', 'chest', 'Chest circumference (2.5 cm below armhole)', '胸围（袖窿下2.5cm）', 'היקף חזה', [108, 116, 125, 135], '+8/9/10', 1, 'measure'],
      ['B', 'waist', 'Waist circumference', '腰围', 'היקף מותן', [103, 111, 120, 130], '+8/9/10', 1, ''],
      ['C', 'hem', 'Hem sweep (flat width × 2)', '下摆围', 'רוחב תחתית ×2', [106, 114, 123, 133], '+8/9/10', 1, 'measure'],
      ['D', 'shoulder', 'Shoulder width (sleeve seam to sleeve seam)', '肩宽（袖窿缝至袖窿缝）', 'רוחב כתפיים', [45, 47, 49, 51.5], '+2/2/2.5', 0.5, 'measure'],
      ['E', 'shoulderLen', 'Shoulder length, one side (neck to shoulder end)', '小肩长（单侧）', 'אורך טרפז', [15, 16, 17, 18], '+1', 0.5, ''],
      ['F', 'frontLen', 'Front length (without collar)', '前衣长（不含领）', 'אורך קדמי', [71, 73.5, 76, 78.5], '+2.5', 1, ''],
      ['G', 'cb', 'Centre back length (without collar)', '后中长（不含领）', 'אורך אחורי', [80, 82.5, 85, 87.5], '+2.5', 1, ''],
      ['H', 'sleeveOut', 'Outer sleeve length (shortened from 70 to 67 at L)', '袖长（外侧；L码由70改为67）', 'אורך שרוול חיצוני', [64, 65.5, 67, 68.5], '+1.5', 1, ''],
      ['I', 'sleeveIn', 'Underarm sleeve incl. cuff (shortened from 57 to 54 at L)', '袖底缝长（含袖头；L码由57改为54）', 'אורך שרוול פנימי', [52, 53, 54, 55], '+1', 1, ''],
      ['J', 'bicep', 'Bicep circumference', '袖肥', 'היקף זרוע עליונה', [56, 58, 60, 62], '+2', 0.5, ''],
      ['K', 'cuff', 'Cuff circumference', '袖口围', 'היקף שרוול (חפת)', [24, 25, 26, 27], '+1', 0.5, ''],
      ['L', 'cuffH', 'Cuff height', '袖口高', 'גובה חפת', c4(6), '0', 0.3, ''],
      ['M', 'neck', 'Neck circumference (collar stand, buttoned)', '领围（领座，扣好）', 'היקף צווארון', [38, 39.5, 41, 42.5], '+1.5', 0.5, 'tbc'],
    ],
    extra: { collarPt: 7.5, stand: 3.5, placket: 3.5 },
  },
  mpants: {
    style: 'SL-M-PT01', base: 'L', sizes: M, gender: 'M', kind: 'pants',
    name: { en: "Men's linen trousers — tapered leg, hidden elastic waist", zh: '男士亚麻锥形裤（暗藏松紧腰）', he: 'מכנס גברים' },
    poms: [
      ['A', 'waist', 'Waist circumference, relaxed (elastic not stretched)', '腰围（放松，松紧不拉开）', 'מותן במנוחה', [77, 81, 85, 91], '+4/4/6', 1, ''],
      ['A2', 'waistStr', 'Waist circumference, elastic fully stretched', '腰围（松紧拉开）', 'מותן כשהגומי מתוח', [85, 89, 93, 99], '+4/4/6', 1, 'tbc'],
      ['B', 'hip', 'Seat / hip circumference', '臀围', 'היקף מושב (ירכיים)', [98, 102, 106, 112], '+4/4/6', 1, ''],
      ['C', 'thigh', 'Thigh circumference (narrowed)', '大腿围（已改窄）', 'היקף ירך', [59, 61, 63, 66], '+2/2/3', 1, ''],
      ['D', 'knee', 'Knee circumference (narrowed)', '膝围（已改窄）', 'היקף ברך', [46, 48, 50, 52], '+2', 0.5, ''],
      ['E', 'leg', 'Leg opening circumference (narrowed)', '脚口围（已改窄）', 'היקף פתח רגל', [36, 38, 40, 42], '+2', 0.5, ''],
      ['F', 'frontRise', 'Front rise (incl. waistband)', '前裆长（含腰头）', 'עליה קדמית', [29, 30, 31, 32], '+1', 0.5, ''],
      ['G', 'backRise', 'Back rise (incl. waistband)', '后裆长（含腰头）', 'עליה אחורית', [35.5, 36.5, 37.5, 39], '+1/1/1.5', 0.5, ''],
      ['H', 'inseam', 'Inseam', '内长', 'אורך פנימי', [76, 76.5, 77, 77.5], '+0.5', 1, ''],
      ['I', 'outseam', 'Outseam (incl. waistband)', '外长（含腰头）', 'אורך חיצוני', [105, 106.5, 108, 109.5], '+1.5', 1, ''],
      ['J', 'wb', 'Waistband height', '腰头高', 'גובה חגורה', c4(4), '0', 0.2, ''],
      ['K', 'pocket', 'Side pocket opening', '侧袋口长', 'פתח כיס צד', [16, 16, 17, 17], '—', 0.5, ''],
      ['L', 'shorten', 'Length shortened when hem is buttoned up inside', '裤脚内扣后缩短量', 'קיצור האורך בקיפול לכפתור', c4(6), '0', 0.5, 'tbc'],
    ],
  },
};

export function graded(spec, size) {
  const i = spec.sizes.indexOf(size), out = { ...(spec.extra || {}) };
  for (const p of spec.poms) { out[p[0]] = p[5][i]; out[p[1]] = p[5][i]; }
  return out;
}
