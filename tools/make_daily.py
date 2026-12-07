"""Daily constructions added 07/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_COUNT   : opening (e) countdown (big day counter that ticks down to D-day, red date),
                   left-aligned red-bar layout, stacked count-up figures, numbered check cards, CTA.
  SOLUTION_Q     : opening (a) direct question (three form names pop in, then the pain line),
                   centred typography, checklist as stacked cards with the check on the right,
                   law card, team cards with logos, gold CTA band.
Usage: python3 make_daily.py config.json [frames]
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, logo, a_cta, s_cta, clamp)

# ======================= ALERTE · opening (e) countdown =======================
def al_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for y in range(140, H - 200, 120): d.line((0, y, W, y), fill=NAVY2, width=2)   # discreet ruled lines
    return im, d

def c_open(t, c):
    im, d = al_bg()
    put(im, timg(c['kicker'], font('Bold', 38), GOLD, 960), W / 2, 200)
    # counter: from start down to target in 1.6 s, visible from the first frame
    a, b = c['count_from'], c['count_to']
    v = int(round(a - (a - b) * eo(seg(t, 0, 1.6))))
    tick = (t * (a - b) / 1.6) % 1 if t < 1.6 else 0
    r = 300; cx, cy = W / 2, 640
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(40, 60, 90), width=18)
    frac = 1 - eo(seg(t, 0, 1.6)) * (1 - b / a)
    d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=RED, width=18)
    put(im, timg(c['count_pre'] + str(v), font('Black', 180), WHITE, 1000), cx, cy - 30, scale=1 + .06 * (1 - tick) * (t < 1.6))
    put(im, timg(c['count_unit'], font('ExtraBold', 58), LGREY, 600), cx, cy + 150)
    put(im, timg(c['date'], font('Black', 96), RED, 1000), W / 2, 1060, alpha=seg(t, 1.4, 1.8), scale=1.2 - .2 * eo(seg(t, 1.4, 1.8)))
    put(im, timg(c['hook'], font('ExtraBold', 62), WHITE, 920), W / 2, 1330)
    sub(im, c, 'open', t - .4); footer(im, c, True); return im

def c_ctx(t, c):
    im, d = al_bg()
    d.rectangle((90, 300, 104, 300 + 820 * eo(seg(t, 0, .5))), fill=RED)
    y = 300
    for i, (txt, col, sz) in enumerate(c['ctx_lines']):
        p = eo(seg(t, .15 + i * .45, .55 + i * .45))
        ti = timg(txt, font('Black' if i else 'ExtraBold', sz), tuple(col), 860, align='left')
        put(im, ti, 140 + 70 * (1 - p), y, 'tl', alpha=p); y += ti.height + 40
    put(im, timg(c['ctx_src'], font('Medium', 32), LGREY, 860, align='left'), 140, 1240, 'tl', alpha=seg(t, 1.4, 1.8))
    sub(im, c, 'ctx', t); footer(im, c, True); return im

def c_figs(t, c):
    im, d = al_bg()
    put(im, timg(c['figs_title'], font('ExtraBold', 58), WHITE, 940), W / 2, 260, alpha=seg(t, 0, .3))
    for i, (pre, num, dec, suf, label) in enumerate(c['figs']):
        t0 = .2 + i * .7; p = eo(seg(t, t0, t0 + .9)); y = 430 + i * 320
        if t < t0: continue
        d.rounded_rectangle((110, y, W - 110, y + 290), 26, fill=(18, 42, 74))
        d.rectangle((110, y, 122, y + 290), fill=RED if i == 0 else GOLD)
        val = num * p
        s = (f'{val:.{dec}f}' if dec else f'{int(round(val))}')
        if c['lang'] == 'FR': s = s.replace('.', ',')
        put(im, timg(pre + s + suf, font('Black', 120), RED if i == 0 else GOLD, 820, align='left'), 170, y + 30, 'tl')
        put(im, timg(label, font('SemiBold', 40), WHITE, 800, align='left'), 170, y + 170, 'tl', alpha=seg(t, t0 + .4, t0 + .8))
    put(im, timg(c['figs_note'], font('SemiBold', 38), LGREY, 900), W / 2, 1440, alpha=seg(t, 2.4, 2.8))
    sub(im, c, 'figs', t); footer(im, c, True); return im

def c_checks(t, c):
    im, d = al_bg()
    put(im, timg(c['checks_title'], font('ExtraBold', 64), WHITE, 940), W / 2, 280, alpha=seg(t, 0, .3))
    per = 2.2
    for i, (tt, ss) in enumerate(c['checks']):
        t0 = .3 + i * per; p = eo(seg(t, t0, t0 + .5)); y = 450 + i * 340
        if p <= 0: continue
        x = 110 + 200 * (1 - p)
        d.rounded_rectangle((x, y, x + 860, y + 290), 26, fill=(18, 42, 74), outline=(60, 82, 116), width=2)
        ck = seg(t, t0 + .9, t0 + 1.3)
        if ck > 0: check(d, x + 100, y + 145, 56, ck)
        else:
            d.ellipse((x + 44, y + 89, x + 156, y + 201), outline=RED, width=6)
            put(im, timg(str(i + 1), font('Black', 60), RED, 100), x + 100, y + 143)
        put(im, timg(tt, font('ExtraBold', 54), WHITE, 640, align='left'), x + 200, y + 50, 'tl', alpha=p)
        put(im, timg(ss, font('Medium', 38), LGREY, 640, align='left'), x + 200, y + 150, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    sub(im, c, 'checks', t); footer(im, c, True); return im

def c_open_q(t, c):
    im, d = al_bg()
    put(im, timg(c['unk_kicker'], font('Bold', 40), RED, 940), W / 2, 420, alpha=seg(t, 0, .3))
    for i, txt in enumerate(c['unk']):
        p = eo(seg(t, .2 + i * .35, .6 + i * .35)); y = 560 + i * 170
        d.rounded_rectangle((160, y, W - 160, y + 130), 65, outline=(200, 38, 38), width=4)
        put(im, timg(txt, font('ExtraBold', 52), WHITE, 700), W / 2, y + 63, alpha=p)
    put(im, timg(c['unk_line'], font('Black', 74), GOLD, 920), W / 2, 1150, alpha=seg(t, 1.2, 1.6), scale=1.1 - .1 * eo(seg(t, 1.2, 1.6)))
    sub(im, c, 'unk', t); footer(im, c, True); return im

ALERTE_COUNT = [(c_open, 4.6, 'open'), (c_ctx, 4.0, 'ctx'), (c_figs, 4.6, 'figs'), (c_checks, 7.4, 'checks'),
                (c_open_q, 3.6, 'unk'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (a) direct question =======================
def q_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    # discreet geometric pattern: large faint circles at the corners
    for (x, y, r) in [(W + 60, 120, 380), (-80, H - 260, 340)]:
        d.ellipse((x - r, y - r, x + r, y + r), outline=LINE, width=3)
        d.ellipse((x - r + 60, y - r + 60, x + r - 60, y + r - 60), outline=LINE, width=3)
    return im, d

def q_open(t, c):
    im, d = q_bg()
    # the three form names are already on screen in frame 1 (first one fully, others pop)
    for i, w in enumerate(c['forms']):
        p = 1. if i == 0 else eo(seg(t, .25 * i, .25 * i + .35))
        put(im, timg(w, font('Black', 150), NAVY if i != 1 else GOLD, 1000), W / 2, 380 + i * 200,
            scale=(back(p) if p < 1 else 1), alpha=min(1, p * 1.5))
    q = eo(seg(t, 1.3, 1.8))
    put(im, timg(c['pain1'], font('ExtraBold', 70), NAVY, 920), W / 2, 1090, alpha=q)
    r = eo(seg(t, 2.1, 2.6))
    put(im, timg(c['pain2'], font('Black', 78), RED, 920), W / 2, 1290, alpha=r, scale=1.1 - .1 * r)
    footer(im, c, False); return im

def q_ctx(t, c):
    im, d = q_bg()
    put(im, timg(c['ctx_kicker'], font('Bold', 40), GOLD, 900), W / 2, 560, alpha=seg(t, 0, .3))
    words = c['ctx_big'].split(' '); n = int(len(words) * seg(t, .1, 1.4)) + 1
    put(im, timg(' '.join(words[:n]), font('Black', 92), NAVY, 940), W / 2, 860)
    put(im, timg(c['ctx_note'], font('Medium', 42), GREY, 900), W / 2, 1220, alpha=seg(t, 1.6, 2.0))
    footer(im, c, False); return im

def q_steps(t, c):
    im, d = q_bg()
    put(im, timg(c['steps_title'], font('ExtraBold', 68), NAVY, 940), W / 2, 330, alpha=seg(t, 0, .4))
    per = 2.6
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .3 + i * per; p = eo(seg(t, t0, t0 + .5)); y = 520 + i * 370
        if p <= 0: continue
        yy = y + 60 * (1 - p)
        d.rounded_rectangle((100, yy, W - 100, yy + 310), 30, fill=WHITE, outline=LINE, width=3)
        put(im, timg(f'0{i + 1}', font('Black', 64), GOLD, 200, align='left'), 150, yy + 40, 'tl', alpha=p)
        put(im, timg(tt, font('ExtraBold', 56), NAVY, 600, align='left'), 150, yy + 125, 'tl', alpha=p)
        put(im, timg(ss, font('Medium', 38), GREY, 620, align='left'), 150, yy + 200, 'tl', alpha=seg(t, t0 + .3, t0 + .8))
        ck = seg(t, t0 + 1.0, t0 + 1.4)
        if ck > 0: check(d, W - 200, yy + 155, 58, ck)
        else: d.ellipse((W - 258, yy + 97, W - 142, yy + 213), outline=LINE, width=6)
    footer(im, c, False); return im

def q_law(t, c):
    im, d = q_bg()
    p = eo(seg(t, 0, .5))
    d.rounded_rectangle((110, 560 + 40 * (1 - p), W - 110, 1260 + 40 * (1 - p)), 30, fill=WHITE, outline=GOLD, width=5)
    put(im, timg(c['law_head'], font('Bold', 40), GOLD, 800), W / 2, 650 + 40 * (1 - p), alpha=p)
    put(im, timg(c['law_big'], font('Black', 80), NAVY, 760), W / 2, 900 + 40 * (1 - p), alpha=seg(t, .3, .7))
    u = eo(seg(t, 1.0, 1.5)); d.rectangle((W / 2 - 280, 1080, W / 2 - 280 + 560 * u, 1092), fill=GOLD)
    put(im, timg(c['law_note'], font('SemiBold', 44), GREY, 760), W / 2, 1170, alpha=seg(t, 1.3, 1.7))
    footer(im, c, False); return im

def q_team(t, c):
    im, d = q_bg()
    put(im, timg(c['team_title'], font('ExtraBold', 60), NAVY, 940), W / 2, 450, alpha=seg(t, 0, .4))
    for i, (name, role, lg) in enumerate(c['team']):
        q = eo(seg(t, .3 + i * .4, .8 + i * .4)); y = 700 + i * 380
        d.rounded_rectangle((110, y + 40 * (1 - q), W - 110, y + 300 + 40 * (1 - q)), 30, fill=WHITE, outline=GOLD, width=4)
        if q > 0:
            put(im, logo(lg, 200), 250, y + 150 + 40 * (1 - q), alpha=q)
            ni = timg(name, font('ExtraBold', 56), NAVY, 520, align='left'); ri = timg(role, font('SemiBold', 44), GOLD, 520, align='left')
            y0 = y + 150 - (ni.height + 10 + ri.height) / 2 + 40 * (1 - q)
            put(im, ni, 400, y0, 'tl', alpha=q); put(im, ri, 400, y0 + ni.height + 10, 'tl', alpha=q)
    footer(im, c, False); return im

SOLUTION_Q = [(q_open, 4.4, 'open'), (q_ctx, 3.2, 'ctx'), (q_steps, 8.8, 'steps'), (q_law, 3.4, 'law'), (q_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

mv.MODELS.update({'ALERTE_COUNT': ALERTE_COUNT, 'SOLUTION_Q': SOLUTION_Q})

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for c in cfg:
            for fn, dur, k in mv.MODELS[c['model']]:
                fn(dur * .95, c).convert('RGB').save(c['out'][:-4] + f'_{k}.png')
                if k == 'open': fn(0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
        sys.exit()
    for c in cfg: mv.build(c); print('ok', c['out'])
