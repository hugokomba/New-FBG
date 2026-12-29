"""Constructions added 29/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_invest.py / earlier launchers.
  ALERTE_RIVER : news, opening (h) map: the Congo River drawn in simple shapes between two banks, BRAZZAVILLE on the north bank,
                 KINSHASA on the south bank, a red dashed crossing that stops at a red 'OTHER REGULATOR' barrier; the hook is
                 on screen from frame 1. Then a red-band date screen (a_date), three stacked rule cards that ZOOM in one by one
                 with red number pills (new), CTA with keyword (a_cta). Background: navy with a faint wave pattern (new).
  SOLUTION_CERT : promo, opening (a) direct question in big navy type from frame 1, a drawn certificate card whose year
                 flips 2026 -> 2027 with a red question mark (new); rule card (make_day13 c_rule); vertical timeline that
                 ticks (make_day08 d_frise); team cards with logos (make_day13 t_team); gold CTA band (make_day26 s_cta_fit).
                 Background: ivory with a discreet grid of small gold dots in the corners (new).
Usage: python3 make_day29.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese; investor configs -> make_invest)
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import W, H, IVORY, NAVY, NAVY2, GOLD, RED, LINE, WHITE, GREY, LGREY, font, seg, eo, back, timg, put, footer, sub
import make_day08 as d8
import make_day13 as d13
from make_day26 import s_cta_fit
import make_invest as mi
from make_day28 import with_bg

# ---------------- news · ALERTE_RIVER ----------------
def wave_navy():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for y0 in range(120, H, 110):
        pts = [(x, y0 + 14 * math.sin(x / 120.)) for x in range(0, W + 20, 20)]
        d.line(pts, fill=(17, 39, 70), width=2)
    return im, d

def rv_open(t, c):
    im, d = wave_navy()
    put(im, timg(c['kicker'], font('Bold', 36), LGREY, 920), W / 2, 200)
    ti = timg(c['hook'], font('Black', c.get('hook_size', 76)), WHITE, 960, lh=1.06)
    put(im, ti, W / 2, 250 + ti.height / 2)                                    # frame 1
    RY = 1080
    # banks
    d.rectangle((0, 640, W, RY - 120), fill=(20, 44, 78))
    d.rectangle((0, RY + 120, W, 1500), fill=(20, 44, 78))
    pts = [(x, RY + 34 * math.sin(x / 170. + .5)) for x in range(-20, W + 40, 20)]
    up = [(x, y - 95) for x, y in pts]; dn = [(x, y + 95) for x, y in pts][::-1]
    d.polygon(up + dn, fill=(44, 78, 122))
    for k in range(3):
        for i in range(0, W, 150):
            x = i + (t * 90 + k * 50) % 150; y = RY + (k - 1) * 38 + 34 * math.sin(x / 170. + .5)
            d.line((x, y, x + 50, y), fill=(120, 150, 190), width=4)
    # city pins
    for (x, y, lab, t0) in ((700, 780, c['north'], .2), (360, 1360, c['south'], 0.)):
        k = 1. if t0 == 0 else seg(t, t0, t0 + .4)
        if k <= 0: continue
        r = 20 * (back(k) if k < 1 else 1)
        d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE if y > RY else GOLD)
        f = font('Black', 50); w = d.textlength(lab, font=f)
        d.text((x - w / 2, y + (34 if y > RY else -96)), lab, font=f, fill=WHITE if y > RY else GOLD)
    # crossing, dashed red, stopped by a barrier mid-river
    p = eo(seg(t, .5, 1.6)); ax, ay, bx, by = 380, 1330, 680, 810; N = 18
    for i in range(int(N * p)):
        if i % 2 == 0:
            s0, s1 = i / N, (i + 1) / N
            d.line((ax + (bx - ax) * s0, ay + (by - ay) * s0, ax + (bx - ax) * s1, ay + (by - ay) * s1), fill=RED, width=10)
    q = seg(t, 1.5, 1.9)
    if q > 0:
        mx, my = ax + (bx - ax) * .52, ay + (by - ay) * .52
        s = back(q) if q < 1 else 1
        lab = timg(c['barrier'], font('Black', 46), WHITE, 700)
        w, h = (lab.width + 60) * s, (lab.height + 36) * s
        d.rounded_rectangle((mx - w / 2, my - h / 2, mx + w / 2, my + h / 2), 18, fill=RED)
        if q > .6: put(im, lab, mx, my)
    put(im, timg(c['map_note'], font('SemiBold', 44), WHITE, 920), W / 2, 1535, alpha=seg(t, 2.0, 2.4))
    sub(im, c, 'open', t - 1.8); footer(im, c, True); return im

def rv_rows(t, c):
    im, d = wave_navy()
    put(im, timg(c['rows_kicker'], font('Bold', 40), RED, 900), W / 2, 270, alpha=seg(t, 0, .3))
    put(im, timg(c['rows_title'], font('Black', 72), WHITE, 920), W / 2, 360, alpha=seg(t, 0, .4))
    per = 2.2
    for i, (head, note) in enumerate(c['rows']):
        t0 = .5 + i * per; p = seg(t, t0, t0 + .45)
        if p <= 0: continue
        s = .85 + .15 * eo(p); y = 520 + i * 330
        cw, ch = 900 * s, 280 * s; cx, cy = W / 2, y + 140
        d.rounded_rectangle((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), 26, fill=NAVY2,
                            outline=RED if i == len(c['rows']) - 1 else (60, 84, 120), width=4)
        d.ellipse((cx - cw / 2 + 30, cy - ch / 2 + 30, cx - cw / 2 + 110, cy - ch / 2 + 110), fill=RED)
        put(im, timg(str(i + 1), font('Black', 52), WHITE, 80), cx - cw / 2 + 70, cy - ch / 2 + 70, alpha=p)
        hi = timg(head, font('Black', int(54 * s)), WHITE, int(700 * s), align='left', lh=1.08)
        put(im, hi, cx - cw / 2 + 140, cy - ch / 2 + 34, 'tl', alpha=p)
        put(im, timg(note, font('Medium', int(38 * s)), LGREY, int(700 * s), align='left'),
            cx - cw / 2 + 140, cy - ch / 2 + 50 + hi.height, 'tl', alpha=seg(t, t0 + .4, t0 + .8))
    put(im, timg(c['rows_src'], font('Medium', 30), LGREY, 920), W / 2, 1500, alpha=seg(t, 1.0, 1.4))
    sub(im, c, 'rows', t); footer(im, c, True); return im

ALERTE_RIVER = [(rv_open, 5.2, 'open'), (mv.a_date, 3.8, 'date'), (rv_rows, 7.4, 'rows'), (mv.a_cta, 4.4, 'cta')]

# ---------------- promo · SOLUTION_CERT ----------------
def grid_ivory(c=None):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for gx in range(40, 360, 44):
        for gy in range(40, 300, 44):
            if gx + gy < 380: d.ellipse((W - gx - 4, gy - 4, W - gx + 4, gy + 4), fill=(232, 220, 182))
            if gx + gy < 380: d.ellipse((gx - 4, H - 220 - gy - 4, gx + 4, H - 220 - gy + 4), fill=(232, 220, 182))
    return im
def grid_ivory2(): im = grid_ivory(); return im, ImageDraw.Draw(im)

def ce_open(t, c):
    im = grid_ivory(); d = ImageDraw.Draw(im)
    ti = timg(c['hook'], font('Black', 84), NAVY, 940, lh=1.08)
    put(im, ti, W / 2, 200 + ti.height / 2)                                      # frame 1
    x0, y0, x1, y1 = 170, 700, W - 170, 1360
    p = eo(seg(t, .1, .6)); dy = 40 * (1 - p)
    d.rounded_rectangle((x0 + 14, y0 + 16 + dy, x1 + 14, y1 + 16 + dy), 22, fill=(225, 216, 196))
    d.rounded_rectangle((x0, y0 + dy, x1, y1 + dy), 22, fill=WHITE, outline=GOLD, width=5)
    d.rounded_rectangle((x0 + 24, y0 + 24 + dy, x1 - 24, y1 - 24 + dy), 14, outline=LINE, width=3)
    put(im, timg(c['cert_head'], font('Black', 46), NAVY, 600), W / 2, y0 + 110 + dy)
    put(im, timg(c['cert_sub'], font('SemiBold', 34), GREY, 600), W / 2, y0 + 175 + dy)
    for k in range(3): d.rounded_rectangle((x0 + 110, y0 + 250 + k * 50 + dy, x1 - 110 - k * 90, y0 + 266 + k * 50 + dy), 8, fill=LINE)
    # seal
    sx, sy = x0 + 170, y1 - 140 + dy
    d.ellipse((sx - 80, sy - 80, sx + 80, sy + 80), fill=GOLD); d.ellipse((sx - 60, sy - 60, sx + 60, sy + 60), outline=WHITE, width=4)
    # year flip 2026 -> 2027 ?
    f = seg(t, 1.3, 1.9); yx, yy = x1 - 230, y1 - 150 + dy
    if f < .5:
        hgt = 1 - 2 * f
        yi = timg('2026', font('Black', 110), NAVY, 400)
        yi = yi.resize((yi.width, max(1, int(yi.height * hgt))))
        put(im, yi, yx, yy)
    else:
        hgt = 2 * f - 1
        yi = timg('2027', font('Black', 110), RED, 400)
        yi = yi.resize((yi.width, max(1, int(yi.height * hgt))))
        put(im, yi, yx, yy)
    q = seg(t, 2.0, 2.4)
    if q > 0:
        s = back(q) if q < 1 else 1
        d.ellipse((x1 - 70 - 55 * s, y0 + 360 + dy - 55 * s, x1 - 70 + 55 * s, y0 + 360 + dy + 55 * s), fill=RED)
        put(im, timg('?', font('Black', 80), WHITE, 100), x1 - 70, y0 + 356 + dy, alpha=min(1, q * 2))
    put(im, timg(c['open_note'], font('SemiBold', 46), NAVY, 920), W / 2, 1520, alpha=seg(t, 2.4, 2.8))
    footer(im, c, False); return im

SOLUTION_CERT = [(ce_open, 5.0, 'open'), (with_bg(d13.c_rule, d13, 'iv', grid_ivory2), 3.6, 'rule'),
                 (with_bg(d8.d_frise, d8, 'd_bg', grid_ivory2), 8.4, 'steps'),
                 (with_bg(d13.t_team, d13, 'q_bg', grid_ivory2), 3.0, 'team'), (with_bg(s_cta_fit, mv, 's_bg', grid_ivory), 4.4, 'cta')]
mv.MODELS.update({'ALERTE_RIVER': ALERTE_RIVER, 'SOLUTION_CERT': SOLUTION_CERT})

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
