"""Constructions added 20/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_invest.py helpers.
  ALERTE_CLOCK   : opening (e) countdown: headline from frame 1, a tear-off calendar page whose red number counts down to the
                   days left before the deadline, red date chip; country card with rows revealed by a red underline; vertical
                   two-stop timeline (precedent -> deadline); three numbered tiles in a 2 + 1 grid; CTA with keyword.
                   FR translation in grey under each screen (EN version).
  SOLUTION_DATE  : opening (b) giant date assembled digit by digit on ivory with a gold underline; two mini invoices side by side
                   (plain = red cross, standardised = green tick); checklist as cards with a check box on the left that ticks;
                   team cards; gold CTA band.
  corridor_open  : INVESTOR opening (h) for make_invest.py: schematic corridor drawn segment by segment
                   (port -> border -> inland), a train dot that travels, two legal-system labels under the segments.
Usage: python3 make_day20.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese)
A config with a 'scenes' key is rendered with make_invest.build (investor videos), otherwise with make_varied.build.
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, a_cta, s_cta, _D)
from make_daily import q_team

PANEL = (18, 40, 70); EDGE = (50, 72, 106); MUTE = (150, 160, 178)

# ======================= ALERTE · opening (e) countdown =======================
def e_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for x in range(-H, W, 90): d.line((x, H, x + H, 0), fill=(16, 38, 66), width=3)       # discreet diagonal lines
    d.rectangle((0, 0, W, 14), fill=NAVY)
    return im, d

def kick(im, c, y=150):
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, y)

def e_open(t, c):
    im, d = e_bg(); kick(im, c)
    put(im, timg(c['headline'], font('Black', 82), WHITE, 940, lh=1.08), W / 2, 330)            # frame 1
    # tear-off calendar page
    cx, cy, cw, ch = W / 2, 900, 560, 560
    d.rounded_rectangle((cx - cw / 2 + 14, cy - ch / 2 + 14, cx + cw / 2 + 14, cy + ch / 2 + 14), 30, fill=(6, 18, 36))
    d.rounded_rectangle((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), 30, fill=IVORY)
    d.rounded_rectangle((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy - ch / 2 + 120), 30, fill=RED)
    d.rectangle((cx - cw / 2, cy - ch / 2 + 80, cx + cw / 2, cy - ch / 2 + 120), fill=RED)
    for k in (-1, 1): d.ellipse((cx + k * 150 - 18, cy - ch / 2 - 30, cx + k * 150 + 18, cy - ch / 2 + 30), fill=LGREY)
    put(im, timg(c['cal_head'], font('Black', 46), WHITE, cw - 40), cx, cy - ch / 2 + 62)
    a, b = c['count_from'], c['count_to']; p = eo(seg(t, .2, 1.8)); v = int(round(a + (b - a) * p))
    flip = (a + (b - a) * p) % 1 if p < 1 else 0
    num = timg(str(v), font('Black', 300), RED, cw)
    put(im, num, cx, cy + 40 - 18 * math.sin(flip * math.pi))
    put(im, timg(c['cal_unit'], font('ExtraBold', 48), NAVY, cw - 40), cx, cy + ch / 2 - 60, alpha=seg(t, 1.4, 1.8))
    r2 = eo(seg(t, 1.9, 2.4))
    if r2 > 0:
        ti = timg(c['date_chip'], font('Black', 48), WHITE, 800); w = ti.width + 70
        d.rounded_rectangle((W / 2 - w / 2, 1270 + 30 * (1 - r2), W / 2 + w / 2, 1270 + ti.height + 40 + 30 * (1 - r2)), 14, fill=RED)
        put(im, ti, W / 2, 1290 + ti.height / 2 + 30 * (1 - r2), alpha=r2)
    put(im, timg(c['open_note'], font('SemiBold', 44), LGREY, 900), W / 2, 1480, alpha=seg(t, 2.4, 2.8))
    sub(im, c, 'open', t - .3); footer(im, c, True); return im

def e_country(t, c):
    im, d = e_bg(); kick(im, c)
    put(im, timg(c['ctry_title'], font('Black', 72), WHITE, 920, lh=1.1), W / 2, 330, alpha=seg(t, 0, .3))
    rows = c['ctry_rows']; y = 560
    for i, txt in enumerate(rows):
        p = eo(seg(t, .3 + i * .6, .8 + i * .6))
        ti = timg(txt, font('ExtraBold', c.get('ctry_size', 54)), WHITE, c.get('ctry_w', 800), align='left')
        h = max(190, ti.height + 90)
        if p > 0:
            d.rounded_rectangle((100 - 60 * (1 - p), y, W - 100 - 60 * (1 - p), y + h), 22, fill=PANEL, outline=EDGE, width=2)
            put(im, timg(str(i + 1), font('Black', 64), GOLD, 100), 170 - 60 * (1 - p), y + h / 2)
            put(im, ti, 240 - 60 * (1 - p), y + h / 2 - ti.height / 2, 'tl', alpha=p)
            u = eo(seg(t, .7 + i * .6, 1.2 + i * .6)); d.rectangle((240, y + h - 26, 240 + 300 * u, y + h - 18), fill=RED)
        y += h + 40
    put(im, timg(c['ctry_src'], font('Medium', 30), MUTE, 880), W / 2, 1500, alpha=seg(t, 2.0, 2.4))
    sub(im, c, 'country', t); footer(im, c, True); return im

def e_twin(t, c):
    im, d = e_bg(); kick(im, c)
    put(im, timg(c['twin_title'], font('Black', 68), WHITE, 920, lh=1.1), W / 2, 320, alpha=seg(t, 0, .3))
    x = 200; y0, y1 = 520, 960
    p = eo(seg(t, .2, 1.6)); d.line((x, y0, x, y0 + (y1 - y0) * p), fill=GOLD, width=10)
    for i, (when, where, what) in enumerate(c['twin']):
        y = y0 if i == 0 else y1; q = seg(t, .2 + i * 1.2, .6 + i * 1.2)
        if q <= 0: continue
        r = 34 * (back(q) if q < 1 else 1); d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD if i == 0 else RED)
        put(im, timg(when, font('Black', 64), GOLD if i == 0 else RED, 700, align='left'), x + 80, y - 70, 'tl', alpha=q)
        put(im, timg(where, font('Bold', 40), WHITE, 700, align='left'), x + 80, y + 10, 'tl', alpha=q)
        put(im, timg(what, font('SemiBold', 40), LGREY, 700, align='left'), x + 80, y + 70, 'tl', alpha=q)
    q = eo(seg(t, 2.4, 2.9))
    if q > 0:
        ti = timg(c['twin_line'], font('ExtraBold', 50), NAVY, 820)
        d.rounded_rectangle((100, 1170, W - 100, 1170 + ti.height + 70), 22, fill=IVORY)
        put(im, ti, W / 2, 1170 + 35 + ti.height / 2, alpha=q)
    put(im, timg(c['twin_src'], font('Medium', 30), MUTE, 880), W / 2, 1440, alpha=seg(t, 2.6, 3.0))
    sub(im, c, 'twin', t); footer(im, c, True); return im

def e_tiles(t, c):
    im, d = e_bg(); kick(im, c)
    put(im, timg(c['tiles_title'], font('Black', 66), WHITE, 920, lh=1.1), W / 2, 310, alpha=seg(t, 0, .3))
    boxes = [(100, 500, 530, 900), (550, 500, 980, 900), (100, 930, 980, 1290)]
    per = 1.6
    for i, ((x0, y0, x1, y1), (tt, ss)) in enumerate(zip(boxes, c['tiles'])):
        t0 = .3 + i * per; p = eo(seg(t, t0, t0 + .5))
        if p <= 0: continue
        s = .85 + .15 * p; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w2, h2 = (x1 - x0) / 2 * s, (y1 - y0) / 2 * s
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), 26, fill=PANEL, outline=GOLD, width=3)
        put(im, timg(f'0{i + 1}', font('Black', 70), GOLD, 200), x0 + 80, y0 + 75, alpha=p)
        ti = timg(tt, font('ExtraBold', 46), WHITE, x1 - x0 - 80, align='left')
        put(im, ti, x0 + 40, y0 + 150, 'tl', alpha=p)
        put(im, timg(ss, font('Medium', 36), LGREY, x1 - x0 - 80, align='left'), x0 + 40, y0 + 165 + ti.height, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    put(im, timg(c['tiles_note'], font('Bold', 40), GOLD, 900), W / 2, 1420, alpha=seg(t, 5.0, 5.4))
    sub(im, c, 'tiles', t); footer(im, c, True); return im

ALERTE_CLOCK = [(e_open, 4.6, 'open'), (e_country, 4.4, 'country'), (e_twin, 4.6, 'twin'), (e_tiles, 6.8, 'tiles'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (b) giant date =======================
def d_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for y in range(240, H - 220, 64): d.line((60, y, W - 60, y), fill=(238, 232, 218), width=2)     # ruled paper
    d.rectangle((0, 0, W, 20), fill=GOLD)
    return im, d

def d_open(t, c):
    im, d = d_bg()
    put(im, timg(c['hook'], font('Black', 74), NAVY, 920, lh=1.1), W / 2, 360)                      # frame 1
    s = c['big_date']; f = font('Black', 150); x = (W - _D.textlength(s, font=f)) / 2; y = 760
    for i, ch in enumerate(s):
        q = eo(seg(t, .2 + i * .1, .5 + i * .1))
        if q > 0: put(im, timg(ch, f, NAVY, 300), x, y - 60 * (1 - q), 'tl', alpha=q)
        x += _D.textlength(ch, font=f)
    u = eo(seg(t, 1.3, 1.8)); d.rectangle((W / 2 - 420 * u, 1000, W / 2 + 420 * u, 1014), fill=GOLD)
    put(im, timg(c['big_label'], font('ExtraBold', 58), NAVY, 900, lh=1.12), W / 2, 1160, alpha=seg(t, 1.6, 2.0))
    put(im, timg(c['big_src'], font('Medium', 32), GREY, 900), W / 2, 1420, alpha=seg(t, 2.2, 2.6))
    footer(im, c, False); return im

def mini_invoice(im, d, cx, cy, title, std, p, lab):
    w, h = 400, 520; x0, y0 = cx - w / 2, cy - h / 2 + 40 * (1 - p)
    d.rounded_rectangle((x0 + 10, y0 + 10, x0 + w + 10, y0 + h + 10), 16, fill=(225, 218, 200))
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 16, fill=WHITE, outline=LINE, width=3)
    put(im, timg(title, font('Black', 36), NAVY, w - 40), cx, y0 + 60)
    for k in range(5): d.rectangle((x0 + 40, y0 + 130 + k * 50, x0 + w - 40 - (k % 2) * 80, y0 + 142 + k * 50), fill=LINE)
    if std:
        d.rectangle((x0 + 40, y0 + 400, x0 + 140, y0 + 470), outline=NAVY, width=4)
        for k in range(4): d.rectangle((x0 + 52 + k * 22, y0 + 412, x0 + 62 + k * 22, y0 + 458), fill=NAVY)
    q = seg(p, .6, 1)
    if q > 0:
        if std: check(d, x0 + w - 70, y0 + h - 70, 56, q)
        else:
            d.ellipse((x0 + w - 126, y0 + h - 126, x0 + w - 14, y0 + h - 14), fill=RED)
            k = 22 * q; cx2, cy2 = x0 + w - 70, y0 + h - 70
            d.line((cx2 - k, cy2 - k, cx2 + k, cy2 + k), fill=WHITE, width=12); d.line((cx2 + k, cy2 - k, cx2 - k, cy2 + k), fill=WHITE, width=12)
    put(im, timg(lab, font('ExtraBold', 42), GREEN if std else RED, 420), cx, y0 + h + 80, alpha=q)

def d_invoices(t, c):
    im, d = d_bg()
    put(im, timg(c['inv_title'], font('Black', 66), NAVY, 920, lh=1.1), W / 2, 330, alpha=seg(t, 0, .3))
    mini_invoice(im, d, 290, 860, c['inv_a'][0], False, eo(seg(t, .3, 1.2)), c['inv_a'][1])
    mini_invoice(im, d, 790, 860, c['inv_b'][0], True, eo(seg(t, .9, 1.8)), c['inv_b'][1])
    q = eo(seg(t, 2.1, 2.6))
    if q > 0:
        ti = timg(c['inv_line'], font('ExtraBold', 46), WHITE, 820)
        d.rounded_rectangle((100, 1300, W - 100, 1300 + ti.height + 70), 22, fill=NAVY)
        put(im, ti, W / 2, 1300 + 35 + ti.height / 2, alpha=q)
    put(im, timg(c['inv_src'], font('Medium', 30), GREY, 880), W / 2, 1610, alpha=seg(t, 2.6, 3.0))
    footer(im, c, False); return im

def d_boxes(t, c):
    im, d = d_bg()
    put(im, timg(c['steps_title'], font('Black', 64), NAVY, 900, lh=1.1), W / 2, 300, alpha=seg(t, 0, .3))
    per = 2.5
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; p = eo(seg(t, t0, t0 + .5)); g = seg(t, t0 + 1.0, t0 + 1.5); y = 470 + i * 330
        if p <= 0: continue
        d.rounded_rectangle((100, y + 30 * (1 - p), W - 100, y + 280 + 30 * (1 - p)), 24, fill=WHITE, outline=GOLD if g >= 1 else LINE, width=4)
        bx, by = 200, y + 140 + 30 * (1 - p)
        if g > 0: check(d, bx, by, 58, g)
        else: d.rounded_rectangle((bx - 52, by - 52, bx + 52, by + 52), 14, outline=NAVY, width=6)
        ti = timg(tt, font('ExtraBold', 50), NAVY, 660, align='left'); si = timg(ss, font('Medium', 36), GREY, 660, align='left')
        yy = by - (ti.height + 10 + si.height) / 2
        put(im, ti, 300, yy, 'tl', alpha=p); put(im, si, 300, yy + ti.height + 10, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    footer(im, c, False); return im

SOLUTION_DATE = [(d_open, 4.6, 'open'), (d_invoices, 4.6, 'law'), (d_boxes, 8.4, 'steps'), (q_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

mv.MODELS.update({'ALERTE_CLOCK': ALERTE_CLOCK, 'SOLUTION_DATE': SOLUTION_DATE})

# ======================= INVESTOR · opening (h) corridor =======================
def corridor_open(t, c):
    import make_invest as mi
    from make_varied import IVO, SOFT
    im = mi.BG(c); d = ImageDraw.Draw(im)
    put(im, timg(c['q'], font('Black', 88), IVO, 920, align='left', lh=1.08), 90, 200, 'tl')            # frame 1
    # ocean strip on the left
    d.rectangle((0, 760, 120, 1260), fill=(20, 48, 84))
    put(im, timg(c['ocean'], font('SemiBold', 28), SOFT, 300), 20, 1280, 'tl')
    P = c['pts']                         # [[x, y, label, side], ...]
    seg_t = [(0, 1), (1, 2), (2, 3), (3, 4)]
    p = eo(seg(t, .2, 2.0)); total = len(seg_t)
    pos = None
    for k, (a, b) in enumerate(seg_t):
        q = clampq(p * total - k)
        if q <= 0: break
        (xa, ya), (xb, yb) = P[a][:2], P[b][:2]
        col = SOFT if k == 0 else GOLD
        N = 18
        for i in range(int(N * q)):
            if k == 1 or i % 2 == 0:
                d.line((xa + (xb - xa) * i / N, ya + (yb - ya) * i / N, xa + (xb - xa) * (i + 1) / N, ya + (yb - ya) * (i + 1) / N), fill=col, width=10)
        pos = (xa + (xb - xa) * q, ya + (yb - ya) * q)
    # border line between Angola and the DRC
    bq = seg(t, .9, 1.3); bx = c['border_x']
    if bq > 0:
        for yy in range(700, int(700 + 520 * bq), 34): d.line((bx, yy, bx, yy + 18), fill=RED, width=5)
        put(im, timg(c['border_lab'], font('Bold', 32), IVO, 300), bx, 670, alpha=bq)
    for i, (x, y, lab, side) in enumerate(P):
        q = seg(t, .2 + i * .4, .5 + i * .4)
        if q <= 0 or not lab: continue
        r = 16 * (back(q) if q < 1 else 1); d.ellipse((x - r, y - r, x + r, y + r), fill=IVO if i == 0 else GOLD)
        ti = timg(lab, font('Bold', 36), IVO, 320, align='left')
        if side == 'above': put(im, ti, x - ti.width / 2, y - 70, 'tl', alpha=q)
        elif side == 'below': put(im, ti, x - ti.width / 2, y + 30, 'tl', alpha=q)
        elif side == 'left': put(im, ti, x - ti.width - 28, y - 22, 'tl', alpha=q)
        else: put(im, ti, x + 28, y - 22, 'tl', alpha=q)
    if pos is not None and p < 1:
        d.rounded_rectangle((pos[0] - 26, pos[1] - 16, pos[0] + 26, pos[1] + 16), 8, fill=IVO)
    # legal-system labels
    for i, (lab, x) in enumerate(c['sys_labels']):
        q = eo(seg(t, 2.0 + i * .3, 2.4 + i * .3))
        if q <= 0: continue
        ti = timg(lab, font('ExtraBold', 38), NAVY, 420); w = ti.width + 50
        d.rounded_rectangle((x - w / 2, 1150 + 20 * (1 - q), x + w / 2, 1150 + ti.height + 36 + 20 * (1 - q)), 30, fill=GOLD if i else SOFT)
        put(im, ti, x, 1150 + 18 + ti.height / 2 + 20 * (1 - q), alpha=q)
    put(im, timg(c['q_sub'], font('SemiBold', 50), GOLD, 920, align='left'), 90, 1330, 'tl', alpha=seg(t, 2.6, 3.0))
    if c.get('map_src'): put(im, timg(c['map_src'], font('Medium', 30), SOFT, 900), W / 2, 1560, alpha=seg(t, 2.8, 3.2))
    mi.foot(im, c); return im

def clampq(x): return max(0., min(1., x))

def register_invest():
    import make_invest as mi
    mi.S['corridor_open'] = corridor_open
    return mi

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    inv = 'scenes' in cfg[0]
    if inv: mi = register_invest()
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
