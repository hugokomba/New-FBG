"""Constructions added 13/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_BIG     : opening (b) giant figure inside a red ring, visible from frame 1; decision card with a red side bar
                   and left-aligned date; full-screen typographic rule (stacked words); horizontal clock bar with an
                   unknown start; checklist as stacked tickets whose border turns green; CTA with keyword.
  SOLUTION_COUNT : opening (e) deadline: a ring that empties around '30'; decision card with gold edge; checklist as a
                   horizontal stepper (circles turn to green checks, detail card under each); stamp statement;
                   team cards with logos; gold CTA band.
Usage: python3 make_day13.py config.json [frames|<name filter>]
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, a_cta, s_cta)
from make_daily import q_bg, logo

PANEL = (16, 38, 68)

# ======================= ALERTE · opening (b) giant figure =======================
def b_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for k in range(-H, W, 140):                     # discreet diagonal lines
        d.line((k, H, k + H, 0), fill=(16, 38, 66), width=3)
    return im, d

def kick(im, c):
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, 150)

def b_open(t, c):
    im, d = b_bg(); kick(im, c)
    cx, cy, r = W / 2, 640, 330
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(40, 62, 96), width=10)
    p = eo(seg(t, 0, 1.4))
    d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=RED, width=14)
    put(im, timg(c['big'], font('Black', c.get('big_size', 300)), WHITE, 1000), cx, cy - 20, scale=1.08 - .08 * eo(seg(t, 0, .6)))   # frame 1
    put(im, timg(c['big_label'], font('ExtraBold', 44), GOLD, 560), cx, cy + 170)
    put(im, timg(c['head1'], font('Black', 74), WHITE, 940, lh=1.1), W / 2, 1150, alpha=seg(t, .5, 1.0))
    h = eo(seg(t, 1.8, 2.3))
    put(im, timg(c['head2'], font('Black', 84), RED, 940), W / 2, 1400, alpha=h, scale=1.15 - .15 * h)
    sub(im, c, 'open', t - .4); footer(im, c, True); return im

def b_decision(t, c):
    im, d = b_bg(); kick(im, c)
    p = eo(seg(t, 0, .5))
    d.rectangle((90, 380, 104, 380 + 900 * p), fill=RED)
    ki = timg(c['dec_kicker'], font('Bold', 40), LGREY, 840, align='left')
    put(im, ki, 150, 400, 'tl', alpha=seg(t, 0, .3)); y = 400 + ki.height + 20
    q = eo(seg(t, .2, .7))
    di = timg(c['dec_date'], font('Black', 128), RED, 880, align='left')
    put(im, di, 150 - 60 * (1 - q), y, 'tl', alpha=q); y += di.height + 30
    wi = timg(c['dec_what'], font('ExtraBold', 60), WHITE, 830, align='left', lh=1.14)
    put(im, wi, 150, y, 'tl', alpha=seg(t, .8, 1.2)); y += wi.height + 40
    put(im, timg(c['dec_note'], font('SemiBold', 44), GOLD, 830, align='left'), 150, y, 'tl', alpha=seg(t, 1.4, 1.8))
    put(im, timg(c['src'], font('Medium', 30), LGREY, 880), W / 2, 1420, alpha=seg(t, 1.8, 2.2))
    sub(im, c, 'decision', t); footer(im, c, True); return im

def b_rule(t, c):
    im, d = b_bg(); kick(im, c)
    put(im, timg(c['rule_kicker'], font('Bold', 46), GOLD, 900), W / 2, 380, alpha=seg(t, 0, .3))
    y = 500
    for i, w in enumerate(c['rule_words']):
        p = eo(seg(t, .2 + i * .45, .6 + i * .45))
        col = GOLD if w == '+' else WHITE
        ti = timg(w, font('Black', 96 if w != '+' else 110), col, 900)
        put(im, ti, W / 2, y + ti.height / 2, alpha=p, scale=.7 + .3 * p); y += ti.height + 30
    put(im, timg(c['rule_note'], font('SemiBold', 42), LGREY, 880), W / 2, 1290, alpha=seg(t, 1.6, 2.0))
    put(im, timg(c['src'], font('Medium', 30), LGREY, 880), W / 2, 1440, alpha=seg(t, 1.9, 2.3))
    sub(im, c, 'rule', t); footer(im, c, True); return im

def b_clock(t, c):
    im, d = b_bg(); kick(im, c)
    put(im, timg(c['clock_title'], font('ExtraBold', 66), WHITE, 940), W / 2, 380, alpha=seg(t, 0, .3))
    x0, x1, y = 150, W - 150, 760
    p = eo(seg(t, .3, 1.4))
    d.rounded_rectangle((x0, y - 14, x1, y + 14), 14, fill=(40, 62, 96))
    d.rounded_rectangle((x0, y - 14, x0 + (x1 - x0) * p, y + 14), 14, fill=GOLD)
    r = 46 + 6 * math.sin(t * 6)
    d.ellipse((x0 - r, y - r, x0 + r, y + r), fill=RED)
    put(im, timg('?', font('Black', 70), WHITE, 100), x0, y - 4)
    d.ellipse((x1 - 46, y - 46, x1 + 46, y + 46), fill=GOLD if p >= 1 else (40, 62, 96))
    put(im, timg(c['clock_start'], font('Bold', 38), LGREY, 380, align='left'), x0 - 40, y + 80, 'tl')
    ei = timg(c['clock_end'], font('Bold', 38), LGREY, 380, align='right')
    put(im, ei, x1 + 40 - ei.width, y + 80, 'tl')
    put(im, timg(c['clock_mid'], font('Black', 96), WHITE, 600), W / 2, y - 140, alpha=seg(t, .6, 1.0))
    put(im, timg(c['clock_note'], font('ExtraBold', 54), RED, 880), W / 2, 1120, alpha=seg(t, 1.5, 1.9))
    put(im, timg(c['src'], font('Medium', 30), LGREY, 880), W / 2, 1420, alpha=seg(t, 2.0, 2.4))
    sub(im, c, 'clock', t); footer(im, c, True); return im

def b_checks(t, c):
    im, d = b_bg(); kick(im, c)
    put(im, timg(c['checks_title'], font('ExtraBold', 62), WHITE, 940), W / 2, 290, alpha=seg(t, 0, .3))
    per = 1.9
    for i, (tt, ss) in enumerate(c['checks']):
        t0 = .3 + i * per; p = eo(seg(t, t0, t0 + .5)); y = 420 + i * 330
        if p <= 0: continue
        ok = seg(t, t0 + 1.0, t0 + 1.4)
        dy = 80 * (1 - p)
        d.rounded_rectangle((100, y + dy, W - 100, y + 280 + dy), 22, fill=PANEL, outline=GREEN if ok > 0 else RED, width=5)
        for k in range(6):                         # ticket perforation
            d.ellipse((W - 300 - 6, y + 30 + k * 42 + dy, W - 300 + 6, y + 42 + k * 42 + dy), fill=NAVY)
        ti = timg(tt, font('ExtraBold', 52), WHITE, 560, align='left'); si = timg(ss, font('Medium', 36), LGREY, 560, align='left')
        y1 = y + 140 + dy - (ti.height + 12 + si.height) / 2
        put(im, ti, 150, y1, 'tl', alpha=p); put(im, si, 150, y1 + ti.height + 12, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
        if ok > 0: check(d, W - 200, y + 140 + dy, 56, ok)
        else: put(im, timg(f'0{i + 1}', font('Black', 70), GOLD, 160), W - 200, y + 140 + dy, alpha=p)
    sub(im, c, 'checks', t); footer(im, c, True); return im

ALERTE_BIG = [(b_open, 4.6, 'open'), (b_decision, 3.6, 'decision'), (b_rule, 4.0, 'rule'), (b_clock, 4.0, 'clock'),
              (b_checks, 6.6, 'checks'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (e) deadline ring =======================
def iv():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for k in range(0, W, 60): d.line((k, 0, k, 90), fill=LINE, width=2)      # discreet ruler at the top
    return im, d

def c_open(t, c):
    im, d = iv()
    put(im, timg(c['top'], font('Bold', 42), GOLD, 940), W / 2, 210)        # frame 1
    cx, cy, r = W / 2, 720, 300
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=LINE, width=26)
    p = seg(t, 0, 3.6)
    d.arc((cx - r, cy - r, cx + r, cy + r), -90 + 360 * p * .55, 270, fill=NAVY, width=26)
    put(im, timg(c['count'], font('Black', 260), NAVY, 600), cx, cy - 40)
    put(im, timg(c['count_label'], font('ExtraBold', 44), GOLD, 520), cx, cy + 130)
    put(im, timg(c['pain1'], font('Black', 72), NAVY, 940, lh=1.1), W / 2, 1230, alpha=seg(t, .4, .9))
    h = eo(seg(t, 1.7, 2.2))
    put(im, timg(c['pain2'], font('Black', 80), GOLD, 940), W / 2, 1450, alpha=h, scale=1.12 - .12 * h)
    footer(im, c, False); return im

def c_rule(t, c):
    im, d = iv()
    p = eo(seg(t, 0, .5)); x = 110 + 300 * (1 - p)
    d.rounded_rectangle((x, 560, x + 860, 1060), 28, fill=WHITE, outline=LINE, width=3)
    d.rectangle((x, 560, x + 18, 1060), fill=GOLD)
    put(im, timg(c['rule_kicker'], font('Bold', 40), GOLD, 760, align='left'), x + 70, 620, 'tl', alpha=p)
    put(im, timg(c['rule_big'], font('Black', 84), NAVY, 760, align='left', lh=1.08), x + 70, 690, 'tl', alpha=p)
    put(im, timg(c['rule_text'], font('SemiBold', 44), GREY, 760, align='left'), x + 70, 900, 'tl', alpha=seg(t, .6, 1.0))
    put(im, timg(c['src'], font('Medium', 30), GREY, 880), W / 2, 1180, alpha=seg(t, 1.0, 1.4))
    footer(im, c, False); return im

def c_steps(t, c):
    im, d = iv()
    put(im, timg(c['steps_title'], font('ExtraBold', 64), NAVY, 940), W / 2, 280, alpha=seg(t, 0, .4))
    xs = [200, W / 2, W - 200]; y = 560; per = 2.5
    d.line((xs[0], y, xs[2], y), fill=LINE, width=12)
    cur = max(0, min(2, int((t - .3) // per)))
    done = (t - .3) / per
    if done > 0: d.line((xs[0], y, xs[0] + (xs[2] - xs[0]) * min(1, done / 2.6), y), fill=GREEN, width=12)
    for i, (tt, ss) in enumerate(c['steps']):
        ok = seg(t, .3 + i * per + 1.3, .3 + i * per + 1.7)
        if ok > 0:
            check(d, xs[i], y, 70, ok)
        else:
            d.ellipse((xs[i] - 70, y - 70, xs[i] + 70, y + 70), fill=WHITE, outline=NAVY if i == cur else LINE, width=8)
            put(im, timg(str(i + 1), font('Black', 72), NAVY, 120), xs[i], y - 4)
        put(im, timg(tt, font('Bold', 36), NAVY if i <= cur else GREY, 300), xs[i], y + 150)
    t0 = .3 + cur * per; p = eo(seg(t, t0, t0 + .4))
    tt, ss = c['steps'][cur]
    d.rounded_rectangle((110, 860 + 40 * (1 - p), W - 110, 1280 + 40 * (1 - p)), 30, fill=WHITE, outline=GOLD, width=4)
    put(im, timg(c['tab'] + f' {cur + 1}', font('Bold', 34), GOLD, 600, align='left'), 170, 910 + 40 * (1 - p), 'tl', alpha=p)
    put(im, timg(tt, font('Black', 64), NAVY, 760, align='left'), 170, 970 + 40 * (1 - p), 'tl', alpha=p)
    put(im, timg(ss, font('Medium', 42), GREY, 760, align='left'), 170, 1090 + 40 * (1 - p), 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    footer(im, c, False); return im

def c_stamp(t, c):
    im, d = iv()
    p = seg(t, .1, .5); s = 1.6 - .6 * (back(p) if p < 1 else 1)
    st = Image.new('RGBA', (900, 420), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((10, 10, 890, 410), 30, outline=NAVY, width=14)
    fs = 96
    while True:
        ti = timg(c['stamp'], font('Black', fs), NAVY, 2000, lh=1.05)
        if ti.width <= 780 or fs <= 60: break
        fs -= 4
    st.alpha_composite(ti, (450 - ti.width // 2, 210 - ti.height // 2))
    st = st.rotate(-6, expand=True, resample=Image.BICUBIC)
    if p > 0: put(im, st, W / 2, 760, scale=s, alpha=min(1, p * 2))
    put(im, timg(c['stamp_note'], font('SemiBold', 46), GREY, 880), W / 2, 1160, alpha=seg(t, .9, 1.3))
    footer(im, c, False); return im

def t_team(t, c):
    im, d = q_bg()
    put(im, timg(c['team_title'], font('ExtraBold', 58), NAVY, 920), W / 2, 450, alpha=seg(t, 0, .4))
    for i, (name, role, lg) in enumerate(c['team']):
        q = eo(seg(t, .3 + i * .4, .8 + i * .4)); y = 680 + i * 400; dy = 40 * (1 - q)
        d.rounded_rectangle((90, y + dy, W - 90, y + 330 + dy), 30, fill=WHITE, outline=GOLD, width=4)
        if q > 0:
            put(im, logo(lg, 180), 220, y + 165 + dy, alpha=q)
            ni = timg(name, font('ExtraBold', 52), NAVY, 600, align='left'); ri = timg(role, font('SemiBold', 38), GOLD, 600, align='left')
            y0 = y + 165 - (ni.height + 10 + ri.height) / 2 + dy
            put(im, ni, 350, y0, 'tl', alpha=q); put(im, ri, 350, y0 + ni.height + 10, 'tl', alpha=q)
    footer(im, c, False); return im

SOLUTION_COUNT = [(c_open, 4.6, 'open'), (c_rule, 3.4, 'rule'), (c_steps, 8.4, 'steps'), (c_stamp, 3.0, 'stamp'),
                  (t_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

mv.MODELS.update({'ALERTE_BIG': ALERTE_BIG, 'SOLUTION_COUNT': SOLUTION_COUNT})

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for c in cfg:
            for fn, dur, k in mv.MODELS[c['model']]:
                fn(dur * .95, c).convert('RGB').save(c['out'][:-4] + f'_{k}.png')
                if k == 'open': fn(0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
                if k == 'steps':
                    for j, tt in enumerate((1.5, 4.0)): fn(tt, c).convert('RGB').save(c['out'][:-4] + f'_steps{j}.png')
        sys.exit()
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if only and only not in c['out']: continue
        mv.build(c); print('ok', c['out'], flush=True)
