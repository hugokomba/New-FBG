"""Constructions added 16/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_ROUTE  : opening (h) route: headline from frame 1, a dashed road Lubumbashi -> Kasumbalesa drawn on a dotted grid,
                  a truck that drives then stops at a closing red border barrier, giant red '45' and a red date chip;
                  notice card (ivory paper) with red highlights and a 'HELD' stamp; three stacked tabbed cards
                  KNOWN / UNKNOWN / TO DO rising from the bottom; CTA with keyword. FR translation in grey (EN version).
  SOLUTION_SPLIT: opening (f) before / after split screen (top: red X, bottom: green tick); horizontal timeline card for the
                  legal basis; checklist as three folder cards with tabs that receive a green tick stamp; team cards; gold CTA band.
  PREUVE_BIG    : opening (b) giant figure: a counter that climbs 35 % -> 50 % inside a gold ring; horizontal bars
                  35 / 50 / 70 % that grow; method as a vertical numbered frise turning green; team cards; gold CTA band.
Chinese renders: VIDEO_LANG=ZH python3 make_day16.py cfg_zh.json
Usage: python3 make_day16.py config.json [frames|<name filter>]
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, a_cta, s_cta)
from make_daily import q_team

PANEL = (18, 40, 70); EDGE = (50, 72, 106); MUTE = (150, 160, 178)

# ======================= ALERTE · opening (h) route =======================
def h_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for x in range(60, W, 80):
        for y in range(200, H - 220, 80): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(26, 50, 84))
    return im, d

def kick(im, c, y=150):
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, y)

def truck(d, x, y):
    d.rounded_rectangle((x - 90, y - 60, x + 30, y + 20), 8, fill=IVORY)
    d.rounded_rectangle((x + 34, y - 40, x + 90, y + 20), 8, fill=GOLD)
    for wx in (x - 60, x + 60): d.ellipse((wx - 18, y + 8, wx + 18, y + 44), fill=(30, 30, 30), outline=LGREY, width=3)

def h_open(t, c):
    im, d = h_bg(); kick(im, c)
    put(im, timg(c['headline'], font('Black', 84), WHITE, 940, lh=1.08), W / 2, 330)          # frame 1
    A, B = (190, 640), (860, 1000); p = eo(seg(t, 0, 1.4)); N = 40
    for i in range(int(N * p)):
        if i % 2 == 0:
            x0, y0 = A[0] + (B[0] - A[0]) * i / N, A[1] + (B[1] - A[1]) * i / N
            x1, y1 = A[0] + (B[0] - A[0]) * (i + 1) / N, A[1] + (B[1] - A[1]) * (i + 1) / N
            d.line((x0, y0, x1, y1), fill=GOLD, width=8)
    d.ellipse((A[0] - 18, A[1] - 18, A[0] + 18, A[1] + 18), fill=WHITE)
    put(im, timg(c['pin_a'], font('Bold', 40), WHITE, 500, align='left'), A[0] + 34, A[1] - 26, 'tl')
    q = seg(t, 1.2, 1.6)
    if q > 0:
        r = 22 * (back(q) if q < 1 else 1); d.ellipse((B[0] - r, B[1] - r, B[0] + r, B[1] + r), fill=RED)
        lab = timg(c['pin_b'], font('Bold', 40), WHITE, 500); put(im, lab, B[0] - lab.width / 2 - 10, B[1] + 40, 'tl', alpha=q)
    k = eo(seg(t, .2, 1.5)) * .82
    truck(d, A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k - 50)
    b = eo(seg(t, 1.3, 1.8))                       # barrier closes
    bx, by = B[0] + 10, B[1] - 150; a = math.radians(-75 * (1 - b) - 10)
    d.rectangle((bx - 12, by, bx + 12, by + 130), fill=WHITE)
    d.line((bx, by + 10, bx - 300 * math.cos(a), by + 10 + 300 * math.sin(a)), fill=RED, width=20)
    z = eo(seg(t, 1.8, 2.4))
    if z > 0:
        put(im, timg(c['big'], font('Black', 260), RED, 600), 300, 1300, scale=1.3 - .3 * z, alpha=z)
        put(im, timg(c['big_label'], font('ExtraBold', 52), WHITE, 520, align='left'), 520, 1230, 'tl', alpha=z)
    r2 = eo(seg(t, 2.5, 2.9))
    if r2 > 0:
        ti = timg(c['date_chip'], font('Black', 44), WHITE, 600); w = ti.width + 60
        d.rounded_rectangle((520, 1400, 520 + w, 1400 + ti.height + 30), 12, fill=RED); put(im, ti, 550, 1415, 'tl')
    sub(im, c, 'open', t - .3); footer(im, c, True); return im

def h_notice(t, c):
    im, d = h_bg(); kick(im, c)
    p = eo(seg(t, 0, .5)); x0, x1, y0 = 110, W - 110, 300 + 60 * (1 - p)
    hd = timg(c['notice_head'], font('Black', 46), NAVY, x1 - x0 - 100)
    rows = [timg(r, font('SemiBold', 46), NAVY, x1 - x0 - 140, align='left') for r, _ in c['notice_rows']]
    y1 = y0 + 120 + hd.height + sum(r.height + 40 for r in rows) + 40
    d.rounded_rectangle((x0 + 12, y0 + 12, x1 + 12, y1 + 12), 18, fill=(6, 18, 36))
    d.rounded_rectangle((x0, y0, x1, y1), 18, fill=IVORY); d.rectangle((x0, y0, x1, y0 + 16), fill=RED)
    put(im, hd, W / 2, y0 + 70 + hd.height / 2)
    y = y0 + 110 + hd.height; k = 0
    for (txt, hl), ri in zip(c['notice_rows'], rows):
        if hl:
            q = eo(seg(t, .6 + k * .5, 1.1 + k * .5)); k += 1
            if q > 0:
                lay = Image.new('RGBA', (int((ri.width + 20) * q) + 1, ri.height + 6), RED + (70,)); im.alpha_composite(lay, (x0 + 60, int(y - 3)))
        put(im, ri, x0 + 70, y, 'tl'); y += ri.height + 40
    s = eo(seg(t, 1.8, 2.2))
    if s > 0:
        st = timg(c['stamp'], font('Black', 90), RED, 600)
        lay = Image.new('RGBA', (st.width + 80, st.height + 50), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((4, 4, st.width + 74, st.height + 44), 14, outline=RED, width=9); lay.alpha_composite(st, (40, 23))
        lay = lay.rotate(-10, expand=True, resample=Image.BICUBIC)
        put(im, lay, W / 2 + 160, y1 + 170, scale=1.8 - .8 * s, alpha=s)
    put(im, timg(c['notice_src'], font('Medium', 30), MUTE, 880), W / 2, 1490, alpha=seg(t, 2.2, 2.6))
    sub(im, c, 'notice', t); footer(im, c, True); return im

def h_kut(t, c):
    im, d = h_bg(); kick(im, c)
    put(im, timg(c['kut_title'], font('ExtraBold', 62), WHITE, 900), W / 2, 270, alpha=seg(t, 0, .3))
    cols = [GREEN, RED, GOLD]; per = 2.3
    for i, (tab, txt) in enumerate(c['kut']):
        t0 = .3 + i * per; p = eo(seg(t, t0, t0 + .55)); y = 400 + i * 400 + 200 * (1 - p)
        if p <= 0: continue
        ti = timg(txt, font('ExtraBold', 48), WHITE, 800, align='left')
        tb = timg(tab, font('Black', 36), NAVY if i == 2 else WHITE, 500); tw = tb.width + 50
        d.rounded_rectangle((100, y, 100 + tw, y + 70), 14, fill=cols[i]); put(im, tb, 125, y + 35 - tb.height / 2, 'tl')
        d.rounded_rectangle((100, y + 56, W - 100, y + 56 + max(250, ti.height + 80)), 22, fill=PANEL, outline=cols[i], width=4)
        put(im, ti, 150, y + 56 + max(250, ti.height + 80) / 2 - ti.height / 2, 'tl', alpha=p)
    sub(im, c, 'kut', t); footer(im, c, True); return im

ALERTE_ROUTE = [(h_open, 4.8, 'open'), (h_notice, 5.0, 'notice'), (h_kut, 8.0, 'kut'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (f) before / after =======================
def f_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for i in range(0, W + H, 120): d.line((i, 0, i - H, H), fill=(240, 235, 222), width=2)   # discreet diagonal hatching
    return im, d

def cross(d, cx, cy, r, p):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED)
    if p > 0:
        k = r * .42 * p
        d.line((cx - k, cy - k, cx + k, cy + k), fill=WHITE, width=int(r * .2)); d.line((cx + k, cy - k, cx - k, cy + k), fill=WHITE, width=int(r * .2))

def f_open(t, c):
    im, d = f_bg(); MID = 960
    d.rectangle((0, 0, W, MID), fill=(236, 230, 214))
    put(im, timg(c['before_chip'], font('Black', 40), RED, 600, align='left'), 100, 200, 'tl')
    tb = timg(c['before'], font('Black', 76), NAVY, 760, align='left', lh=1.1); put(im, tb, 100, 280, 'tl')       # frame 1
    put(im, timg(c['before_note'], font('SemiBold', 44), GREY, 760, align='left'), 100, 310 + tb.height, 'tl', alpha=seg(t, .3, .7))
    cross(d, 930, 300, 70, eo(seg(t, .5, .9)))
    w = W * eo(seg(t, .8, 1.3)); d.rectangle((0, MID - 5, w, MID + 5), fill=GOLD)
    p = eo(seg(t, 1.3, 1.9)); dx = 140 * (1 - p)
    if p > 0:
        put(im, timg(c['after_chip'], font('Black', 40), GREEN, 600, align='left'), 100 + dx, MID + 90, 'tl', alpha=p)
        ta = timg(c['after'], font('Black', 76), NAVY, 760, align='left', lh=1.1); put(im, ta, 100 + dx, MID + 170, 'tl', alpha=p)
        put(im, timg(c['after_note'], font('SemiBold', 44), GREY, 760, align='left'), 100, MID + 200 + ta.height, 'tl', alpha=seg(t, 2.0, 2.4))
        g = seg(t, 1.9, 2.4)
        if g > 0: check(d, 930, MID + 190, 70, g)
    footer(im, c, False); return im

def f_law(t, c):
    im, d = f_bg()
    put(im, timg(c['law_title'], font('Black', 70), NAVY, 900, lh=1.1), W / 2, 380, alpha=seg(t, 0, .3))
    y = 820; x0, x1 = 230, W - 230
    p = eo(seg(t, .2, 1.4)); d.line((x0, y, x0 + (x1 - x0) * p, y), fill=NAVY, width=8)
    pts = c['law_points']; n = len(pts)
    for i, (when, what) in enumerate(pts):
        x = x0 + (x1 - x0) * i / (n - 1); q = seg(t, .3 + i * .5, .7 + i * .5)
        if q <= 0: continue
        r = 26 * (back(q) if q < 1 else 1); d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD if i < n - 1 else RED)
        put(im, timg(when, font('Black', 44), NAVY, 330), x, y - 90, alpha=q)
        put(im, timg(what, font('SemiBold', 36), GREY, 280, lh=1.15), x, y + 130, alpha=q)
    put(im, timg(c['law_line'], font('ExtraBold', 54), NAVY, 900), W / 2, 1220, alpha=seg(t, 1.8, 2.2))
    put(im, timg(c['law_src'], font('Medium', 32), GREY, 880), W / 2, 1420, alpha=seg(t, 2.2, 2.6))
    footer(im, c, False); return im

def f_folders(t, c):
    im, d = f_bg()
    put(im, timg(c['steps_title'], font('ExtraBold', 60), NAVY, 900), W / 2, 280, alpha=seg(t, 0, .3))
    per = 2.6
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; p = eo(seg(t, t0, t0 + .5)); g = seg(t, t0 + 1.1, t0 + 1.5)
        y = 420 + i * 370; x0 = 110 - 400 * (1 - p) if i % 2 == 0 else 110 + 400 * (1 - p)
        if p <= 0: continue
        d.rounded_rectangle((x0, y, x0 + 300, y + 80), 18, fill=GOLD)
        put(im, timg(f'{i + 1:02d}', font('Black', 44), NAVY, 200), x0 + 150, y + 38)
        d.rounded_rectangle((x0, y + 56, x0 + W - 220, y + 330), 22, fill=WHITE, outline=LINE, width=3)
        ti = timg(tt, font('ExtraBold', 50), NAVY, 600, align='left'); si = timg(ss, font('Medium', 36), GREY, 600, align='left')
        yy = y + 56 + 137 - (ti.height + 12 + si.height) / 2
        put(im, ti, x0 + 50, yy, 'tl', alpha=p); put(im, si, x0 + 50, yy + ti.height + 12, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
        if g > 0: check(d, x0 + W - 330, y + 193, 62, g)
    footer(im, c, False); return im

SOLUTION_SPLIT = [(f_open, 4.8, 'open'), (f_law, 4.2, 'law'), (f_folders, 8.6, 'steps'), (q_team, 3.0, 'team'), (s_cta, 4.2, 'cta')]

# ======================= PREUVE · opening (b) giant figure =======================
def b_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 24, H), fill=GOLD)
    return im, d

def b_open(t, c):
    im, d = b_bg()
    put(im, timg(c['kicker'], font('Bold', 40), GOLD, 940), W / 2, 170)
    put(im, timg(c['hook'], font('Black', 66), NAVY, 920, lh=1.1), W / 2, 330)                     # frame 1
    p = eo(seg(t, .3, 1.9)); a, b = c['from_to']; v = int(round(a + (b - a) * p))
    cy = 900; r = 330
    d.ellipse((W / 2 - r, cy - r, W / 2 + r, cy + r), outline=LINE, width=22)
    d.arc((W / 2 - r, cy - r, W / 2 + r, cy + r), -90, -90 + 360 * v / 100, fill=GOLD, width=22)
    put(im, timg(f'{v} %', font('Black', 230), NAVY, 700), W / 2, cy)
    put(im, timg(c['big_label'], font('ExtraBold', 50), NAVY, 900), W / 2, 1330, alpha=seg(t, 1.6, 2.1))
    put(im, timg(c['big_sub'], font('SemiBold', 40), GREY, 900), W / 2, 1430, alpha=seg(t, 2.0, 2.4))
    footer(im, c, False); return im

def b_bars(t, c):
    im, d = b_bg()
    put(im, timg(c['bars_title'], font('Black', 62), NAVY, 900, lh=1.1), W / 2, 330, alpha=seg(t, 0, .3))
    for i, (lab, val, note) in enumerate(c['bars']):
        y = 560 + i * 280; p = eo(seg(t, .3 + i * .5, 1.1 + i * .5)); x0 = 120; wmax = W - 240
        put(im, timg(lab, font('Bold', 40), GREY, 700, align='left'), x0, y - 60, 'tl')
        d.rounded_rectangle((x0, y, x0 + wmax, y + 110), 20, fill=LINE)
        if p > 0:
            d.rounded_rectangle((x0, y, x0 + max(60, wmax * val / 100 * p), y + 110), 20, fill=GOLD if i else (190, 180, 150))
            put(im, timg(f'{int(round(val * p))} %', font('Black', 62), NAVY, 300), x0 + 30, y + 55 - 36, 'tl')
            put(im, timg(note, font('SemiBold', 36), NAVY, 600, align='left'), x0 + 260, y + 55 - 22, 'tl', alpha=seg(t, 1.0 + i * .5, 1.4 + i * .5))
    put(im, timg(c['bars_src'], font('Medium', 32), GREY, 880), W / 2, 1460, alpha=seg(t, 2.0, 2.4))
    footer(im, c, False); return im

def b_frise(t, c):
    im, d = b_bg()
    put(im, timg(c['steps_title'], font('ExtraBold', 60), NAVY, 900), W / 2, 290, alpha=seg(t, 0, .3))
    x = 190; ytop = 470; per = 2.4
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .3 + i * per; y = ytop + i * 340; p = eo(seg(t, t0, t0 + .5)); g = seg(t, t0 + 1.0, t0 + 1.4)
        if i < 2:
            d.line((x, y + 70, x, y + 270), fill=LINE, width=10)
            if g > 0: d.line((x, y + 70, x, y + 70 + 200 * g), fill=GREEN, width=10)
        if g > 0: check(d, x, y, 66, g)
        else:
            d.ellipse((x - 66, y - 66, x + 66, y + 66), fill=WHITE, outline=GOLD, width=7)
            put(im, timg(str(i + 1), font('Black', 64), NAVY, 100), x, y - 2)
        if p > 0:
            ti = timg(tt, font('ExtraBold', 48), NAVY, 690, align='left'); si = timg(ss, font('Medium', 36), GREY, 690, align='left')
            yy = y - (ti.height + 10 + si.height) / 2
            put(im, ti, x + 110 + 40 * (1 - p), yy, 'tl', alpha=p); put(im, si, x + 110, yy + ti.height + 10, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    put(im, timg(c['steps_note'], font('Bold', 40), GOLD, 900), W / 2, 1520, alpha=seg(t, 7.0, 7.4))
    footer(im, c, False); return im

PREUVE_BIG = [(b_open, 5.0, 'open'), (b_bars, 4.4, 'bars'), (b_frise, 8.6, 'steps'), (q_team, 3.0, 'team'), (s_cta, 4.6, 'cta')]

mv.MODELS.update({'ALERTE_ROUTE': ALERTE_ROUTE, 'SOLUTION_SPLIT': SOLUTION_SPLIT, 'PREUVE_BIG': PREUVE_BIG})

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for c in cfg:
            for fn, dur, k in mv.MODELS[c['model']]:
                fn(dur * c.get('hold', 1.0) * .97, c).convert('RGB').save(c['out'][:-4] + f'_{k}.png')
                if k == 'open': fn(0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
        sys.exit()
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if only and only not in c['out']: continue
        mv.build(c); print('ok', c['out'], flush=True)
