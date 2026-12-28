"""Constructions added 28/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_invest.py / make_day20.py / make_day24.py.
  gulf_map_open (investors, opening (h)) : a sea route drawn in simple shapes, Dubai · Doha -> around Africa -> Matadi -> Kinshasa,
                 a small ship dot travelling the dashed line, the question below from frame 1 (registered in make_invest.S).
  ALERTE_SPLIT2 : news, opening (f) before / after split (make_day24 sp_open: 'UNTIL 31/12' / 'AFTER 31/12'), three fact rows
                 sliding from alternating sides, three numbered rows that tick (l_docs), CTA with keyword. Background: navy with
                 discreet diagonal hatching (new for this model).
  SOLUTION_LAWCARD : promo, opening (c) highlighted text: the hook in big navy type from frame 1, a white summary card of the law
                 with a gold highlighter passing over two lines, a red 'Check your category.' tag; date/law screen (s_law);
                 checklist in white cards with square boxes that tick (make_day20 d_boxes); team cards with logos (make_day13 t_team); gold CTA band
                 (make_day26 s_cta_fit). Background: ivory with a faint diagonal hatch and a gold top rule.
Usage: python3 make_day28.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese; investor configs -> make_invest)
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import W, H, IVORY, NAVY, GOLD, RED, LINE, WHITE, GREY, font, seg, eo, back, timg, put, footer, sub
import make_day20 as d20
import make_day24 as d24
from make_day26 import s_cta_fit
import make_invest as mi
import make_day13 as d13
from make_varied import IVO, SOFT

# ---------------- investors · (h) Gulf sea route ----------------
AFR = [(300, 260), (430, 225), (560, 240), (660, 262), (700, 330), (745, 440), (800, 520), (850, 540), (800, 640), (750, 720),
       (735, 820), (700, 900), (640, 985), (575, 1020), (530, 990), (500, 900), (480, 800), (460, 700), (430, 640), (370, 600),
       (300, 580), (230, 520), (190, 450), (215, 360), (255, 300)]
ARA = [(700, 270), (790, 262), (850, 300), (900, 330), (935, 380), (905, 430), (830, 470), (775, 440), (735, 360)]
ROUTE = [(895, 345), (950, 430), (900, 545), (850, 640), (800, 780), (770, 900), (700, 1030), (575, 1080), (470, 1010),
         (420, 900), (410, 780), (445, 700)]
def _poly_len(P):
    return [0.] + [math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]) for i in range(len(P) - 1)]
def _at(P, s):
    L = _poly_len(P); T = sum(L); acc = 0.; tgt = s * T
    for i in range(1, len(P)):
        if acc + L[i] >= tgt:
            q = (tgt - acc) / L[i] if L[i] else 0
            return (P[i - 1][0] + (P[i][0] - P[i - 1][0]) * q, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * q)
        acc += L[i]
    return P[-1]

def gulf_map_open(t, c):
    im = mi.BG(c); d = ImageDraw.Draw(im); oy = c.get('map_oy', 0)
    sh = lambda P: [(x, y + oy) for x, y in P]
    d.polygon(sh(AFR), fill=(24, 50, 86), outline=(60, 84, 120))
    d.polygon(sh(ARA), fill=(24, 50, 86), outline=(60, 84, 120))
    p = eo(seg(t, .1, 2.0)); N = 90
    for i in range(int(N * p)):
        if i % 2 == 0:
            a, b = _at(ROUTE, i / N), _at(ROUTE, (i + 1) / N)
            d.line((a[0], a[1] + oy, b[0], b[1] + oy), fill=GOLD, width=7)
    if 0 < p < 1:
        x, y = _at(ROUTE, p); d.rounded_rectangle((x - 22, y + oy - 13, x + 22, y + oy + 13), 7, fill=IVO)
    q = seg(t, 1.9, 2.4)                                                   # inland leg Matadi -> Kinshasa
    if q > 0:
        ax, ay = ROUTE[-1]; bx, by = 520, 680
        d.line((ax, ay + oy, ax + (bx - ax) * q, ay + oy + (by - ay) * q), fill=GOLD, width=9)
    pins = c['pins']                                                        # [origin, port, destination]
    for (x, y), lab, side, t0 in ((ROUTE[0], pins[0], 'r', 0.), (ROUTE[-1], pins[1], 'l', 1.9), ((520, 680), pins[2], 'up', 2.3)):
        k = seg(t, t0, t0 + .4) if t0 > 0 else 1.
        if k <= 0: continue
        r = 17 * (back(k) if k < 1 else 1); y += oy
        d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD if side == 'up' else IVO)
        f = font('Bold', 38); w = d.textlength(lab, font=f)
        if side == 'r': d.text((x - w / 2 - 20, y - 78), lab, font=f, fill=IVO)
        elif side == 'l': d.text((x - w - 28, y - 22), lab, font=f, fill=IVO)
        else: d.text((x + 26, y - 50), lab, font=f, fill=GOLD)
    ti = timg(c['q'], font('Black', c.get('q_size', 84)), IVO, 900, align='left', lh=1.08)
    e = eo(seg(t, 0, .7)); qy = c.get('q_y', 1150)
    put(im, ti, 90 + 80 * (1 - e), qy, 'tl')
    put(im, timg(c['q_sub'], font('SemiBold', 46), GOLD, 900, align='left'), 90, qy + 30 + ti.height, 'tl', alpha=seg(t, 1.4, 1.9))
    mi.foot(im, c); return im
mi.S['gulf_map_open'] = gulf_map_open

# ---------------- news · ALERTE_SPLIT2 ----------------
def hatch_navy():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for x in range(-H, W, 90): d.line((x, 0, x + H, H), fill=(16, 38, 68), width=2)
    return im, d
def with_bg(fn, mod, name, bg):
    def g(t, c):
        old = getattr(mod, name); setattr(mod, name, bg)
        try: return fn(t, c)
        finally: setattr(mod, name, old)
    return g
ALERTE_SPLIT2 = [(with_bg(d24.sp_open, d24, 'g_bg', hatch_navy), 5.0, 'open'), (with_bg(d24.sp_facts, d24, 'g_bg', hatch_navy), 4.6, 'facts'),
                 (mv.l_docs, 6.4, 'docs'), (mv.a_cta, 4.4, 'cta')]

# ---------------- promo · SOLUTION_LAWCARD ----------------
def hatch_ivory(c=None):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for x in range(-H, W, 70): d.line((x, H, x + H, 0), fill=(240, 235, 222), width=2)
    d.rectangle((0, 0, W, 16), fill=GOLD)
    return im
def hatch_ivory2(): im = hatch_ivory(); return im, ImageDraw.Draw(im)

def lw_open(t, c):
    im = hatch_ivory(); d = ImageDraw.Draw(im)
    put(im, timg(c['hook'], font('Black', 78), NAVY, 940, lh=1.1), W / 2, 330)                   # frame 1
    x0, y0, x1 = 90, 600, W - 90
    hd = timg(c['doc_head'], font('Bold', 32), GREY, x1 - x0 - 120, align='left')
    body = [(timg(tx, font('SemiBold', c.get('doc_size', 44)), NAVY, x1 - x0 - 100, align='left'), hl) for tx, hl in c['doc_lines']]
    y1 = y0 + 85 + hd.height + sum(b.height + 22 for b, _ in body) + 30
    p = eo(seg(t, .2, .7)); dy = 50 * (1 - p)
    d.rounded_rectangle((x0 + 12, y0 + 14 + dy, x1 + 12, y1 + 14 + dy), 20, fill=(222, 214, 196))
    d.rounded_rectangle((x0, y0 + dy, x1, y1 + dy), 20, fill=WHITE, outline=LINE, width=3)
    d.rectangle((x0, y0 + dy, x1, y0 + 14 + dy), fill=NAVY)
    put(im, hd, x0 + 60, y0 + 50 + dy, 'tl')
    y = y0 + 80 + hd.height + dy; k = 0
    for b, hl in body:
        if hl:
            q = eo(seg(t, .9 + k * .55, 1.5 + k * .55)); k += 1
            if q > 0:
                im.alpha_composite(Image.new('RGBA', (int((b.width + 24) * q) + 1, b.height + 6), GOLD + (120,)), (int(x0 + 48), int(y - 3)))
        put(im, b, x0 + 60, y, 'tl'); y += b.height + 22
    r = eo(seg(t, 2.4, 2.9))
    if r > 0:
        tg = timg(c['tag'], font('Black', 62), WHITE, 860); w = tg.width + 90
        yy = y1 + 110 + 30 * (1 - r)
        d.rounded_rectangle((W / 2 - w / 2, yy, W / 2 + w / 2, yy + tg.height + 50), 20, fill=RED)
        put(im, tg, W / 2, yy + 25 + tg.height / 2, alpha=r)
    put(im, timg(c['doc_src'], font('Medium', 30), GREY, 900), W / 2, y1 + 340, alpha=seg(t, 2.9, 3.3))
    sub(im, c, 'open', t - 2.0); footer(im, c, False); return im

SOLUTION_LAWCARD = [(lw_open, 5.2, 'open'), (with_bg(mv.s_law, mv, 's_bg', hatch_ivory), 3.2, 'law'),
                    (with_bg(d20.d_boxes, d20, 'd_bg', hatch_ivory2), 8.4, 'steps'),
                    (with_bg(d13.t_team, d13, 'q_bg', hatch_ivory2), 3.0, 'team'), (with_bg(s_cta_fit, mv, 's_bg', hatch_ivory), 4.4, 'cta')]
mv.MODELS.update({'ALERTE_SPLIT2': ALERTE_SPLIT2, 'SOLUTION_LAWCARD': SOLUTION_LAWCARD})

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
