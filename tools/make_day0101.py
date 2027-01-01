"""Constructions added 01/01/2027 (rotation VARIER LES VIDEOS), built on make_varied.py / make_invest.py / make_day13.py / make_day28.py.
  cobalt_map_open (investors, opening (h) map / route) : Africa in simple shapes, a LUALABA pin in the south of the DRC, a dashed
                  gold export route to the east coast then across to a SHANGHAI pin; a gold barrier drops on the route at the mine
                  with the chip 'HALTED SINCE 30/11/2026' and the route beyond turns grey; question below from frame 1.
  SOLUTION_CAL  : promo, opening (e) deadline: a ring that empties around the date '23/01' (auto-fitted), on a NEW ivory
                  background with a faint calendar grid; law card (make_day13 c_rule); tabbed checklist (make_day13 c_steps);
                  stamp (make_day13 c_stamp); team cards; gold CTA band (make_day26 s_cta_fit).
  News          : ALERTE_SPLIT2 (make_day28, opening (f) before / after) on make_day31's navy concentric rings background.
Usage: python3 make_day0101.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese; investor configs -> make_invest)
"""
import json, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import W, H, IVORY, NAVY, GOLD, LINE, font, seg, eo, back, timg, put, footer
import make_day13 as d13
import make_invest as mi
import make_day28 as d28
import make_day31 as d31
from make_day26 import s_cta_fit
from make_day28 import with_bg, AFR, ARA, _at
from make_varied import IVO, SOFT

# ---------------- investors · (h) cobalt route, halted ----------------
MINE = (600, 770)
ROUTE = [MINE, (660, 760), (730, 740), (800, 730), (870, 690), (940, 610), (990, 500), (1010, 400)]
def cobalt_map_open(t, c):
    im = mi.BG(c); d = ImageDraw.Draw(im); oy = c.get('map_oy', 0)
    sh = lambda P: [(x, y + oy) for x, y in P]
    d.polygon(sh(AFR), fill=(24, 50, 86), outline=(60, 84, 120))
    d.polygon(sh(ARA), fill=(24, 50, 86), outline=(60, 84, 120))
    stop = seg(t, 1.9, 2.4)                                   # barrier drop
    p = eo(seg(t, .1, 1.8)); N = 60
    col = GOLD if stop <= 0 else tuple(int(GOLD[i] + ((70, 90, 120)[i] - GOLD[i]) * stop) for i in range(3))
    for i in range(int(N * p)):
        if i % 2 == 0:
            a, b = _at(ROUTE, i / N), _at(ROUTE, (i + 1) / N)
            d.line((a[0], a[1] + oy, b[0], b[1] + oy), fill=col, width=7)
    for (x, y), lab, side, t0 in ((MINE, c['pins'][0], 'l', 0.), (ROUTE[-1], c['pins'][1], 'l', 1.6)):
        k = seg(t, t0, t0 + .4) if t0 > 0 else 1.
        if k <= 0: continue
        r = 17 * (back(k) if k < 1 else 1); y += oy
        d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD if t0 == 0 else IVO)
        f = font('Bold', 38); w = d.textlength(lab, font=f)
        d.text((x - w - 30, y - 24), lab, font=f, fill=GOLD if t0 == 0 else IVO)
    if stop > 0:                                              # gold barrier across the route, just after the mine
        bx, by = 668, 760 + oy; s = back(stop) if stop < 1 else 1
        h = 70 * s
        d.rounded_rectangle((bx - 9, by - h, bx + 9, by + h), 6, fill=GOLD)
        f = font('Black', 34); txt = c['halt']; w = d.textlength(txt, font=f)
        x0 = min(W - 70 - w - 44, bx - 40); y0 = by + 95
        d.rounded_rectangle((x0, y0, x0 + w + 44, y0 + 66), 33, fill=GOLD)
        d.text((x0 + 22, y0 + 14), txt, font=f, fill=NAVY)
    ti = timg(c['q'], font('Black', c.get('q_size', 84)), IVO, 900, align='left', lh=1.08)
    e = eo(seg(t, 0, .7)); qy = c.get('q_y', 1150)
    put(im, ti, 90 + 80 * (1 - e), qy, 'tl')
    put(im, timg(c['q_sub'], font('SemiBold', 46), GOLD, 900, align='left'), 90, qy + 30 + ti.height, 'tl', alpha=seg(t, 1.4, 1.9))
    mi.foot(im, c); return im
mi.S['cobalt_map_open'] = cobalt_map_open

# ---------------- promo · calendar-grid ivory + fitted date ring ----------------
def cal_ivory():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    C = (236, 228, 204)
    for x in range(60, W, 140): d.line((x, 120, x, H - 240), fill=C, width=2)
    for y in range(120, H - 230, 140): d.line((60, y, W - 60, y), fill=C, width=2)
    d.rectangle((0, 0, W, 14), fill=GOLD)
    return im, d
def cal_ivory1(c=None): return cal_ivory()[0]

def p_open(t, c):
    im, d = cal_ivory()
    put(im, timg(c['top'], font('Bold', 42), GOLD, 940), W / 2, 210)
    cx, cy, r = W / 2, 720, 300
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=IVORY, outline=LINE, width=26)
    p = seg(t, 0, 3.6)
    d.arc((cx - r, cy - r, cx + r, cy + r), -90 + 360 * p * .55, 270, fill=NAVY, width=26)
    fs = 260
    while fs > 120:
        ci = timg(c['count'], font('Black', fs), NAVY, 2000)
        if ci.width <= 470: break
        fs -= 10
    put(im, ci, cx, cy - 40)
    put(im, timg(c['count_label'], font('ExtraBold', 40), GOLD, 460), cx, cy + 135)
    put(im, timg(c['pain1'], font('Black', 72), NAVY, 940, lh=1.1), W / 2, 1230, alpha=seg(t, .4, .9))
    h = eo(seg(t, 1.7, 2.2))
    put(im, timg(c['pain2'], font('Black', 80), GOLD, 940), W / 2, 1450, alpha=h, scale=1.12 - .12 * h)
    footer(im, c, False); return im

SOLUTION_CAL = [(p_open, 4.6, 'open'), (with_bg(d13.c_rule, d13, 'iv', cal_ivory), 3.6, 'rule'),
                (with_bg(d13.c_steps, d13, 'iv', cal_ivory), 8.4, 'steps'), (with_bg(d13.c_stamp, d13, 'iv', cal_ivory), 3.0, 'stamp'),
                (with_bg(d13.t_team, d13, 'q_bg', cal_ivory), 3.0, 'team'), (with_bg(s_cta_fit, mv, 's_bg', cal_ivory1), 4.4, 'cta')]
mv.MODELS.update({'SOLUTION_CAL': SOLUTION_CAL})

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    inv = 'scenes' in cfg[0]
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for c in cfg:
            if inv:
                for i, (n, dur) in enumerate(c['scenes']):
                    mi.S[n](dur * c.get('hold', 1.0) / c.get('slow', 1.0) * .97, c).convert('RGB').save(c['out'][:-4] + f'_{i}{n}.png')
                mi.S[c['scenes'][0][0]](0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
            else:
                for fn, dur, k in mv.MODELS[c['model']]:
                    fn(dur * c.get('hold', 1.0) * .97, c).convert('RGB').save(c['out'][:-4] + f'_{k}.png')
                    if k == 'open': fn(0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
        sys.exit()
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if only and only not in c['out']: continue
        (mi.build if inv else mv.build)(c); print('ok', c['out'], flush=True)
