"""Constructions added 12/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_ROUTE : opening (h) map/routes (Dubai, Paris, Washington -> Brazzaville) drawn in simple shapes,
                 full-screen headline from frame 1; giant date in a red frame; three fact cards sliding from the left;
                 checklist as numbered cards that turn into checks; 'order we check' arrow chain; CTA with keyword.
  SOLUTION_SPLIT: opening (f) split screen (what the investor asked for / what you sent); folder scanned line by line;
                 checklist as file cards with tabs, each stamped with a green check; left-aligned statement with gold rule;
                 team cards with logos; gold CTA band.
Usage: python3 make_day12.py config.json [frames|<name filter>]
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, a_cta, s_cta)
from make_daily import q_team

PANEL = (16, 38, 68)

# ======================= ALERTE · opening (h) map / routes =======================
CITIES = {'Washington': (150, 640), 'Paris': (470, 560), 'Dubai': (930, 720)}
BZV = (560, 1150)

def r_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for x in range(60, W, 80):                     # discreet dot grid
        for y in range(470, 1330, 80): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=NAVY2)
    return im, d

def arc_pts(a, b, bend, n=40):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - bend
    return [((1 - s) ** 2 * a[0] + 2 * (1 - s) * s * mx + s * s * b[0], (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * my + s * s * b[1])
            for s in (i / n for i in range(n + 1))]

def r_open(t, c):
    im, d = r_bg()
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, 150)
    put(im, timg(c['head1'], font('Black', 86), WHITE, 960), W / 2, 290)                  # frame 1
    for k, (name, pos) in enumerate(CITIES.items()):
        p = eo(seg(t, .2 + k * .35, 1.2 + k * .35))
        pts = arc_pts(pos, BZV, 160 + 60 * k)
        m = int(len(pts) * p)
        for i in range(0, max(0, m - 1), 2): d.line((pts[i], pts[i + 1]), fill=GOLD, width=6)
        d.ellipse((pos[0] - 16, pos[1] - 16, pos[0] + 16, pos[1] + 16), fill=LGREY)
        put(im, timg(c['cities'][k], font('Bold', 38), LGREY, 400), pos[0], pos[1] - 50)
    q = seg(t, 1.6, 2.0)
    r = 30 + 8 * math.sin(t * 5) if q >= 1 else 30 * back(q) if q > 0 else 0
    if r > 0:
        d.ellipse((BZV[0] - r - 18, BZV[1] - r - 18, BZV[0] + r + 18, BZV[1] + r + 18), outline=RED, width=5)
        d.ellipse((BZV[0] - r, BZV[1] - r, BZV[0] + r, BZV[1] + r), fill=RED)
    put(im, timg('Brazzaville', font('ExtraBold', 56), WHITE, 600), BZV[0], BZV[1] + 90, alpha=seg(t, 1.6, 2.0))
    h = eo(seg(t, 2.2, 2.7))
    put(im, timg(c['head2'], font('Black', 84), RED, 960), W / 2, 1440, alpha=h, scale=1.15 - .15 * h)
    sub(im, c, 'open', t - .4); footer(im, c, True); return im

def r_date(t, c):
    im, d = r_bg()
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, 150)
    put(im, timg(c['date_pre'], font('Bold', 48), LGREY, 900), W / 2, 420, alpha=seg(t, 0, .3))
    p = eo(seg(t, .1, .6))
    d.rounded_rectangle((110, 520, W - 110, 800), 30, outline=RED, width=6)
    put(im, timg(c['date'], font('Black', 136), WHITE, 900), W / 2, 655, scale=1.3 - .3 * p, alpha=p)
    put(im, timg(c['date_what'], font('ExtraBold', 58), WHITE, 900), W / 2, 1010, alpha=seg(t, .8, 1.2))
    put(im, timg(c['date_note'], font('SemiBold', 44), GOLD, 880), W / 2, 1230, alpha=seg(t, 1.3, 1.7))
    put(im, timg(c['src'], font('Medium', 30), LGREY, 880), W / 2, 1420, alpha=seg(t, 1.8, 2.2))
    sub(im, c, 'date', t); footer(im, c, True); return im

def r_facts(t, c):
    im, d = r_bg()
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, 150)
    put(im, timg(c['facts_title'], font('ExtraBold', 66), WHITE, 900, align='left'), 110, 260, 'tl', alpha=seg(t, 0, .3))
    for i, (big, small) in enumerate(c['facts']):
        t0 = .3 + i * .6; p = eo(seg(t, t0, t0 + .5)); y = 450 + i * 270
        if p <= 0: continue
        x = 110 - 500 * (1 - p)
        d.rounded_rectangle((x, y, x + 860, y + 230), 24, fill=PANEL, outline=(60, 82, 116), width=2)
        d.rectangle((x + 860 - 14, y, x + 860, y + 230), fill=RED if i == 0 else GOLD)
        bi = timg(big, font('Black', 62), WHITE, 760, align='left'); si = timg(small, font('Medium', 38), LGREY, 780, align='left')
        y0 = y + 115 - (bi.height + 6 + si.height) / 2
        put(im, bi, x + 50, y0, 'tl', alpha=p); put(im, si, x + 50, y0 + bi.height + 6, 'tl', alpha=p)
    put(im, timg(c['scope'], font('Bold', 42), GOLD, 880), W / 2, 1300, alpha=seg(t, 2.3, 2.7))
    put(im, timg(c['src'], font('Medium', 30), LGREY, 880), W / 2, 1430, alpha=seg(t, 2.6, 3.0))
    sub(im, c, 'facts', t); footer(im, c, True); return im

def r_checks(t, c):
    im, d = r_bg()
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, 150)
    put(im, timg(c['checks_title'], font('ExtraBold', 66), WHITE, 940), W / 2, 290, alpha=seg(t, 0, .3))
    per = 2.1
    for i, (tt, ss) in enumerate(c['checks']):
        t0 = .3 + i * per; p = seg(t, t0, t0 + .5); y = 430 + i * 330
        if p <= 0: continue
        sc = .85 + .15 * (back(p) if p < 1 else 1)
        cx, cy = W / 2, y + 140; cw, ch = 880 * sc, 280 * sc
        d.rounded_rectangle((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), 26, fill=PANEL, outline=GOLD, width=3)
        ck = seg(t, t0 + .9, t0 + 1.3)
        if ck > 0: check(d, cx - cw / 2 + 100, cy, 56, ck)
        else:
            put(im, timg(f'0{i + 1}', font('Black', 70), GOLD, 160), cx - cw / 2 + 100, cy)
        ti = timg(tt, font('ExtraBold', 50), WHITE, 640, align='left'); si = timg(ss, font('Medium', 36), LGREY, 640, align='left')
        y1 = cy - (ti.height + 12 + si.height) / 2
        put(im, ti, cx - cw / 2 + 200, y1, 'tl', alpha=eo(p)); put(im, si, cx - cw / 2 + 200, y1 + ti.height + 12, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    sub(im, c, 'checks', t); footer(im, c, True); return im

def r_order(t, c):
    im, d = r_bg()
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, 150)
    put(im, timg(c['order_kicker'], font('Bold', 46), GOLD, 900), W / 2, 420, alpha=seg(t, 0, .3))
    for i, w in enumerate(c['order']):
        p = eo(seg(t, .3 + i * .5, .7 + i * .5)); y = 620 + i * 230
        put(im, timg(w, font('Black', 92), WHITE, 900), W / 2, y, alpha=p, scale=.8 + .2 * p)
        if i < len(c['order']) - 1:
            a = seg(t, .7 + i * .5, 1.0 + i * .5)
            if a > 0:
                d.line((W / 2, y + 70, W / 2, y + 70 + 80 * a), fill=GOLD, width=8)
                if a >= 1: d.polygon([(W / 2 - 22, y + 140), (W / 2 + 22, y + 140), (W / 2, y + 165)], fill=GOLD)
    put(im, timg(c['order_note'], font('SemiBold', 44), LGREY, 880), W / 2, 1330, alpha=seg(t, 1.9, 2.3))
    sub(im, c, 'order', t); footer(im, c, True); return im

ALERTE_ROUTE = [(r_open, 4.8, 'open'), (r_date, 3.8, 'date'), (r_facts, 4.4, 'facts'), (r_checks, 7.0, 'checks'),
                (r_order, 3.6, 'order'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (f) split screen =======================
def doc_icon(d, x, y, s, col, fill=WHITE):
    d.rounded_rectangle((x, y, x + 90 * s, y + 116 * s), 10, fill=fill, outline=col, width=4)
    for k in range(3): d.line((x + 18 * s, y + (34 + k * 24) * s, x + (72 - k * 12) * s, y + (34 + k * 24) * s), fill=col, width=4)

def f_open(t, c):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    mid = 900
    d.rectangle((0, 0, W, mid), fill=WHITE)
    p = eo(seg(t, 0, .6)); d.rectangle((W / 2 - W / 2 * p, mid - 4, W / 2 + W / 2 * p, mid + 4), fill=GOLD)
    put(im, timg(c['top_label'], font('Bold', 40), GOLD, 940), W / 2, 150)                          # frame 1
    put(im, timg(c['pain1'], font('Black', 70), NAVY, 960), W / 2, 280)
    for i, lab in enumerate(c['asked']):
        q = eo(seg(t, .3 + i * .3, .7 + i * .3)); x = 150 + i * 300
        if q <= 0: continue
        doc_icon(d, x + 55, 440 - 40 * (1 - q), 1.0, NAVY)
        put(im, timg(lab, font('Bold', 38), NAVY, 290), x + 100, 640, alpha=q)
    put(im, timg(c['bot_label'], font('Bold', 40), GREY, 940), W / 2, 1000, alpha=seg(t, 1.4, 1.7))
    q = seg(t, 1.6, 2.1)
    if q > 0:   # a generic invented logo: gold circle with a star of lines
        r = 110 * (back(q) if q < 1 else 1); cx, cy = W / 2, 1220
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD)
        for k in range(6):
            a = k * math.pi / 3 + t
            d.line((cx, cy, cx + r * .7 * math.cos(a), cy + r * .7 * math.sin(a)), fill=WHITE, width=10)
    h = eo(seg(t, 2.4, 2.9))
    put(im, timg(c['pain2'], font('Black', 74), NAVY, 960), W / 2, 1460, alpha=h)
    footer(im, c, False); return im

def f_scan(t, c):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    put(im, timg(c['scan_title'], font('Black', 74), NAVY, 940), W / 2, 330, alpha=seg(t, 0, .4))
    x0, y0 = 250, 560
    d.rounded_rectangle((x0, y0 - 50, x0 + 240, y0 + 10), 14, fill=GOLD)                       # folder tab
    d.rounded_rectangle((x0, y0, W - 250, y0 + 600), 24, fill=WHITE, outline=GOLD, width=5)
    for k in range(7):
        yy = y0 + 70 + k * 74; d.line((x0 + 60, yy, W - 310 - (k % 3) * 70, yy), fill=LINE, width=14)
    s = (t * .55) % 1.0; yy = y0 + 40 + 520 * s
    d.rectangle((x0 + 20, yy, W - 270, yy + 8), fill=GREEN)
    put(im, timg(c['scan_note'], font('SemiBold', 46), GREY, 900), W / 2, 1340, alpha=seg(t, .6, 1.0))
    footer(im, c, False); return im

def f_cards(t, c):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    put(im, timg(c['steps_title'], font('ExtraBold', 66), NAVY, 940), W / 2, 250, alpha=seg(t, 0, .4))
    per = 2.5
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; p = eo(seg(t, t0, t0 + .5)); y = 400 + i * 340
        if p <= 0: continue
        x = 110 + 600 * (1 - p)
        d.rounded_rectangle((x + 30, y - 34, x + 260, y + 20), 12, fill=NAVY)                     # card tab
        put(im, timg(c['tab'] + f' {i + 1}', font('Bold', 30), WHITE, 220), x + 145, y - 8, alpha=p)
        d.rounded_rectangle((x, y, x + 860, y + 280), 24, fill=WHITE, outline=LINE, width=3)
        ti = timg(tt, font('ExtraBold', 52), NAVY, 600, align='left'); si = timg(ss, font('Medium', 38), GREY, 600, align='left')
        y1 = y + 140 - (ti.height + 12 + si.height) / 2
        put(im, ti, x + 50, y1, 'tl', alpha=p); put(im, si, x + 50, y1 + ti.height + 12, 'tl', alpha=seg(t, t0 + .3, t0 + .8))
        st = seg(t, t0 + 1.1, t0 + 1.5)
        if st > 0:
            r = 62 * (1.6 - .6 * eo(st)); cx, cy = x + 760, y + 140
            d.ellipse((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), outline=GREEN, width=5)
            check(d, cx, cy, r, st)
    footer(im, c, False); return im

def f_ready(t, c):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    w = c['ready'].split('\n'); y = 640
    imgs = [timg(l, font('Black', 96), NAVY, 860, align='left') for l in w]
    total = sum(i.height for i in imgs) + 200
    d.rectangle((90, y, 104, y + total), fill=GOLD)
    for i, ti in enumerate(imgs):
        p = eo(seg(t, .1 + i * .35, .5 + i * .35))
        put(im, ti, 150 + 80 * (1 - p), y, 'tl', alpha=p); y += ti.height
    u = eo(seg(t, 1.2, 1.7)); d.rectangle((150, y + 20, 150 + 520 * u, y + 34), fill=GOLD)
    put(im, timg(c['ready_note'], font('SemiBold', 44), GREY, 860, align='left'), 150, y + 80, 'tl', alpha=seg(t, 1.5, 1.9))
    footer(im, c, False); return im

SOLUTION_SPLIT = [(f_open, 4.8, 'open'), (f_scan, 3.0, 'scan'), (f_cards, 8.6, 'steps'), (f_ready, 3.0, 'ready'),
                  (q_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

mv.MODELS.update({'ALERTE_ROUTE': ALERTE_ROUTE, 'SOLUTION_SPLIT': SOLUTION_SPLIT})

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for c in cfg:
            for fn, dur, k in mv.MODELS[c['model']]:
                fn(dur * .95, c).convert('RGB').save(c['out'][:-4] + f'_{k}.png')
                if k == 'open': fn(0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
        sys.exit()
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if only and only not in c['out']: continue
        mv.build(c); print('ok', c['out'], flush=True)
