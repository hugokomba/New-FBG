"""Constructions added 15/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_NEQ    : opening (g) myth / reality, centred: the myth sits in a grey card from frame 1 and is crossed by a red X,
                  the reality card zooms in, then a giant '10 % ≠ 10 %' with a red '≠'; two-column comparison screen
                  (Brazzaville | Kinshasa) whose rows fill in alternately; consequence screen of three pills sliding in
                  from alternating sides; checklist as square-numbered rows on a vertical progress rail turning green;
                  CTA with keyword. Background: two discreet vertical bands (two banks of the river).
  SOLUTION_DOC  : opening (d) concrete scene: the time in big type, a drawn contract sheet that receives a red stamp,
                  the pain line; giant figure card ('213') with a gold underline; checklist on one large white sheet
                  with a green progress bar on top and square boxes that tick; team cards with logos; gold CTA band.
Chinese renders: VIDEO_LANG=ZH python3 make_day15.py cfg_zh.json
Usage: python3 make_day15.py config.json [frames|<name filter>]
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, a_cta, s_cta)
from make_daily import q_team

PANEL = (18, 40, 70); EDGE = (50, 72, 106); MUTE = (150, 160, 178)

# ======================= ALERTE · opening (g) myth / reality, centred =======================
def n_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 150, H), fill=(14, 35, 63)); d.rectangle((W - 150, 0, W, H), fill=(14, 35, 63))
    for y in range(200, H - 240, 90):
        d.line((30, y, 120, y + 30), fill=(22, 46, 80), width=3); d.line((W - 120, y + 30, W - 30, y), fill=(22, 46, 80), width=3)
    return im, d

def kick(im, c, y=150):
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, y)

def chip_c(im, d, cx, y, text, bg, fg):
    ti = timg(text, font('Black', 38), fg, 600); w = ti.width + 56
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + ti.height + 26), 14, fill=bg); put(im, ti, cx - ti.width / 2, y + 13, 'tl')

def n_open(t, c):
    im, d = n_bg(); kick(im, c)
    chip_c(im, d, W / 2, 260, c['myth_chip'], (90, 100, 118), WHITE)
    mi = timg(c['myth'], font('ExtraBold', 62), (196, 204, 218), 760, lh=1.15)
    y0 = 350; d.rounded_rectangle((W / 2 - 420, y0, W / 2 + 420, y0 + mi.height + 70), 26, fill=PANEL)
    put(im, mi, W / 2, y0 + 35 + mi.height / 2)
    x = eo(seg(t, .5, 1.0)); x0, x1, ya, yb = W / 2 - 400, W / 2 + 400, y0 + 10, y0 + mi.height + 60
    if x > 0:
        d.line((x0, ya, x0 + (x1 - x0) * x, ya + (yb - ya) * x), fill=RED, width=12)
        d.line((x1, ya, x1 - (x1 - x0) * x, ya + (yb - ya) * x), fill=RED, width=12)
    r = eo(seg(t, 1.2, 1.7)); yr = y0 + mi.height + 130
    if r > 0:
        chip_c(im, d, W / 2, yr, c['real_chip'], GOLD, NAVY)
        ri = timg(c['reality'], font('Black', 74), WHITE, 860, lh=1.12)
        put(im, ri, W / 2, yr + 110 + ri.height / 2, alpha=r, scale=1.15 - .15 * r)
    q = eo(seg(t, 2.3, 2.9))
    if q > 0:
        fa = font('Black', 150); y = 1400
        a = timg(c['neq'][0], fa, WHITE, 500); b = timg('≠', fa, RED, 200); e = timg(c['neq'][1], fa, WHITE, 500)
        tw = a.width + b.width + e.width + 60; xx = W / 2 - tw / 2
        put(im, a, xx, y - a.height / 2, 'tl', alpha=q); put(im, b, xx + a.width + 30 + b.width / 2, y, scale=1.6 - .6 * q, alpha=q)
        put(im, e, xx + a.width + b.width + 60, y - e.height / 2, 'tl', alpha=q)
    sub(im, c, 'open', t - .3); footer(im, c, True); return im

def n_compare(t, c):
    im, d = n_bg(); kick(im, c)
    put(im, timg(c['cmp_title'], font('ExtraBold', 60), WHITE, 900), W / 2, 270, alpha=seg(t, 0, .3))
    cols = [c['left'], c['right']]; cx = [300, 780]; colw = 430
    for k, col in enumerate(cols):
        p = eo(seg(t, .1 + k * .2, .5 + k * .2))
        d.rounded_rectangle((cx[k] - colw / 2, 380, cx[k] + colw / 2, 1300), 26, fill=PANEL, outline=EDGE, width=2)
        d.rectangle((cx[k] - colw / 2, 380, cx[k] + colw / 2, 392), fill=GOLD if k == 0 else RED)
        put(im, timg(col['head'], font('Black', 46), WHITE, colw - 40), cx[k], 450, alpha=p)
        put(im, timg(col['ref'], font('Bold', 32), GOLD, colw - 50), cx[k], 535, alpha=p)
    n = max(len(cols[0]['rows']), len(cols[1]['rows']))
    for i in range(n):
        for k, col in enumerate(cols):
            if i >= len(col['rows']): continue
            t0 = .6 + i * .9 + k * .35; p = eo(seg(t, t0, t0 + .45)); y = 650 + i * 210
            if p <= 0: continue
            d.line((cx[k] - colw / 2 + 40, y - 30, cx[k] + colw / 2 - 40, y - 30), fill=EDGE, width=2)
            put(im, timg(col['rows'][i], font('ExtraBold', 42), WHITE, colw - 60, lh=1.12), cx[k], y + 50 + 30 * (1 - p), alpha=p)
    put(im, timg(c['cmp_src'], font('Medium', 30), MUTE, 880), W / 2, 1420, alpha=seg(t, 3.2, 3.6))
    sub(im, c, 'cmp', t - .2); footer(im, c, True); return im

def n_conseq(t, c):
    im, d = n_bg(); kick(im, c)
    z = eo(seg(t, 0, .6))
    put(im, timg(c['cq_title'], font('Black', 84), WHITE, 860, lh=1.1), W / 2, 470, scale=1.1 - .1 * z, alpha=z)
    d.rectangle((W / 2 - 160 * z, 640, W / 2 + 160 * z, 650), fill=RED)
    for i, txt in enumerate(c['cq']):
        p = eo(seg(t, .6 + i * .5, 1.1 + i * .5)); y = 820 + i * 200; sgn = -1 if i % 2 == 0 else 1
        if p <= 0: continue
        ti = timg(txt, font('ExtraBold', 50), NAVY, 760); w = ti.width + 100
        xc = W / 2 + sgn * 500 * (1 - p)
        d.rounded_rectangle((xc - w / 2, y, xc + w / 2, y + ti.height + 50), (ti.height + 50) // 2, fill=GOLD)
        put(im, ti, xc, y + (ti.height + 50) / 2)
    sub(im, c, 'cq', t); footer(im, c, True); return im

def n_checks(t, c):
    im, d = n_bg(); kick(im, c)
    put(im, timg(c['checks_title'], font('ExtraBold', 64), WHITE, 860), W / 2, 290, alpha=seg(t, 0, .3))
    x = 250; ytop, ybot = 460, 1420; per = 2.0
    d.line((x, ytop, x, ybot), fill=EDGE, width=8)
    for i, (tt, ss) in enumerate(c['checks']):
        t0 = .3 + i * per; y = ytop + 90 + i * 320; p = eo(seg(t, t0, t0 + .5)); g = seg(t, t0 + .9, t0 + 1.3)
        if g > 0: d.line((x, ytop, x, y), fill=GREEN, width=8)
        if g > 0: check(d, x, y, 62, g)
        else:
            d.rounded_rectangle((x - 62, y - 62, x + 62, y + 62), 18, fill=NAVY, outline=RED, width=6)
            put(im, timg(str(i + 1), font('Black', 64), RED, 100), x, y - 2)
        if p > 0:
            ti = timg(tt, font('ExtraBold', 50), WHITE, 620, align='left'); si = timg(ss, font('Medium', 38), LGREY, 620, align='left')
            y1 = y - (ti.height + 12 + si.height) / 2
            put(im, ti, 350 + 50 * (1 - p), y1, 'tl', alpha=p); put(im, si, 350 + 50 * (1 - p), y1 + ti.height + 12, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    sub(im, c, 'checks', t); footer(im, c, True); return im

ALERTE_NEQ = [(n_open, 5.0, 'open'), (n_compare, 7.0, 'cmp'), (n_conseq, 4.2, 'cq'), (n_checks, 7.0, 'checks'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (d) concrete scene with a stamped contract =======================
def s2_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for i in range(5): d.arc((-420 - i * 90, -420 - i * 90, 420 + i * 90, 420 + i * 90), 0, 90, fill=LINE, width=3)   # corner arcs
    return im, d

def contract(im, d, cx, cy, p, c, stamped):
    w, h = 520, 640; x0, y0 = cx - w / 2, cy - h / 2 + 80 * (1 - p)
    d.rounded_rectangle((x0 + 14, y0 + 14, x0 + w + 14, y0 + h + 14), 18, fill=(224, 218, 202))
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 18, fill=WHITE, outline=LINE, width=3)
    put(im, timg(c['doc_title'], font('Black', 40), NAVY, w - 80), cx, y0 + 70)
    for k in range(7): d.rounded_rectangle((x0 + 50, y0 + 140 + k * 52, x0 + w - 50 - (k % 3) * 60, y0 + 160 + k * 52), 8, fill=LINE)
    d.line((x0 + 60, y0 + h - 90, x0 + 230, y0 + h - 90), fill=NAVY, width=3); d.line((x0 + w - 230, y0 + h - 90, x0 + w - 60, y0 + h - 90), fill=NAVY, width=3)
    if stamped > 0:
        st = timg(c['stamp'], font('Black', 72), RED, 600)
        lay = Image.new('RGBA', (st.width + 70, st.height + 46), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((4, 4, st.width + 64, st.height + 40), 14, outline=RED, width=8); lay.alpha_composite(st, (35, 21))
        lay = lay.rotate(12, expand=True, resample=Image.BICUBIC)
        put(im, lay, cx, cy + 30, scale=1.8 - .8 * stamped, alpha=stamped)

def e_open(t, c):
    im, d = s2_bg()
    put(im, timg(c['scene_time'], font('Black', 100), NAVY, 960), W / 2, 220)                       # frame 1
    put(im, timg(c['scene_what'], font('ExtraBold', 52), GOLD, 940), W / 2, 340, alpha=seg(t, .2, .5))
    contract(im, d, W / 2, 800, eo(seg(t, .2, .8)), c, eo(seg(t, 1.3, 1.6)))
    q = eo(seg(t, 1.9, 2.4)); put(im, timg(c['pain1'], font('ExtraBold', 62), NAVY, 940), W / 2, 1270, alpha=q)
    r = eo(seg(t, 2.6, 3.1)); p2 = timg(c['pain2'], font('Black', 72), NAVY, 940)
    put(im, p2, W / 2, 1360 + p2.height / 2, alpha=r, scale=1.12 - .12 * r)
    if r > 0: d.rectangle((W / 2 - 240 * r, 1390 + p2.height, W / 2 + 240 * r, 1400 + p2.height), fill=GOLD)
    footer(im, c, False); return im

def e_big(t, c):
    im, d = s2_bg()
    put(im, timg(c['big_ref'], font('Bold', 42), GREY, 900), W / 2, 380, alpha=seg(t, 0, .3))
    p = eo(seg(t, .1, .9)); n = int(round(int(c['big']) * p)) if c['big'].isdigit() else c['big']
    d.rounded_rectangle((140, 470, W - 140, 1150), 40, fill=WHITE, outline=GOLD, width=5)
    put(im, timg(str(n), font('Black', 300), NAVY, 800), W / 2, 740)
    d.rectangle((W / 2 - 220 * p, 920, W / 2 + 220 * p, 934), fill=GOLD)
    put(im, timg(c['big_label'], font('ExtraBold', 50), NAVY, 720), W / 2, 1040, alpha=seg(t, .8, 1.2))
    put(im, timg(c['big_src'], font('Medium', 32), GREY, 860), W / 2, 1260, alpha=seg(t, 1.4, 1.8))
    footer(im, c, False); return im

def e_sheet(t, c):
    im, d = s2_bg()
    x0, y0, x1, y1 = 100, 300, W - 100, 1500
    d.rounded_rectangle((x0 + 12, y0 + 12, x1 + 12, y1 + 12), 28, fill=(226, 220, 204))
    d.rounded_rectangle((x0, y0, x1, y1), 28, fill=WHITE, outline=LINE, width=3)
    put(im, timg(c['steps_title'], font('ExtraBold', 58), NAVY, x1 - x0 - 100), W / 2, y0 + 90)
    per = 2.4; done = sum(seg(t, .4 + i * per + 1.0, .4 + i * per + 1.4) for i in range(3)) / 3
    d.rounded_rectangle((x0 + 60, y0 + 170, x1 - 60, y0 + 190), 10, fill=LINE)
    if done > 0: d.rounded_rectangle((x0 + 60, y0 + 170, x0 + 60 + (x1 - x0 - 120) * done, y0 + 190), 10, fill=GREEN)
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; y = y0 + 320 + i * 320; p = eo(seg(t, t0, t0 + .5)); g = seg(t, t0 + 1.0, t0 + 1.4)
        bx = x0 + 110
        if g > 0:
            d.rounded_rectangle((bx - 50, y - 50, bx + 50, y + 50), 16, fill=GREEN)
            a, b, e = (bx - 24, y + 2), (bx - 6, y + 22), (bx + 28, y - 20); q = g
            d.line((a, b, (b[0] + (e[0] - b[0]) * q, b[1] + (e[1] - b[1]) * q)), fill=WHITE, width=12, joint='curve')
        else:
            d.rounded_rectangle((bx - 50, y - 50, bx + 50, y + 50), 16, fill=WHITE, outline=GOLD, width=6)
        if p > 0:
            ti = timg(tt, font('ExtraBold', 48), NAVY, 640, align='left'); si = timg(ss, font('Medium', 36), GREY, 640, align='left')
            yy = y - (ti.height + 10 + si.height) / 2
            put(im, ti, bx + 100, yy + 30 * (1 - p), 'tl', alpha=p); put(im, si, bx + 100, yy + ti.height + 10, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
        if i < 2: d.line((x0 + 60, y + 160, x1 - 60, y + 160), fill=LINE, width=2)
    footer(im, c, False); return im

SOLUTION_DOC = [(e_open, 4.6, 'open'), (e_big, 3.6, 'ctx'), (e_sheet, 8.4, 'steps'), (q_team, 3.0, 'team'), (s_cta, 4.2, 'cta')]

mv.MODELS.update({'ALERTE_NEQ': ALERTE_NEQ, 'SOLUTION_DOC': SOLUTION_DOC})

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
