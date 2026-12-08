"""Constructions added 08/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_MYTH    : opening (g) myth struck through, then reality typed letter by letter;
                   side-panel layout (red band on the left), giant figure zoom, stacked order cards sliding
                   from the right, check cards, 'still open' screen, CTA with keyword.
  SOLUTION_SCENE : opening (d) concrete scene ('Monday, 9 a.m.') with a phone drawn in simple shapes,
                   tiles that pop, checklist as a vertical timeline (frise) whose nodes turn green,
                   'one mistake' card, team cards with logos, gold CTA band.
Usage: python3 make_day08.py config.json [frames]
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, a_cta, s_cta)
from make_daily import q_team

PANEL = (16, 38, 68)

# ======================= ALERTE · opening (g) myth / reality =======================
def m_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 70, H), fill=PANEL); d.rectangle((70, 0, 76, H), fill=RED)    # side panel
    for y in range(300, H - 260, 160): d.line((76, y, 120, y), fill=NAVY2, width=3)   # discreet ticks
    return im, d

def kicker(im, c):
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 900, align='left'), 130, 150, 'tl')

def g_open(t, c):
    im, d = m_bg(); kicker(im, c)
    # myth: visible from frame 1, struck through in red
    chip = timg(c['myth_chip'], font('Black', 40), WHITE, 400)
    d.rounded_rectangle((130, 300, 130 + chip.width + 50, 300 + chip.height + 26), 12, fill=(90, 100, 118))
    put(im, chip, 155, 312, 'tl')
    mi = timg(c['myth'], font('ExtraBold', 70), (190, 198, 212), 880, align='left')
    put(im, mi, 130, 400, 'tl')
    s = eo(seg(t, .5, 1.1))
    fm = font('ExtraBold', 70)
    for k, l in enumerate(mv.wrap(c['myth'], fm, 880)):
        yy = 400 + int(70 * 1.18 * k + 46); lw = mv._D.textlength(l, font=fm) + 10
        d.rectangle((126, yy, 126 + lw * s, yy + 9), fill=RED)
    # reality: chip, then text typed letter by letter
    r0 = 1.3
    if t >= r0:
        y0 = 420 + mi.height + 120
        chip2 = timg(c['real_chip'], font('Black', 40), NAVY, 400)
        p = eo(seg(t, r0, r0 + .3))
        d.rounded_rectangle((130, y0, 130 + (chip2.width + 50) * p, y0 + chip2.height + 26), 12, fill=GOLD)
        if p > .9: put(im, chip2, 155, y0 + 12, 'tl')
        txt = c['reality']; n = int(len(txt) * seg(t, r0 + .3, r0 + 1.9))
        shown = txt[:n]
        full = timg(txt, font('Black', 78), WHITE, 880, align='left')          # reserve the space (no jumping)
        part = timg(shown + (' ' if n < len(txt) else ''), font('Black', 78), WHITE, 880, align='left') if n else None
        if part is not None:
            # draw word-wrapped partial text using the same wrap as the full text
            ff = font('Black', 78); wl = mv.wrap(txt, ff, 880); st = int(78 * 1.18); left = n
            for i, l in enumerate(wl):
                if left <= 0: break
                seg_txt = l[:left]; left -= len(l) + 1
                put(im, timg(seg_txt, ff, WHITE, 2000, align='left'), 130, y0 + 110 + i * st, 'tl')
    sub(im, c, 'open', t - .4); footer(im, c, True); return im

def g_decision(t, c):
    im, d = m_bg(); kicker(im, c)
    put(im, timg(c['dec_ref'], font('Bold', 42), LGREY, 880, align='left'), 130, 300, 'tl', alpha=seg(t, 0, .3))
    put(im, timg(c['dec_date'], font('Black', 64), RED, 880, align='left'), 130, 370, 'tl', alpha=seg(t, .1, .4))
    z = eo(seg(t, .2, 1.0))
    put(im, timg(c['big'], font('Black', 420), WHITE, 900), W / 2 + 30, 820, scale=1.6 - .6 * z, alpha=z)
    put(im, timg(c['big_label'], font('ExtraBold', 64), GOLD, 880), W / 2 + 30, 1110, alpha=seg(t, .9, 1.3))
    put(im, timg(c['big_note'], font('SemiBold', 44), WHITE, 860), W / 2 + 30, 1260, alpha=seg(t, 1.3, 1.7))
    put(im, timg(c['dec_src'], font('Medium', 30), LGREY, 860), W / 2 + 30, 1450, alpha=seg(t, 1.8, 2.2))
    sub(im, c, 'dec', t); footer(im, c, True); return im

def g_order(t, c):
    im, d = m_bg(); kicker(im, c)
    put(im, timg(c['order_title'], font('ExtraBold', 66), WHITE, 880, align='left'), 130, 290, 'tl', alpha=seg(t, 0, .3))
    for i, txt in enumerate(c['order']):
        t0 = .3 + i * .55; p = eo(seg(t, t0, t0 + .5)); y = 470 + i * 230
        if p <= 0: continue
        x = 130 + 400 * (1 - p)
        d.rounded_rectangle((x, y, x + 840, y + 190), 22, fill=PANEL, outline=(60, 82, 116), width=2)
        d.rectangle((x, y, x + 12, y + 190), fill=RED if i == len(c['order']) - 1 else GOLD)
        put(im, timg(f'{i + 1}', font('Black', 64), GOLD, 100), x + 80, y + 95, alpha=p)
        put(im, timg(txt, font('ExtraBold', 48), WHITE, 660, align='left'), x + 150, y + 95 - timg(txt, font('ExtraBold', 48), WHITE, 660, align='left').height / 2, 'tl', alpha=p)
    put(im, timg(c['order_src'], font('Medium', 30), LGREY, 860, align='left'), 130, 1430, 'tl', alpha=seg(t, 2.6, 3.0))
    sub(im, c, 'order', t); footer(im, c, True); return im

def g_checks(t, c):
    im, d = m_bg(); kicker(im, c)
    th = timg(c['checks_title'], font('ExtraBold', 66), WHITE, 880, align='left')
    put(im, th, 130, 290, 'tl', alpha=seg(t, 0, .3))
    per = 2.1; ys = max(470, 290 + th.height + 40)
    for i, (tt, ss) in enumerate(c['checks']):
        t0 = .3 + i * per; p = eo(seg(t, t0, t0 + .5)); y = ys + i * 330
        if p <= 0: continue
        yy = y + 80 * (1 - p)
        d.rounded_rectangle((130, yy, W - 90, yy + 290), 26, fill=PANEL, outline=(60, 82, 116), width=2)
        ck = seg(t, t0 + .9, t0 + 1.3)
        if ck > 0: check(d, 230, yy + 145, 56, ck)
        else:
            d.ellipse((174, yy + 89, 286, yy + 201), outline=RED, width=6)
            put(im, timg(str(i + 1), font('Black', 60), RED, 100), 230, yy + 143)
        ti = timg(tt, font('ExtraBold', 52), WHITE, 620, align='left'); si = timg(ss, font('Medium', 38), LGREY, 620, align='left')
        y1 = yy + 145 - (ti.height + 14 + si.height) / 2
        put(im, ti, 330, y1, 'tl', alpha=p)
        put(im, si, 330, y1 + ti.height + 14, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    sub(im, c, 'checks', t); footer(im, c, True); return im

def g_open_q(t, c):
    im, d = m_bg(); kicker(im, c)
    put(im, timg(c['unk_kicker'], font('Bold', 44), RED, 880), W / 2 + 30, 470, alpha=seg(t, 0, .3))
    p = eo(seg(t, .2, .7))
    d.rounded_rectangle((170, 560, W - 110, 860), 30, outline=(200, 38, 38), width=4)
    put(im, timg(c['unk'], font('ExtraBold', 54), WHITE, 720), W / 2 + 30, 710, alpha=p)
    q = eo(seg(t, 1.0, 1.5))
    put(im, timg(c['unk_line'], font('Black', 72), GOLD, 860), W / 2 + 30, 1100, alpha=q, scale=1.1 - .1 * q)
    sub(im, c, 'unk', t); footer(im, c, True); return im

ALERTE_MYTH = [(g_open, 4.8, 'open'), (g_decision, 4.0, 'dec'), (g_order, 4.4, 'order'), (g_checks, 7.2, 'checks'),
               (g_open_q, 3.4, 'unk'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (d) concrete scene =======================
def d_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for x in range(-200, W + 400, 140): d.line((x, H - 230, x + 260, H - 520), fill=LINE, width=2)   # faint diagonal hatch, bottom
    return im, d

def phone(d, im, cx, cy, p, c, locked):
    w, h = 360, 660
    x0, y0 = cx - w / 2, cy - h / 2 + 60 * (1 - p)
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 50, fill=NAVY)
    d.rounded_rectangle((x0 + 18, y0 + 50, x0 + w - 18, y0 + h - 40), 30, fill=WHITE)
    d.rounded_rectangle((cx - 50, y0 + 20, cx + 50, y0 + 32), 6, fill=(40, 60, 90))
    for k in range(3): d.rounded_rectangle((x0 + 50, y0 + 110 + k * 70, x0 + w - 50 - k * 50, y0 + 140 + k * 70), 12, fill=LINE)
    bx0, by0 = x0 + 50, y0 + h - 200
    d.rounded_rectangle((bx0, by0, x0 + w - 50, by0 + 100), 24, fill=(200, 200, 200) if locked else GOLD)
    put(im, timg(c['phone_btn'], font('Black', 44), WHITE, 260), cx, by0 + 50)
    if locked:   # padlock
        lx, ly = cx, y0 + 380
        d.rounded_rectangle((lx - 60, ly - 10, lx + 60, ly + 80), 14, fill=GOLD)
        d.arc((lx - 40, ly - 80, lx + 40, ly + 10), 180, 360, fill=GOLD, width=14)

def d_open(t, c):
    im, d = d_bg()
    put(im, timg(c['scene_time'], font('Black', 104), NAVY, 960), W / 2, 230)               # frame 1
    put(im, timg(c['scene_what'], font('ExtraBold', 56), GOLD, 960), W / 2, 360, alpha=seg(t, .2, .5))
    p = eo(seg(t, .3, .9)); phone(d, im, W / 2, 820, p, c, locked=t > 1.5)
    q = eo(seg(t, 1.8, 2.3))
    put(im, timg(c['pain1'], font('ExtraBold', 66), NAVY, 940), W / 2, 1300, alpha=q)
    r = eo(seg(t, 2.6, 3.1))
    put(im, timg(c['pain2'], font('Black', 76), NAVY, 940), W / 2, 1430, alpha=r, scale=1.12 - .12 * r)
    if r > 0: d.rectangle((W / 2 - 260 * r, 1500, W / 2 + 260 * r, 1510), fill=GOLD)
    footer(im, c, False); return im

def d_tiles(t, c):
    im, d = d_bg()
    for i, w in enumerate(c['tiles']):
        p = seg(t, .1 + i * .3, .5 + i * .3); y = 380 + i * 210
        if p <= 0: continue
        sc = back(p) if p < 1 else 1
        tile = Image.new('RGBA', (800, 160), (0, 0, 0, 0)); td = ImageDraw.Draw(tile)
        td.rounded_rectangle((0, 0, 799, 159), 80, fill=WHITE, outline=GOLD, width=5)
        fs = 64
        while mv._D.textlength(w, font=font('Black', fs)) > 700: fs -= 2
        ti = timg(w, font('Black', fs), NAVY, 2000)
        tile.alpha_composite(ti, (int(400 - ti.width / 2), int(80 - fs * .62)))
        put(im, tile, W / 2, y + 80, scale=sc)
    put(im, timg(c['tiles_line'], font('ExtraBold', 58), NAVY, 920), W / 2, 1200, alpha=seg(t, 1.3, 1.7))
    footer(im, c, False); return im

def d_frise(t, c):
    im, d = d_bg()
    put(im, timg(c['steps_title'], font('ExtraBold', 66), NAVY, 940), W / 2, 260, alpha=seg(t, 0, .4))
    x = 190; ytop, ybot = 430, 1430
    d.line((x, ytop, x, ytop + (ybot - ytop) * eo(seg(t, .1, 1.0))), fill=LINE, width=10)
    per = 2.5
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; y = ytop + 60 + i * 340; p = eo(seg(t, t0, t0 + .5))
        g = seg(t, t0 + 1.0, t0 + 1.4)
        if g > 0:
            d.line((x, ytop, x, y), fill=GREEN, width=10)
            check(d, x, y, 58, g)
        else:
            d.ellipse((x - 58, y - 58, x + 58, y + 58), fill=WHITE, outline=GOLD, width=6)
            put(im, timg(str(i + 1), font('Black', 60), GOLD, 100), x, y - 2)
        if p > 0:
            put(im, timg(tt, font('ExtraBold', 54), NAVY, 720, align='left'), 290 + 60 * (1 - p), y - 60, 'tl', alpha=p)
            put(im, timg(ss, font('Medium', 38), GREY, 720, align='left'), 290 + 60 * (1 - p), y + 20, 'tl', alpha=seg(t, t0 + .3, t0 + .8))
    footer(im, c, False); return im

def d_warn(t, c):
    im, d = d_bg()
    p = eo(seg(t, 0, .5))
    d.rounded_rectangle((110, 600 + 40 * (1 - p), W - 110, 1200 + 40 * (1 - p)), 30, fill=NAVY)
    put(im, timg(c['warn_head'], font('Bold', 40), GOLD, 800), W / 2, 700 + 40 * (1 - p), alpha=p)
    put(im, timg(c['warn_big'], font('Black', 76), WHITE, 780), W / 2, 900 + 40 * (1 - p), alpha=seg(t, .3, .7))
    u = eo(seg(t, 1.0, 1.4)); d.rectangle((W / 2 - 260, 1040, W / 2 - 260 + 520 * u, 1050), fill=GOLD)
    put(im, timg(c['warn_note'], font('SemiBold', 42), LGREY, 780), W / 2, 1110, alpha=seg(t, 1.2, 1.6))
    footer(im, c, False); return im

SOLUTION_SCENE = [(d_open, 4.6, 'open'), (d_tiles, 3.2, 'ctx'), (d_frise, 8.4, 'steps'), (d_warn, 3.0, 'warn'),
                  (q_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

mv.MODELS.update({'ALERTE_MYTH': ALERTE_MYTH, 'SOLUTION_SCENE': SOLUTION_SCENE})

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
