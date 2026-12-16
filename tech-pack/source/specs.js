// Measurement specs + grading for sole&luna women's shirt and trousers.
// All values: finished garment measurements in cm.
export const SIZES = ['XS', 'S', 'M', 'L', 'XL'];

// code, en, zh, he, base value, grade per size, tolerance (+/-), tbc (true = proposed, to confirm)
export const SHIRT = {
  style: 'SL-W-SH01', base: 'M',
  name: { en: "Women's fitted button-down shirt", zh: '女士修身长袖衬衫', he: 'חולצת נשים מכופתרת' },
  poms: [
    ['A', 'Chest circumference (1 cm below armhole)', '胸围（袖窿下1cm）', 'היקף חזה', 95, 4, 1, false],
    ['B', 'Upper waist circumference', '腰围', 'היקף מותן עליון', 82, 4, 1, false],
    ['C', 'Hem circumference', '下摆围', 'היקף מותן תחתון (שוליים)', 95, 4, 1, false],
    ['D', 'Side seam length (armhole to hem)', '侧缝长（袖窿底至下摆）', 'אורך צד', 34, 0.5, 0.5, false],
    ['E', 'Sleeve length, outer (shoulder point to cuff edge)', '袖长（肩点至袖口）', 'אורך שרוול חיצוני', 74, 1, 1, false],
    ['F', 'Sleeve length, inner (underarm to cuff edge)', '袖底缝长', 'אורך שרוול פנימי', 52, 0.5, 1, false],
    ['G', 'Bicep circumference (2.5 cm below armhole)', '袖肥（袖窿下2.5cm）', 'היקף זרוע עליונה', 34, 1.4, 0.5, false],
    ['H', 'Cuff circumference (buttoned)', '袖口围（扣好）', 'היקף חפת', 23, 1, 0.5, false],
    ['I', 'Across shoulder', '肩宽', 'רוחב כתפיים', 38, 1.2, 0.5, true],
    ['J', 'Neck circumference (collar stand, buttoned)', '领围（领座，扣好）', 'היקף צווארון', 37, 1, 0.5, true],
    ['K', 'Centre back length (HPS to hem)', '后中长', 'אורך גב מלא', 56, 1, 1, true],
    ['L', 'Cuff height', '袖口高', 'גובה חפת', 6, 0, 0.3, true],
    ['M', 'Collar point length', '领尖长', 'אורך חוד צווארון', 7, 0, 0.3, true],
    ['N', 'Collar stand height (CB)', '领座高（后中）', 'גובה עומד צווארון', 3, 0, 0.2, true],
    ['O', 'Placket width', '门襟宽', 'רוחב פס כפתורים', 3, 0, 0.2, true],
  ],
};

export const PANTS = {
  style: 'SL-W-PT01', base: 'L',
  name: { en: "Women's tailored pinstripe trousers", zh: '女士细条纹西裤', he: 'מכנס נשים מחויט' },
  poms: [
    ['A', 'Waist circumference (top of waistband, closed)', '腰围（腰头上沿，扣好）', 'היקף מותניים', 94, 4, 1, false],
    ['B', 'Front rise (incl. waistband, button to crotch seam)', '前裆长（含腰头）', 'אורך קדמי (כפתור עד מפשעה)', 30, 0.7, 0.5, false],
    ['C', 'Back rise (incl. waistband)', '后裆长（含腰头）', 'אורך אחורי (קו ישבן)', 40, 1, 0.5, false],
    ['D', 'Inseam', '内长', 'אורך רגל פנימי', 85, 0, 1, false],
    ['E', 'Outseam (incl. waistband)', '外长（含腰头）', 'אורך רגל חיצוני', 112, 0.7, 1, false],
    ['F', 'Thigh circumference (2.5 cm below crotch)', '大腿围（裆下2.5cm）', 'היקף ירך עליונה', 68, 2.4, 1, false],
    ['G', 'Knee circumference (crotch − 33 cm)', '膝围（裆下33cm）', 'היקף ברך', 60, 1.6, 0.5, false],
    ['H', 'Leg opening circumference', '脚口围', 'היקף רגל תחתונה', 56, 1.2, 0.5, false],
    ['I', 'Hip circumference (18 cm below waist)', '臀围（腰下18cm）', 'היקף אגן', 108, 4, 1, true],
    ['J', 'Waistband height', '腰头高', 'גובה חגורה', 4, 0, 0.2, false],
    ['K', 'Hem allowance (turn-up inside)', '脚口折边', 'מכפלת', 4, 0, 0.2, false],
    ['L', 'Zip opening length', '门襟拉链长', 'אורך רוכסן', 18, 0, 0.5, true],
    ['M', 'Belt loop strip length × finished width', '裤袢 长×宽（成品宽）', 'לולאת חגורה', '8 × 1', 0, 0.2, false],
    ['N', 'Back welt pocket opening', '后袋嵌线袋口', 'פתח כיס פס אחורי', 13, 0, 0.3, true],
  ],
};

export function graded(spec, size) {
  const d = SIZES.indexOf(size) - SIZES.indexOf(spec.base);
  const out = {};
  for (const p of spec.poms) {
    out[p[0]] = typeof p[4] === 'number' ? Math.round((p[4] + d * p[5]) * 10) / 10 : p[4];
  }
  return out;
}
