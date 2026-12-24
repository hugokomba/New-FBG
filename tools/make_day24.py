"""Runner of 24/12/2026 (rotation VARIER LES VIDEOS).
  ALERTE_SPLIT (new) : news, opening (f) before / after split screen: top half 'DRAFT' (grey chip, the national draft law),
                       bottom half 'IN FORCE' (red chip, what already applies), a red divider that draws itself; then three
                       fact rows sliding in from alternating sides with red bullets; a gold stamp screen ('NOT YET A LAW');
                       three numbered rows that tick (l_docs); CTA with keyword. Background: navy with a discreet grid.
  SOLUTION_ASK (new) : promo, opening (a) direct question in big navy type from frame 1, a drawn phone whose chat bubbles pop
                       one by one ('Price OK...', 'Deal.'), a red 'No contract' tag; law card (m_law), giant figure card with
                       a gold ring; checklist in one white card with square boxes (m_check); team cards; gold CTA band.
                       Background: ivory with faint corner discs.
  Investor configs (key 'scenes') are rendered with make_invest.build (map_open (h), myth_open (g)).
Usage: python3 make_day24.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese)
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, RED, GREY, LGREY, LINE, WHITE, GREEN, font, seg, eo, back, timg, put,
                         footer, sub, check, _D, m_bg, m_law, m_check, l_excl, l_docs, a_cta, s_cta)
from make_daily import q_team

# ---------------- ALERTE_SPLIT ----------------
def g_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.line((x, 0, x, H), fill=(16, 38, 68), width=1)
    for y in range(0, H, 120): d.line((0, y, W, y), fill=(16, 38, 68), width=1)
    return im, d

def chip(d, x, y, text, bg, fg, size=38):
    f = font('Black', size); w = _D.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + w + 56, y + size + 30), (size + 30) // 2, fill=bg)
    d.text((x + 28, y + 12), text, font=f, fill=fg)

def sp_open(t, c):
    im, d = g_bg(); SPL = 930
    put(im, timg(c['kicker'], font('Bold', 36), GOLD, 960), W / 2, 120)
    d.rectangle((0, 180, W, SPL), fill=(20, 42, 74))
    chip(d, 90, 230, c['top_chip'], (120, 128, 140), WHITE)
    ti = timg(c['top'], font('Black', 82), WHITE, 900, align='left', lh=1.1)
    put(im, ti, 90, 330, 'tl')
    put(im, timg(c['top_note'], font('SemiBold', 42), LGREY, 900, align='left'), 90, 360 + ti.height, 'tl', alpha=seg(t, .3, .7))
    w = W * eo(seg(t, .6, 1.2)); d.rectangle((0, SPL - 5, w, SPL + 5), fill=RED)
    p = eo(seg(t, 1.0, 1.6)); dx = 120 * (1 - p)
    if p > 0:
        chip(d, 90 + dx, SPL + 70, c['bot_chip'], RED, WHITE)
        tb = timg(c['bot'], font('Black', 82), WHITE, 900, align='left', lh=1.1)
        put(im, tb, 90 + dx, SPL + 170, 'tl', alpha=p)
        put(im, timg(c['bot_note'], font('SemiBold', 42), GOLD, 900, align='left'), 90, SPL + 200 + tb.height, 'tl', alpha=seg(t, 1.7, 2.1))
    sub(im, c, 'open', t - 2.0); footer(im, c, True); return im

def sp_facts(t, c):
    im, d = g_bg()
    put(im, timg(c['fx_kicker'], font('Bold', 40), GOLD, 900), W / 2, 300, alpha=seg(t, 0, .3))
    put(im, timg(c['fx_title'], font('Black', 76), WHITE, 920), W / 2, 410, alpha=seg(t, .1, .4))
    for i, txt in enumerate(c['facts']):
        p = eo(seg(t, .5 + i * .6, 1.0 + i * .6)); y = 600 + i * 270; dx = (-1 if i % 2 == 0 else 1) * 260 * (1 - p)
        if p <= 0: continue
        d.rounded_rectangle((90 + dx, y, W - 90 + dx, y + 220), 26, fill=NAVY2, outline=(52, 72, 102), width=2)
        d.ellipse((140 + dx, y + 92, 176 + dx, y + 128), fill=RED)
        ti = timg(txt, font('ExtraBold', 54), WHITE, 760, align='left')
        put(im, ti, 220 + dx, y + 110 - ti.height / 2, 'tl', alpha=p)
    put(im, timg(c['fx_src'], font('Medium', 32), LGREY, 900), W / 2, 1480, alpha=seg(t, 2.2, 2.6))
    sub(im, c, 'facts', t); footer(im, c, True); return im

ALERTE_SPLIT = [(sp_open, 5.0, 'open'), (sp_facts, 4.6, 'facts'), (l_excl, 3.0, 'excl'), (l_docs, 6.0, 'docs'), (a_cta, 4.4, 'cta')]

# ---------------- SOLUTION_ASK ----------------
def bubble(im, d, x, y, text, mine, p):
    if p <= 0: return 0
    ti = timg(text, font('SemiBold', 44), NAVY if not mine else WHITE, 520, align='left')
    w, h = ti.width + 60, ti.height + 40; s = back(p) if p < 1 else 1
    x0 = x if not mine else x - w
    lay = Image.new('RGBA', (int(w) + 4, int(h) + 4), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((0, 0, w, h), 28, fill=(232, 236, 242) if not mine else (30, 132, 73))
    lay.alpha_composite(ti, (30, 20))
    put(im, lay, x0 + w / 2, y + h / 2, scale=s)
    return h

def ask_open(t, c):
    im = m_bg(); d = ImageDraw.Draw(im)
    ti = timg(c['q'], font('Black', 96), NAVY, 900, align='left', lh=1.08)
    put(im, ti, 90, 190, 'tl')                                                    # frame 1: the question
    d.rectangle((90, 210 + ti.height, 90 + 240 * eo(seg(t, .2, .7)), 222 + ti.height), fill=GOLD)
    # phone
    p = eo(seg(t, .2, .8)); px0, py0 = 230, 700 + 80 * (1 - p); pw, ph = 620, 760
    d.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), 60, fill=NAVY)
    d.rounded_rectangle((px0 + 24, py0 + 70, px0 + pw - 24, py0 + ph - 60), 36, fill=WHITE)
    d.rounded_rectangle((px0 + pw / 2 - 60, py0 + 28, px0 + pw / 2 + 60, py0 + 44), 8, fill=(40, 60, 90))
    y = py0 + 110
    for i, (txt, mine) in enumerate(c['chat']):
        h = bubble(im, d, px0 + 54 if not mine else px0 + pw - 54, y, txt, mine, seg(t, .9 + i * .6, 1.3 + i * .6))
        y += (h or 100) + 30
    q = seg(t, 2.8, 3.2)
    if q > 0:
        f = font('Black', 58); tw = _D.textlength(c['tag'], font=f)
        lay = Image.new('RGBA', (int(tw + 80), 110), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((4, 4, lay.width - 4, 106), 20, fill=RED); ld.text((40, 18), c['tag'], font=f, fill=WHITE)
        lay = lay.rotate(5, expand=True, resample=Image.BICUBIC)
        put(im, lay, W / 2 + 120, py0 + ph - 120, scale=1.4 - .4 * eo(q), alpha=q)
    put(im, timg(c['q_sub'], font('ExtraBold', 54), GOLD, 940), W / 2, 1580, alpha=seg(t, 3.3, 3.7))
    footer(im, c, False); return im

def ask_fig(t, c):
    im = m_bg(); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .9)); cy = 760; r = 330
    d.ellipse((W / 2 - r, cy - r, W / 2 + r, cy + r), outline=LINE, width=8)
    d.arc((W / 2 - r, cy - r, W / 2 + r, cy + r), -90, -90 + 300 * p, fill=GOLD, width=14)
    put(im, timg(c['fig_big'], font('Black', c.get('fig_size', 150)), NAVY, 600), W / 2, cy - 30, scale=1.15 - .15 * p)
    put(im, timg(c['fig_label'], font('ExtraBold', 48), GOLD, 520), W / 2, cy + 120, alpha=seg(t, .5, .9))
    put(im, timg(c['fig_note'], font('ExtraBold', 56), NAVY, 900), W / 2, 1240, alpha=seg(t, .9, 1.3))
    put(im, timg(c['fig_src'], font('Medium', 34), GREY, 900), W / 2, 1420, alpha=seg(t, 1.3, 1.7))
    footer(im, c, False); return im

SOLUTION_ASK = [(ask_open, 4.6, 'open'), (m_law, 3.0, 'law'), (ask_fig, 3.0, 'fig'), (m_check, 9.0, 'steps'),
                (q_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]
mv.MODELS.update({'ALERTE_SPLIT': ALERTE_SPLIT, 'SOLUTION_ASK': SOLUTION_ASK})

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    inv = 'scenes' in cfg[0]
    if inv: import make_invest as mi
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
