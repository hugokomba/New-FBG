"""Constructions added 14/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_Q     : opening (a) direct question, centred, with an equation of pills (PERMIT -> PARENT = DECREE) and a red
                 date stamp from frame 1; council screen with three numbered dots lighting up; one decision per screen
                 under a 1|2|3 tab bar (active tab red, text slides up); 'still open' screen; CTA with keyword.
  SOLUTION_LAW : opening (c) highlighted law summary on a white document (gold highlighter), pain line above;
                 two-column comparison with a '≠' that pops; checklist on a drawn clipboard (boxes tick one by one);
                 team cards with logos; gold CTA band.
Chinese renders: VIDEO_LANG=ZH python3 make_day14.py cfg_zh.json
Usage: python3 make_day14.py config.json [frames|<name filter>]
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, GREEN, RED, GREY, LGREY, LINE, WHITE,
                         font, seg, eo, back, timg, put, footer, sub, check, a_cta, s_cta)
from make_daily import q_team
from make_day13 import t_team

PANEL = (18, 40, 70); EDGE = (44, 66, 100)

# ======================= ALERTE · opening (a) question =======================
def g_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for i in range(6):                                   # discreet concentric squares, bottom right
        r = 160 + i * 110; d.rectangle((W - r, H - 260 - r, W + r, H - 260 + r), outline=(17, 39, 68), width=3)
    return im, d

def kick(im, c, y=150):
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 940), W / 2, y)

def pill(im, d, cx, cy, text, bg, fg, p, size=50):
    ti = timg(text, font('Black', size), fg, 900)
    w, h = ti.width + 70, ti.height + 34
    s = back(p) if p < 1 else 1
    if p <= 0: return w
    lay = Image.new('RGBA', (int(w) + 4, int(h) + 4), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((0, 0, w, h), h // 2, fill=bg); lay.alpha_composite(ti, (35, 17))
    put(im, lay, cx, cy, scale=s, alpha=min(1, p * 1.5)); return w

def g_open(t, c):
    im, d = g_bg(); kick(im, c)
    z = 1.06 - .06 * eo(seg(t, 0, .8))
    fs = 94
    while timg(c['q'], font('Black', fs), WHITE, 940, lh=1.1).height > 470 and fs > 64: fs -= 4
    put(im, timg(c['q'], font('Black', fs), WHITE, 940, lh=1.1), W / 2, 500, scale=z)          # frame 1
    y = 860; xs = c['eq']
    for i, (txt, kind) in enumerate(xs):
        p = seg(t, .3 + i * .35, .7 + i * .35) if i else 1.
        col = {'w': (WHITE, NAVY), 'g': (GOLD, NAVY), 'r': (RED, WHITE), 'o': (NAVY, GOLD)}[kind]
        if kind == 'o':
            put(im, timg(txt, font('Black', 70), GOLD, 200), W / 2, y + i * 105, alpha=p)
        else:
            pill(im, d, W / 2, y + i * 105, txt, col[0], col[1], p)
    st = timg(c['date'], font('Black', 70), RED, 700)
    p = eo(seg(t, 1.8, 2.3))
    if p > 0:
        lay = Image.new('RGBA', (st.width + 60, st.height + 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((3, 3, st.width + 56, st.height + 36), 16, outline=RED, width=6); lay.alpha_composite(st, (30, 18))
        lay = lay.rotate(-5, expand=True, resample=Image.BICUBIC)
        put(im, lay, W / 2, 1470, scale=1.5 - .5 * p, alpha=p)
    sub(im, c, 'open', t - .3); footer(im, c, True); return im

def g_council(t, c):
    im, d = g_bg(); kick(im, c)
    put(im, timg(c['council_kicker'], font('Bold', 44), LGREY, 900), W / 2, 380, alpha=seg(t, 0, .3))
    q = eo(seg(t, .1, .6))
    put(im, timg(c['council_date'], font('Black', 150), RED, 1000), W / 2, 540, scale=1.2 - .2 * q, alpha=q)
    put(im, timg(c['council_line'], font('ExtraBold', 66), WHITE, 920, lh=1.12), W / 2, 790, alpha=seg(t, .6, 1.0))
    for i in range(3):
        cx = W / 2 + (i - 1) * 230; cy = 1080; p = seg(t, 1.0 + i * .35, 1.3 + i * .35)
        d.ellipse((cx - 80, cy - 80, cx + 80, cy + 80), outline=EDGE, width=6)
        if p > 0:
            r = 80 * (back(p) if p < 1 else 1); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD)
            put(im, timg(str(i + 1), font('Black', 80), NAVY, 120), cx, cy - 4, alpha=p)
    put(im, timg(c['src'], font('Medium', 30), LGREY, 900), W / 2, 1300, alpha=seg(t, 1.8, 2.2))
    sub(im, c, 'council', t); footer(im, c, True); return im

def g_dec(k):
    def f(t, c):
        im, d = g_bg(); kick(im, c)
        x0, x1, y = 90, W - 90, 280; tw = (x1 - x0) / 3
        for i in range(3):
            act = i == k; done = i < k
            d.rounded_rectangle((x0 + i * tw + 8, y, x0 + (i + 1) * tw - 8, y + 90), 20,
                                fill=RED if act else (PANEL if not done else (30, 60, 96)), outline=EDGE, width=2)
            put(im, timg(str(i + 1), font('Black', 52), WHITE if act or done else LGREY, 100), x0 + (i + .5) * tw, y + 44)
        dec = c['decisions'][k]; p = eo(seg(t, 0, .5)); dy = 80 * (1 - p)
        put(im, timg(str(k + 1), font('Black', 420), (24, 48, 84), 400), W - 230, 760)
        ti = timg(dec[0], font('Black', 80), WHITE, 900, align='left', lh=1.08)
        put(im, ti, 100, 470 + dy, 'tl', alpha=p); yy = 500 + ti.height + 30
        d.rectangle((100, yy + dy, 100 + 200 * eo(seg(t, .3, .8)), yy + 10 + dy), fill=RED); yy += 50
        di = timg(dec[1], font('SemiBold', 48), (215, 222, 235), 880, align='left', lh=1.2)
        put(im, di, 100, yy + dy, 'tl', alpha=seg(t, .4, .9)); yy += di.height + 50
        q = eo(seg(t, 1.2, 1.7))
        if q > 0:
            ci = timg(dec[2], font('ExtraBold', 50), NAVY, 800, align='left', lh=1.15)
            d.rounded_rectangle((90, yy + 40 * (1 - q), W - 90, yy + ci.height + 150 + 40 * (1 - q)), 26, fill=GOLD)
            put(im, timg(c['check_chip'], font('Black', 34), NAVY, 600, align='left'), 140, yy + 30 + 40 * (1 - q), 'tl', alpha=q)
            put(im, ci, 140, yy + 90 + 40 * (1 - q), 'tl', alpha=q)
        sub(im, c, 'dec%d' % (k + 1), t); footer(im, c, True); return im
    return f

def g_open_q(t, c):
    im, d = g_bg(); kick(im, c)
    put(im, timg(c['still_kicker'], font('Black', 90), GOLD, 940), W / 2, 520, alpha=seg(t, 0, .3), scale=1.1 - .1 * eo(seg(t, 0, .5)))
    for i, txt in enumerate(c['still']):
        p = eo(seg(t, .4 + i * .5, .9 + i * .5)); y = 720 + i * 260
        if p <= 0: continue
        d.rounded_rectangle((90, y, W - 90, y + 210), 24, outline=GOLD, width=4)
        put(im, timg('?', font('Black', 90), GOLD, 100), 170, y + 105, alpha=p)
        put(im, timg(txt, font('ExtraBold', 50), WHITE, 720, align='left'), 250 + 40 * (1 - p), y + 105 - timg(txt, font('ExtraBold', 50), WHITE, 720, align='left').height / 2, 'tl', alpha=p)
    sub(im, c, 'still', t); footer(im, c, True); return im

ALERTE_Q = [(g_open, 4.2, 'open'), (g_council, 3.2, 'council'), (g_dec(0), 3.2, 'dec1'), (g_dec(1), 3.2, 'dec2'),
            (g_dec(2), 3.2, 'dec3'), (g_open_q, 2.8, 'still'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (c) highlighted law summary =======================
def l_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for y in range(240, H - 220, 56): d.line((70, y, 90, y), fill=LINE, width=3)          # discreet margin ticks
    return im, d

def l_open(t, c):
    im, d = l_bg()
    put(im, timg(c['pain'], font('Black', 82), NAVY, 920, lh=1.1), W / 2, 330)              # frame 1
    x0, y0, x1 = 110, 640, W - 110
    hd = timg(c['doc_head'], font('Bold', 34), GREY, x1 - x0 - 120, align='left')
    body = [(timg(tx, font('SemiBold', 50), NAVY, x1 - x0 - 120, align='left'), hl) for tx, hl in c['doc_lines']]
    y1 = y0 + 90 + hd.height + sum(b.height + 24 for b, _ in body) + 30
    d.rounded_rectangle((x0 + 10, y0 + 14, x1 + 10, y1 + 14), 20, fill=LINE)
    d.rounded_rectangle((x0, y0, x1, y1), 20, fill=WHITE, outline=LINE, width=2)
    d.rectangle((x0, y0, x1, y0 + 14), fill=NAVY)
    put(im, hd, x0 + 60, y0 + 50, 'tl')
    y = y0 + 80 + hd.height; k = 0
    for b, hl in body:
        if hl:
            q = eo(seg(t, .5 + k * .55, 1.1 + k * .55)); k += 1
            if q > 0:
                im.alpha_composite(Image.new('RGBA', (int((b.width + 20) * q) + 1, b.height), GOLD + (95,)), (int(x0 + 50), int(y)))
        put(im, b, x0 + 60, y, 'tl'); y += b.height + 24
    p = eo(seg(t, 2.4, 2.9))
    put(im, timg(c['wrong'], font('Black', 74), RED, 900), W / 2, y1 + 140, alpha=p, scale=1.2 - .2 * p)
    put(im, timg(c['src'], font('Medium', 30), GREY, 920), W / 2, 1560, alpha=seg(t, 2.6, 3.0))
    footer(im, c, False); return im

def l_compare(t, c):
    im, d = l_bg()
    put(im, timg(c['cmp_title'], font('Black', 70), NAVY, 920), W / 2, 330, alpha=seg(t, 0, .3))
    for i, (head, txt) in enumerate(c['cmp']):
        p = eo(seg(t, .2 + i * .4, .7 + i * .4)); x = 90 if i == 0 else W / 2 + 40; dx = (-80 if i == 0 else 80) * (1 - p)
        if p <= 0: continue
        d.rounded_rectangle((x + dx, 520, x + dx + W / 2 - 130, 1180), 28, fill=WHITE, outline=GOLD if i else NAVY, width=5)
        put(im, timg(head, font('Black', 58), NAVY, W / 2 - 260), x + dx + (W / 2 - 130) / 2, 640, alpha=p)
        put(im, timg(txt, font('SemiBold', 42), GREY, W / 2 - 270), x + dx + (W / 2 - 130) / 2, 880, alpha=p)
    q = seg(t, 1.1, 1.5)
    if q > 0:
        r = 36 * (back(q) if q < 1 else 1); d.ellipse((W / 2 - r, 850 - r, W / 2 + r, 850 + r), fill=NAVY)
        put(im, timg('≠', font('Black', 50), GOLD, 120), W / 2, 847, alpha=q)
    put(im, timg(c['cmp_note'], font('ExtraBold', 50), NAVY, 900), W / 2, 1380, alpha=seg(t, 1.6, 2.0))
    footer(im, c, False); return im

def l_clip(t, c):
    im, d = l_bg()
    put(im, timg(c['steps_title'], font('Black', 72), NAVY, 920), W / 2, 260, alpha=seg(t, 0, .3))
    x0, y0, x1, y1 = 120, 400, W - 120, 1560
    d.rounded_rectangle((x0 - 20, y0 - 20, x1 + 20, y1 + 20), 30, fill=(176, 134, 74))              # board
    d.rounded_rectangle((x0, y0 + 30, x1, y1), 14, fill=WHITE)                                         # sheet
    d.rounded_rectangle((W / 2 - 150, y0 - 50, W / 2 + 150, y0 + 60), 22, fill=(150, 156, 166))       # clip
    d.ellipse((W / 2 - 24, y0 - 34, W / 2 + 24, y0 + 14), fill=(110, 116, 128))
    per = 2.6
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .3 + i * per; y = y0 + 150 + i * 360
        p = eo(seg(t, t0, t0 + .4))
        d.rounded_rectangle((x0 + 50, y, x0 + 150, y + 100), 14, outline=NAVY if p > 0 else LINE, width=6)
        ok = seg(t, t0 + 1.2, t0 + 1.6)
        if ok > 0: check(d, x0 + 100, y + 50, 46, ok)
        if p > 0:
            put(im, timg(c['tab'] + ' %d' % (i + 1), font('Bold', 30), GOLD, 500, align='left'), x0 + 190 + 40 * (1 - p), y - 6, 'tl', alpha=p)
            ti = timg(tt, font('Black', 54), NAVY, 620, align='left')
            put(im, ti, x0 + 190 + 40 * (1 - p), y + 34, 'tl', alpha=p)
            put(im, timg(ss, font('Medium', 38), GREY, 620, align='left'), x0 + 190, y + 50 + ti.height, 'tl', alpha=seg(t, t0 + .4, t0 + .8))
        if i < 2: d.line((x0 + 50, y + 300, x1 - 50, y + 300), fill=LINE, width=2)
    footer(im, c, False); return im

SOLUTION_LAW = [(l_open, 4.6, 'open'), (l_compare, 3.2, 'compare'), (l_clip, 8.4, 'steps'), (t_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

mv.MODELS.update({'ALERTE_Q': ALERTE_Q, 'SOLUTION_LAW': SOLUTION_LAW})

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
