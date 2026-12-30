"""Constructions added 30/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_invest.py / earlier launchers.
  SOLUTION_CROSS : promo, opening (h) map on IVORY (new for the SOLUTION model): the hook in big navy type from frame 1, the
                 Congo River drawn as a pale-blue band, KINSHASA pin on the south bank, BRAZZAVILLE on the north bank, a gold
                 dashed crossing drawn segment by segment, then three passport cards that pop in on the south bank, each with
                 its own document pill (green / green / gold) and a red note 'Working there? Separate papers.'.
                 Then the rule card (make_day13 c_rule), checklist in white cards with square boxes that tick (make_day20
                 d_boxes), team cards (make_day13 t_team), gold CTA band (make_day26 s_cta_fit).
                 Background: ivory with faint gold wave lines (new).
  ALERTE_Q2     : news, opening (a) direct question (make_day14 g_open) with the pill equation, on navy with a faint
                 square grid (new background for this model); council/date screen, three decisions, 'still open' list, CTA.
Usage: python3 make_day30.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese; investor configs -> make_invest)
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import W, H, IVORY, NAVY, GOLD, RED, GREEN, LINE, WHITE, GREY, LGREY, font, seg, eo, back, timg, put, footer
import make_day13 as d13
import make_day14 as d14
import make_day20 as d20
from make_day26 import s_cta_fit
import make_invest as mi
from make_day28 import with_bg

RIV = (196, 214, 232); RIV2 = (170, 194, 220); BANK = (236, 230, 214)

def wave_ivory(c=None):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for y0 in (90, 150, 1690, 1750):
        pts = [(x, y0 + 10 * math.sin(x / 90.)) for x in range(0, W + 20, 20)]
        d.line(pts, fill=(233, 222, 188), width=3)
    return im
def wave_ivory2(): im = wave_ivory(); return im, ImageDraw.Draw(im)

def pill(d, cx, cy, text, bg, fg, size=34):
    f = font('Black', size); w = d.textlength(text, font=f)
    d.rounded_rectangle((cx - w / 2 - 24, cy - size / 2 - 14, cx + w / 2 + 24, cy + size / 2 + 16), (size + 30) // 2, fill=bg)
    d.text((cx - w / 2, cy - size / 2 - 4), text, font=f, fill=fg)

def cross_open(t, c):
    im = wave_ivory(); d = ImageDraw.Draw(im)
    ti = timg(c['hook'], font('Black', c.get('hook_size', 82)), NAVY, 940, lh=1.08)
    put(im, ti, W / 2, 210 + ti.height / 2)                                    # frame 1
    RY = 930
    d.rectangle((0, 600, W, RY - 90), fill=BANK); d.rectangle((0, RY + 90, W, 1140), fill=BANK)
    pts = [(x, RY + 26 * math.sin(x / 160. + .4)) for x in range(-20, W + 40, 20)]
    d.polygon([(x, y - 80) for x, y in pts] + [(x, y + 80) for x, y in pts][::-1], fill=RIV)
    for k in range(2):
        for i in range(0, W, 170):
            x = i + (t * 70 + k * 80) % 170; y = RY + (k - .5) * 46 + 26 * math.sin(x / 160. + .4)
            d.line((x, y, x + 46, y), fill=RIV2, width=4)
    # pins
    for (x, y, lab, up) in ((640, 700, c['north'], True), (420, 1060, c['south'], False)):
        d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=NAVY); d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=GOLD)
        f = font('Black', 44); w = d.textlength(lab, font=f)
        d.text((x - w / 2, y - 80 if up else y + 26), lab, font=f, fill=NAVY)
    # dashed gold crossing, drawn segment by segment
    p = eo(seg(t, .3, 1.3)); ax, ay, bx, by = 420, 1040, 640, 722; N = 14
    for i in range(int(N * p)):
        if i % 2 == 0:
            s0, s1 = i / N, (i + 1) / N
            d.line((ax + (bx - ax) * s0, ay + (by - ay) * s0, ax + (bx - ax) * s1, ay + (by - ay) * s1), fill=GOLD, width=9)
    # three passports
    for i, (nat, doc, ok) in enumerate(c['passports']):
        q = seg(t, 1.2 + i * .35, 1.6 + i * .35)
        if q <= 0: continue
        s = back(q) if q < 1 else 1.; cx = 200 + i * 340; cy = 1300
        w2, h2 = 120 * s, 150 * s
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2 * .55), 18, fill=NAVY)
        if s > .6:
            d.ellipse((cx - 34, cy - 110, cx + 34, cy - 42), outline=GOLD, width=5)
            put(im, timg(nat, font('Bold', 30), WHITE, 220), cx, cy + 10)
            pill(d, cx, cy + 150, doc, GREEN if ok else GOLD, WHITE if ok else NAVY, 30)
    put(im, timg(c['open_note'], font('ExtraBold', 48), RED, 940), W / 2, 1560, alpha=seg(t, 2.5, 2.9))
    put(im, timg(c['open_src'], font('Medium', 30), GREY, 940), W / 2, 1650, alpha=seg(t, 2.6, 3.0))
    footer(im, c, False); return im

SOLUTION_CROSS = [(cross_open, 5.2, 'open'), (with_bg(d13.c_rule, d13, 'iv', wave_ivory2), 3.6, 'rule'),
                  (with_bg(d20.d_boxes, d20, 'd_bg', wave_ivory2), 8.4, 'steps'),
                  (with_bg(d13.t_team, d13, 'q_bg', wave_ivory2), 3.0, 'team'), (with_bg(s_cta_fit, mv, 's_bg', wave_ivory), 4.4, 'cta')]

def grid_navy():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, W, 90): d.line((x, 0, x, H), fill=(16, 37, 66), width=2)
    for y in range(0, H, 90): d.line((0, y, W, y), fill=(16, 37, 66), width=2)
    return im, d
ALERTE_Q2 = [(with_bg(fn, d14, 'g_bg', grid_navy), dur, k) for fn, dur, k in d14.ALERTE_Q]
def gain_checks(t, c):                      # investors: three gold rings that each receive a tick (new variant of k_gain)
    im = mi.BG(c); d = ImageDraw.Draw(im)
    put(im, timg(c['gain_title'], font('Black', 80), mv.IVO, 900), W / 2, 420, alpha=seg(t, 0, .3))
    for i, lab in enumerate(c['gain']):
        p = seg(t, .3 + i * .4, .75 + i * .4); cx = 220 + i * 320; cy = 800
        if p <= 0: continue
        r = 110 * (back(p) if p < 1 else 1)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GOLD, width=12)
        mv.check(d, cx, cy, r * .55, seg(t, .6 + i * .4, .9 + i * .4), GOLD)
        put(im, timg(lab, font('ExtraBold', 44), mv.IVO, 300), cx, cy + 190, alpha=p)
    put(im, timg(c['gain_line'], font('ExtraBold', 60), mv.IVO, 900), W / 2, 1250, alpha=seg(t, 1.6, 2.0))
    mi.foot(im, c); return im
mi.S['gain_checks'] = gain_checks

def scene_pass(t, c):                       # investors / proof: concrete scene (d) + three drawn passports with document tags (new)
    c2 = dict(c); c2['scene_icon'] = 'none'
    im = mi.o_scene(t, c2); d = ImageDraw.Draw(im)
    for i, (nat, doc, ok) in enumerate(c['passports']):
        q = seg(t, 1.6 + i * .35, 2.0 + i * .35)
        if q <= 0: continue
        s = back(q) if q < 1 else 1.; cx = 230 + i * 310; cy = 1120
        d.rounded_rectangle((cx - 110 * s, cy - 130 * s, cx + 110 * s, cy + 90 * s), 16, fill=(20, 44, 78), outline=GOLD, width=4)
        if s > .6:
            d.ellipse((cx - 30, cy - 100, cx + 30, cy - 40), outline=GOLD, width=5)
            put(im, timg(nat, font('Bold', 30), mv.IVO, 200), cx, cy + 20)
            col = GOLD if ok else mv.IVO
            put(im, timg(doc, font('Black', 30), col, 260), cx, cy + 140, alpha=seg(t, 2.2 + i * .3, 2.5 + i * .3))
    return im
mi.S['scene_pass'] = scene_pass
mv.MODELS.update({'SOLUTION_CROSS': SOLUTION_CROSS, 'ALERTE_Q2': ALERTE_Q2})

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
