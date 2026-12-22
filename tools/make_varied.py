"""Varied openings (Hugo, 05/12/2026 22:39: 'les videos ont toutes le meme debut').
Constructions (ALERTE, SOLUTION, PREUVE, INVESTOR), every frame drawn with PIL, piped to ffmpeg, then Hugo's music track.
  ALERTE  'bignum' : opening (b) big animated numbers, full-screen typography, count-up + zoom.
  SOLUTION 'map'   : opening (h) map/route drawn in simple shapes, left-aligned text, line drawing,
                     checklist shaped as a vertical timeline (frise) with numbered nodes.
Usage: python3 make_varied.py config.json   (list of configs, see example_varied_*.json)
Text wraps only on normal spaces: non-breaking spaces (U+00A0) keep '15 min' together.
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = '/usr/share/fonts/opentype/inter/'
IVORY = (247, 244, 236); NAVY = (11, 31, 58); GOLD = (201, 162, 39); GREEN = (30, 132, 73)
RED = (200, 38, 38); GREY = (120, 128, 140); LGREY = (150, 160, 180); LINE = (225, 219, 204); WHITE = (255, 255, 255)
RIVER = (206, 214, 226); NAVY2 = (22, 46, 80)

# Chinese (WeChat) renders, Hugo 13/12/2026 21:02: VIDEO_LANG=ZH python3 make_xxx.py config_zh.json
# -> every font becomes Noto Sans CJK SC (same weight family) and text wraps character by character.
ZH = os.environ.get('VIDEO_LANG', '').upper() == 'ZH'
FCJK = '/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc'
_CJK_W = {'Thin': 'Light', 'ExtraLight': 'Light', 'Light': 'Light', 'Regular': 'Regular', 'Medium': 'Medium',
          'SemiBold': 'Medium', 'Bold': 'Bold', 'ExtraBold': 'Bold', 'Black': 'Black'}

_fc = {}
def font(w, s):
    if (w, s) not in _fc:
        if ZH: _fc[(w, s)] = ImageFont.truetype(FCJK.format(_CJK_W.get(w, 'Regular')), int(s * .92), index=2)  # index 2 = SC
        else: _fc[(w, s)] = ImageFont.truetype(FD + f'Inter-{w}.otf', s)
    return _fc[(w, s)]

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo(x): return 1 - (1 - x) ** 3
def back(x, s=1.7):
    x -= 1; return x * x * ((s + 1) * x + s) + 1
_D = ImageDraw.Draw(Image.new('L', (1, 1)))

_NO_START = set('，。、；：？！）》」』%,.;:?!)')
def _zh_tokens(para):
    """Chinese has no spaces: break between characters, keep Latin words and numbers whole,
    never start a line with closing punctuation."""
    import re
    toks = re.findall(r'[A-Za-z0-9][A-Za-z0-9/.\-+%]*|\s+|.', para)
    out = []
    for tk in toks:
        if out and tk in _NO_START: out[-1] += tk
        else: out.append(tk)
    return out

def wrap(text, f, maxw):
    if ZH:
        out = []
        for para in text.split('\n'):
            cur = ''
            for tk in _zh_tokens(para):
                if cur and _D.textlength(cur + tk, font=f) > maxw:
                    out.append(cur.rstrip()); cur = tk.lstrip()
                else: cur += tk
            out.append(cur)
        return out
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split(' '):
            t = (cur + ' ' + w) if cur else w
            if _D.textlength(t, font=f) <= maxw: cur = t
            else:
                if cur: out.append(cur)
                cur = w
        out.append(cur)
    return out

_tc = {}
def timg(text, f, color, maxw=920, align='center', lh=1.18):
    k = (text, id(f), color, maxw, align, lh)
    if k in _tc: return _tc[k]
    lines = wrap(text, f, maxw)
    wm = int(max(_D.textlength(l, font=f) for l in lines)) + 10
    st = int(f.size * lh)
    im = Image.new('RGBA', (wm, st * len(lines) + int(f.size * .3)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (wm - _D.textlength(l, font=f)) / 2 if align == 'center' else 0
        d.text((x, i * st), l, font=f, fill=color)
    _tc[k] = im; return im

def put(base, im, x, y, anchor='c', scale=1., alpha=1.):
    if alpha <= 0.01 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    if anchor == 'c': x, y = x - im.width / 2, y - im.height / 2
    base.alpha_composite(im, (int(x), int(y)))

def footer(im, c, dark):
    d = ImageDraw.Draw(im); ff = font('Medium', 28); col = LGREY if dark else GREY
    d.line((90, H - 175, W - 90, H - 175), fill=(40, 60, 90) if dark else LINE, width=2)
    for i, t in enumerate(['Smart Lawyer · First Business Group', c['disclaimer']]):
        d.text(((W - d.textlength(t, font=ff)) / 2, H - 150 + i * 44), t, font=ff, fill=col)

def sub(im, c, key, t):
    """small grey FR translation under the screen (EN news version only)"""
    s = c.get('subs', {}).get(key)
    if s: put(im, timg(s, font('Medium', 34), (160, 170, 188), 900), W / 2, 1640, alpha=seg(t, .3, .7))

def check(d, cx, cy, r, p, col=GREEN):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    if p <= 0: return
    a, b, e = (cx - r * .45, cy + r * .02), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)
    if p < .5:
        q = p / .5; d.line((a, (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)), fill=WHITE, width=int(r * .2))
    else:
        q = (p - .5) / .5; d.line((a, b, (b[0] + (e[0] - b[0]) * q, b[1] + (e[1] - b[1]) * q)), fill=WHITE, width=int(r * .2), joint='curve')

def ordinal(n, lang):
    if lang == 'FR': return 'e'
    return 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')

# ======================= ALERTE · opening (b) big numbers =======================
def a_open(t, c):
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    # discreet diagonal pattern
    for x in range(-H, W, 90): d.line((x, 0, x + H, H), fill=NAVY2, width=2)
    put(im, timg(c['open_kicker'], font('Bold', 36), GOLD, 960), W / 2, 210)
    for i, (num, of, label, col, t0) in enumerate([(c['n1'], c['n1_of'], c['n1_label'], GOLD, 0.), (c['n2'], c['n2_of'], c['n2_label'], RED, 1.1)]):
        cy = 640 + i * 620
        if t < t0: continue
        p = eo(seg(t, t0, t0 + 1.1)); v = max(1, int(round(num * p)))
        z = 1.35 - .35 * eo(seg(t, t0, t0 + .5))
        put(im, timg(label, font('Bold', 44), WHITE, 960), W / 2, cy - 250)
        big = timg(str(v), font('Black', 330), col, 1000)
        sfx = timg(ordinal(num, c['lang']), font('Black', 120), col, 400)
        tot = big.width + sfx.width * seg(t, t0 + 1.05, t0 + 1.25)
        x0 = W / 2 - tot / 2
        put(im, big, x0 + big.width / 2, cy, scale=z)
        put(im, sfx, x0 + big.width + sfx.width / 2 - 10, cy - 80, alpha=seg(t, t0 + 1.05, t0 + 1.25))
        put(im, timg(of, font('SemiBold', 54), LGREY, 900), W / 2, cy + 210, alpha=seg(t, t0 + .9, t0 + 1.3))
        # gauge
        gw = 700; gx = (W - gw) / 2; gy = cy + 270
        d.rounded_rectangle((gx, gy, gx + gw, gy + 18), 9, fill=(40, 60, 90))
        fill = (1 - (num - 1) / c['n%d_den' % (i + 1)]) * eo(seg(t, t0 + .2, t0 + 1.3))
        if fill > 0: d.rounded_rectangle((gx, gy, gx + max(18, gw * fill), gy + 18), 9, fill=col)
    sub(im, c, 'open', t - 2.2); footer(im, c, True); return im

def a_legal(t, c):
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((90, 560, 104, 1180), fill=RED)
    y = 560
    for i, (txt, col, wt, sz) in enumerate([(c['legal1'], WHITE, 'ExtraBold', 96), (c['legal2'], RED, 'Black', 120)]):
        p = eo(seg(t, .15 + i * .7, .65 + i * .7))
        im_t = timg(txt, font(wt, sz), col, 860, align='left')
        put(im, im_t, 150 - 120 * (1 - p), y, anchor='tl', alpha=p)
        y += im_t.height + 50
    sub(im, c, 'legal', t); footer(im, c, True); return im

def a_source(t, c):
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .4)); off = 60 * (1 - p)
    full = timg(c['src_title'], font('ExtraBold', 76), WHITE, 800, align='left')
    line = timg(c['src_line'], font('Medium', 42), LGREY, 800, align='left')
    top = 560; ly = top + 150 + full.height + 30; bot = ly + line.height + 60
    d.rounded_rectangle((90, top + off, W - 90, bot + off), 30, fill=NAVY2, outline=GOLD, width=3)
    put(im, timg(c['src_kicker'], font('Bold', 36), GOLD, 860, align='left'), 150, top + 60 + off, 'tl', alpha=p)
    s = c['src_title']; n = int(len(s) * seg(t, .3, 1.3))
    if n: put(im, timg(s[:n], font('ExtraBold', 76), WHITE, 800, align='left'), 150, top + 140, 'tl')
    put(im, line, 150, ly, 'tl', alpha=seg(t, 1.3, 1.7))
    sub(im, c, 'source', t); footer(im, c, True); return im

def arrow(d, cx, cy, up, col, s, p):
    if p <= 0: return
    L = 170 * p; y0 = cy + (L / 2 if up else -L / 2); y1 = cy - (L / 2 if up else -L / 2)
    d.line((cx, y0, cx, y1), fill=col, width=int(26 * s))
    h = 46 * s; dy = -h if up else h
    d.polygon([(cx - h, y1 - dy * .1), (cx + h, y1 - dy * .1), (cx, y1 + dy)], fill=col)

def a_overall(t, c):
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    put(im, timg(c['ov_kicker'], font('Bold', 40), GOLD, 900), W / 2, 380, alpha=seg(t, 0, .3))
    put(im, timg(c['ov_big'], font('Black', 150), WHITE, 960), W / 2, 560, scale=back(seg(t, 0, .45)) if t < .45 else 1)
    for i, (txt, up, col) in enumerate([(c['ov_up'], True, GREEN), (c['ov_down'], False, RED)]):
        p = eo(seg(t, .7 + i * .6, 1.2 + i * .6)); y = 920 + i * 330
        arrow(d, 230, y, up, col, 1, p)
        put(im, timg(txt, font('Bold', 56), WHITE, 640, align='left'), 360, y - 40, 'tl', alpha=p)
    sub(im, c, 'overall', t); footer(im, c, True); return im

def a_date(t, c):
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    p = seg(t, 0, .35)
    d.rectangle((0, 520, W * eo(p), 760), fill=RED)
    put(im, timg(c['date_big'], font('Black', 150), WHITE, 1000), W / 2, 640, alpha=seg(t, .2, .4), scale=1.2 - .2 * eo(seg(t, .2, .6)))
    put(im, timg(c['date_text'], font('ExtraBold', 70), WHITE, 900), W / 2, 960, alpha=seg(t, .6, 1.0))
    put(im, timg(c['date_note'], font('Medium', 42), LGREY, 900), W / 2, 1200, alpha=seg(t, 1.1, 1.5))
    sub(im, c, 'date', t); footer(im, c, True); return im

def a_map(t, c):
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    put(im, timg(c['map_title'], font('ExtraBold', 74), WHITE, 920), W / 2, 420, alpha=seg(t, 0, .35))
    for i, lab in enumerate(c['map_items']):
        r, col = divmod(i, 2); x = 110 + col * 440; y = 640 + r * 330
        p = seg(t, .4 + i * .35, .75 + i * .35)
        if p <= 0: continue
        s = .8 + .2 * back(p) if p < 1 else 1
        cw, ch = 420 * s, 290 * s; cx, cy = x + 210, y + 145
        d.rounded_rectangle((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), 26, fill=NAVY2, outline=GOLD, width=3)
        check(d, cx, cy - 50 * s, 40 * s, seg(t, .7 + i * .35, 1.0 + i * .35))
        put(im, timg(lab, font('Bold', int(44 * s)), WHITE, 380), cx, cy + 55 * s)
    sub(im, c, 'map', t); footer(im, c, True); return im

def a_cta(t, c):
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    p = seg(t, 0, .35)
    put(im, timg(c['cta_pre'], font('Bold', 52), LGREY, 900), W / 2, 470, alpha=p)
    put(im, timg(c['cta_kw'], font('Black', 200), WHITE, 1000), W / 2, 680, scale=back(p) if p < 1 else 1 + .03 * math.sin(t * 6))
    d.rectangle((W / 2 - 300 * eo(seg(t, .3, .7)), 820, W / 2 + 300 * eo(seg(t, .3, .7)), 836), fill=RED)
    put(im, timg(c['cta_line'], font('ExtraBold', 64), WHITE, 940), W / 2, 1000, alpha=seg(t, .6, .9))
    put(im, timg('smartlawyer.cd · fbgroup.cd', font('Bold', 54), GOLD, 960), W / 2, 1180, alpha=seg(t, .9, 1.2))
    sub(im, c, 'cta', t); footer(im, c, True); return im

ALERTE = [(a_open, 4.4, 'open'), (a_legal, 3.0, 'legal'), (a_source, 3.0, 'source'), (a_overall, 3.6, 'overall'),
          (a_date, 3.2, 'date'), (a_map, 4.2, 'map'), (a_cta, 4.2, 'cta')]

# ======================= SOLUTION · opening (h) map / route =======================
def s_bg(c):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); return im

RY = 1150
def river(d, p):
    pts = []
    for i in range(41):
        x = -40 + i * (W + 80) / 40
        pts.append((x, RY + 40 * math.sin(i / 40 * math.pi * 2.2 + .6)))
    up = [(x, y - 70) for x, y in pts]; dn = [(x, y + 70) for x, y in pts][::-1]
    d.polygon(up + dn, fill=RIVER)
    for k in range(3):
        y0 = RY - 10 + (k - 1) * 30
        for i in range(0, 40, 4):
            x = -40 + i * (W + 80) / 40 + (p * 120) % 108
            yy = y0 + 40 * math.sin((x + 40) / (W + 80) * math.pi * 2.2 + .6)
            d.line((x, yy, x + 40, yy), fill=(190, 199, 214), width=4)

def s_open(t, c):
    im = s_bg(c); d = ImageDraw.Draw(im)
    # hook, left-aligned, on screen from the first frame
    d.rectangle((90, 190, 102, 560), fill=GOLD)
    y = 190
    for i, (txt, col) in enumerate([(c['pain1'], NAVY), (c['pain2'], RED)]):
        p2 = 1. if i == 0 else eo(seg(t, 1.8, 2.3))
        ti = timg(txt, font('Black', 84), col, 880, align='left')
        put(im, ti, 140 + 80 * (1 - p2), y, 'tl', alpha=p2); y += ti.height + 6
    river(d, t)
    put(im, timg(c['river_label'], font('SemiBoldItalic', 30), (120, 132, 150), 600), W - 230, RY + 105)
    B = (300, RY - 250); K = (760, RY + 250)
    p = eo(seg(t, .4, 1.7)); n = 22
    for i in range(n):
        a, b = i / n, (i + .55) / n
        if a > p: break
        b = min(b, p)
        d.line((K[0] + (B[0] - K[0]) * a, K[1] + (B[1] - K[1]) * a, K[0] + (B[0] - K[0]) * b, K[1] + (B[1] - K[1]) * b), fill=GOLD, width=10)
    kp = 1.
    r = 46; d.ellipse((K[0] - r, K[1] - r, K[0] + r, K[1] + r), fill=GREEN)
    check(d, K[0], K[1], r, seg(t, 0, .3) if t > 0 else 1.)
    put(im, timg('Kinshasa', font('ExtraBold', 52), NAVY, 500), K[0], K[1] + 95)
    bp = seg(t, 1.7, 2.1)
    if bp > 0:
        r = 46 * (back(bp) if bp < 1 else 1); d.ellipse((B[0] - r, B[1] - r, B[0] + r, B[1] + r), fill=RED)
        q = r * .42; d.line((B[0] - q, B[1] - q, B[0] + q, B[1] + q), fill=WHITE, width=int(r * .22)); d.line((B[0] - q, B[1] + q, B[0] + q, B[1] - q), fill=WHITE, width=int(r * .22))
    put(im, timg('Brazzaville', font('ExtraBold', 52), NAVY, 500), B[0], B[1] - 95, alpha=max(.35, bp))
    footer(im, c, False); return im

def s_law(t, c):
    im = s_bg(c); d = ImageDraw.Draw(im)
    for i, (txt, col) in enumerate([(c['law1'], NAVY), (c['law2'], NAVY)]):
        s = c['law%d' % (i + 1)]; n = int(len(s) * seg(t, .1 + i * .9, .8 + i * .9))
        put(im, timg(s[:n] or ' ', font('Black', 100), col, 980), W / 2, 760 + i * 220, alpha=1 if n else 0)
    u = eo(seg(t, 1.7, 2.1)); ww = _D.textlength(c['law2'], font=font('Black', 100))
    if u > 0: d.rectangle((W / 2 - ww / 2, 1060, W / 2 - ww / 2 + ww * u, 1074), fill=GOLD)
    put(im, timg(c['law_note'], font('Medium', 42), GREY, 900), W / 2, 1220, alpha=seg(t, 2.0, 2.4))
    footer(im, c, False); return im

def s_steps(t, c):
    """checklist as a vertical timeline (frise) whose numbered nodes turn into green checks"""
    im = s_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['steps_title'], font('ExtraBold', 70), NAVY, 940), W / 2, 400, alpha=seg(t, 0, .4))
    X = 150; Y0 = 660; DY = 360; per = 2.6
    d.line((X, Y0, X, Y0 + 2 * DY), fill=LINE, width=10)
    prog = clamp((t - .5) / (per * 3)) * 2 * DY
    d.line((X, Y0, X, Y0 + min(prog, 2 * DY)), fill=GREEN, width=10)
    for i, (tt, ss) in enumerate(c['steps']):
        y = Y0 + i * DY; t0 = .3 + i * per
        a = eo(seg(t, t0, t0 + .5)); ck = seg(t, t0 + .9, t0 + 1.3)
        if ck > 0: check(d, X, y, 52, ck)
        else:
            d.ellipse((X - 52, y - 52, X + 52, y + 52), fill=IVORY, outline=GOLD, width=6)
            put(im, timg(str(i + 1), font('Black', 56), GOLD, 100), X, y)
        if a > 0:
            put(im, timg(tt, font('ExtraBold', 60), NAVY, 760, align='left'), 240 + 60 * (1 - a), y - 70, 'tl', alpha=a)
            put(im, timg(ss, font('Medium', 42), GREY, 760, align='left'), 240 + 60 * (1 - a), y + 10, 'tl', alpha=seg(t, t0 + .3, t0 + .8))
    footer(im, c, False); return im

def s_team(t, c):
    im = s_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['team_title'], font('ExtraBold', 60), NAVY, 940), W / 2, 520, alpha=seg(t, 0, .4))
    for i, (name, role) in enumerate(c['team']):
        p = eo(seg(t, .3 + i * .4, .8 + i * .4)); y = 760 + i * 380
        x0 = 140 - 300 * (1 - p) if i == 0 else 140 + 300 * (1 - p)
        d.rounded_rectangle((x0, y, x0 + 800, y + 240), 30, fill=WHITE, outline=GOLD, width=4)
        put(im, timg(name, font('ExtraBold', 64), NAVY, 720), x0 + 400, y + 90, alpha=p)
        put(im, timg(role, font('SemiBold', 44), GOLD, 720), x0 + 400, y + 170, alpha=p)
    pp = seg(t, 1.1, 1.4)
    if pp > 0:
        r = 44 * (back(pp) if pp < 1 else 1); d.ellipse((W / 2 - r, 1070 - r, W / 2 + r, 1070 + r), fill=NAVY)
        put(im, timg('+', font('Black', 70), WHITE, 100), W / 2, 1064)
    footer(im, c, False); return im

def s_cta(t, c):
    im = s_bg(c); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .5))
    d.rectangle((0, 420, W, 420 + 520 * p), fill=GOLD)
    put(im, timg(c['cta_pre'], font('Bold', 50), NAVY, 900), W / 2, 520, alpha=seg(t, .3, .6))
    q = seg(t, .4, .8)
    put(im, timg(c['cta_kw'], font('Black', 190), NAVY, 1000), W / 2, 720, scale=back(q) if q < 1 else 1 + .025 * math.sin(t * 5), alpha=q)
    put(im, timg(c['cta_line'], font('ExtraBold', 60), NAVY, 940), W / 2, 1080, alpha=seg(t, .8, 1.1))
    put(im, timg(c['cta_price'], font('Medium', 44), GREY, 940), W / 2, 1170, alpha=seg(t, 1.0, 1.3))
    put(im, timg('smartlawyer.cd · fbgroup.cd', font('Bold', 54), NAVY, 960), W / 2, 1320, alpha=seg(t, 1.2, 1.5))
    footer(im, c, False); return im

SOLUTION = [(s_open, 4.6, 'open'), (s_law, 3.0, 'law'), (s_steps, 8.6, 'steps'), (s_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]


# ======================= PREUVE · opening (g) Myth / Reality =======================
def p_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for y in range(60, H - 200, 70):
        for x in range(40 + (y // 70 % 2) * 35, W, 70): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(233, 227, 212))
    return im

def p_myth(t, c):
    im = p_bg(); d = ImageDraw.Draw(im)
    # MYTH card, on screen from frame 0
    mt = timg(c['myth'], font('ExtraBold', 64), NAVY, 820, align='left')
    y0 = 250; h0 = mt.height + 170
    d.rounded_rectangle((90, y0, W - 90, y0 + h0), 30, fill=WHITE, outline=LINE, width=3)
    d.rounded_rectangle((130, y0 + 40, 130 + _D.textlength(c['myth_lbl'], font=font('Black', 34)) + 40, y0 + 92), 26, fill=RED)
    d.text((150, y0 + 46), c['myth_lbl'], font=font('Black', 34), fill=WHITE)
    put(im, mt, 130, y0 + 120, 'tl', alpha=1. - .45 * seg(t, .9, 1.3))
    k = eo(seg(t, .7, 1.1))
    if k > 0:
        lines = wrap(c['myth'], font('ExtraBold', 64), 820); st = int(64 * 1.18)
        for i, l in enumerate(lines):
            lw = _D.textlength(l, font=font('ExtraBold', 64)); yy = y0 + 120 + i * st + 40
            d.line((125, yy, 125 + (lw + 10) * clamp(k * len(lines) - i), yy), fill=RED, width=9)
    # REALITY card slides up
    q = eo(seg(t, 1.4, 2.0))
    if q > 0:
        rt = timg(c['reality'], font('ExtraBold', 60), NAVY, 820, align='left')
        y1 = y0 + h0 + 60 + 120 * (1 - q); h1 = rt.height + 170
        d.rounded_rectangle((90, y1, W - 90, y1 + h1), 30, fill=WHITE, outline=GREEN, width=5)
        d.rounded_rectangle((130, y1 + 40, 130 + _D.textlength(c['real_lbl'], font=font('Black', 34)) + 40, y1 + 92), 26, fill=GREEN)
        d.text((150, y1 + 46), c['real_lbl'], font=font('Black', 34), fill=WHITE)
        put(im, rt, 130, y1 + 120, 'tl', alpha=q)
        put(im, timg(c['real_src'], font('Medium', 34), GREY, 860, align='left'), 100, y1 + h1 + 30, 'tl', alpha=seg(t, 2.2, 2.6))
    footer(im, c, False); return im

def p_ring(t, c):
    im = p_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['ring_kicker'], font('Black', 44), RED, 900), W / 2, 330, alpha=seg(t, 0, .3))
    cx, cy, R = W / 2, 760, 250
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=LINE, width=34)
    a = 360 * eo(seg(t, .2, 1.6))
    if a > 0: d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + a, fill=GOLD, width=34)
    n = max(1, int(round(30 * eo(seg(t, .2, 1.6)))))
    put(im, timg(str(n), font('Black', 200), NAVY, 500), cx, cy - 30)
    put(im, timg(c['ring_unit'], font('Bold', 52), NAVY, 500), cx, cy + 110)
    put(im, timg(c['ring_text'], font('ExtraBold', 58), NAVY, 920), W / 2, 1240, alpha=seg(t, .8, 1.2))
    put(im, timg(c['ring_src'], font('Medium', 34), GREY, 900), W / 2, 1480, alpha=seg(t, 1.3, 1.7))
    footer(im, c, False); return im

def p_cards(t, c):
    im = p_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['steps_title'], font('ExtraBold', 68), NAVY, 940), W / 2, 300, alpha=seg(t, 0, .4))
    per = 2.7
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; p = seg(t, t0, t0 + .4)
        if p <= 0: continue
        y = 450 + i * 380; sc = .85 + .15 * (back(p) if p < 1 else 1)
        x0, x1 = W / 2 - 450 * sc, W / 2 + 450 * sc; y1 = y + 320 * sc
        d.rounded_rectangle((x0, y, x1, y1), 30, fill=NAVY if i == 2 else WHITE, outline=GOLD, width=4)
        fg = WHITE if i == 2 else NAVY
        ck = seg(t, t0 + 1.0, t0 + 1.4)
        if ck > 0: check(d, x0 + 90, y + 95, 48, ck)
        else:
            d.ellipse((x0 + 42, y + 47, x0 + 138, y + 143), fill=GOLD)
            put(im, timg(str(i + 1), font('Black', 52), NAVY, 100), x0 + 90, y + 93)
        put(im, timg(tt, font('ExtraBold', 56), fg, 700, align='left'), x0 + 170, y + 60, 'tl', alpha=p)
        put(im, timg(ss, font('Medium', 40), (200, 208, 222) if i == 2 else GREY, 760, align='left'), x0 + 50, y + 170, 'tl', alpha=seg(t, t0 + .4, t0 + .8))
    footer(im, c, False); return im

PREUVE = [(p_myth, 5.0, 'myth'), (p_ring, 3.8, 'ring'), (p_cards, 9.0, 'cards'), (s_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

# ======================= INVESTOR · opening (d) concrete scene =======================
# navy / ivory / gold, no alert red. Layout: side frame (gold bar on the left), blocks appear one by one,
# background = soft vertical gradient + thin gold horizon line. Country · sector tag small at the top.
IVO = IVORY; SOFT = (178, 186, 200)
_bgc = {}
def i_bg(c):
    if 'bg' not in _bgc:
        im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H; col = tuple(int(NAVY[j] + (NAVY2[j] - NAVY[j]) * (1 - abs(k - .45) * 2) * .8) for j in range(3))
            d.line((0, y, W, y), fill=col)
        for x in range(0, W, 120): d.line((x, 0, x, H), fill=(19, 41, 72), width=1)
        _bgc['bg'] = im
    im = _bgc['bg'].copy()
    put(im, timg(c['tag'], font('SemiBold', 32), GOLD, 900), W / 2, 92)
    return im

def i_footer(im, c):
    d = ImageDraw.Draw(im); ff = font('Medium', 28)
    d.line((90, H - 175, W - 90, H - 175), fill=(52, 72, 102), width=2)
    for i, t in enumerate(['Smart Lawyer · First Business Group', c['disclaimer']]):
        d.text(((W - d.textlength(t, font=ff)) / 2, H - 150 + i * 44), t, font=ff, fill=SOFT)

def barrier(d, x, y, p, closed):
    # simple border post: road line, post, boom (down = closed)
    d.line((90, y + 120, W - 90, y + 120), fill=(60, 82, 114), width=6)
    for k in range(6): d.line((120 + k * 150, y + 120, 180 + k * 150, y + 120), fill=GOLD, width=6)
    d.rectangle((x - 18, y - 60, x + 18, y + 120), fill=IVO)
    ang = -70 * (1 - p) if closed else -70
    a = math.radians(ang); L = 440
    ex, ey = x + L * math.cos(a), y - 30 + L * math.sin(a)
    d.line((x, y - 30, ex, ey), fill=IVO, width=26)
    for k in range(1, 5, 2):
        f0, f1 = k / 5, (k + 1) / 5
        d.line((x + L * f0 * math.cos(a), y - 30 + L * f0 * math.sin(a), x + L * f1 * math.cos(a), y - 30 + L * f1 * math.sin(a)), fill=GOLD, width=26)
    d.ellipse((x - 26, y - 56, x + 26, y - 4), fill=GOLD)

def i_scene(t, c):
    im = i_bg(c); d = ImageDraw.Draw(im)
    d.rectangle((90, 230, 100, 900), fill=GOLD)
    y = 230
    for i, (txt, col, wt, sz) in enumerate(c['scene']):
        p = 1. if i == 0 else eo(seg(t, .25 + (i - 1) * .9, .75 + (i - 1) * .9))
        ti = timg(txt, font(wt, sz), tuple(col), 840, align='left')
        put(im, ti, 140, y + 40 * (1 - p), 'tl', alpha=p); y += ti.height + 30
    barrier(d, 300, 1180, eo(seg(t, 1.9, 2.6)), True)
    put(im, timg(c['scene_label'], font('Bold', 40), IVO, 400), 820, 1100, alpha=seg(t, 2.4, 2.8))
    put(im, timg(c['scene_src'], font('Medium', 34), SOFT, 900, align='left'), 100, 1420, 'tl', alpha=seg(t, 2.6, 3.0))
    i_footer(im, c); return im

def i_costs(t, c):
    im = i_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['cost_title'], font('Bold', 40), GOLD, 900, align='left'), 100, 330, 'tl', alpha=seg(t, 0, .3))
    for i, txt in enumerate(c['costs']):
        p = eo(seg(t, .3 + i * .55, .8 + i * .55)); y = 470 + i * 300
        if p <= 0: continue
        d.rounded_rectangle((90, y, W - 90, y + 240), 24, fill=(20, 44, 78), outline=(52, 72, 102), width=2)
        d.rectangle((90, y, 90 + 12, y + 240), fill=GOLD)
        ti = timg(txt, font('ExtraBold', 58), IVO, 800, align='left')
        put(im, ti, 150 + 50 * (1 - p), y + 120 - ti.height / 2, 'tl', alpha=p)
    i_footer(im, c); return im

def i_target(t, c):
    im = i_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['tgt_kicker'], font('Bold', 40), GOLD, 900), W / 2, 420, alpha=seg(t, 0, .3))
    z = 1.25 - .25 * eo(seg(t, 0, .6))
    put(im, timg(c['tgt_big'], font('Black', 170), IVO, 1000), W / 2, 640, scale=z, alpha=seg(t, 0, .3))
    w = 640 * eo(seg(t, .4, .9)); d.rectangle((W / 2 - w / 2, 770, W / 2 + w / 2, 778), fill=GOLD)
    put(im, timg(c['tgt_text'], font('ExtraBold', 60), IVO, 900), W / 2, 950, alpha=seg(t, .6, 1.0))
    q = seg(t, 1.3, 1.7)
    if q > 0:
        ti = timg(c['tgt_note'], font('SemiBold', 46), IVO, 820)
        y0 = 1190; d.rounded_rectangle((W / 2 - 460, y0, W / 2 + 460, y0 + ti.height + 70), 24, outline=GOLD, width=3)
        put(im, ti, W / 2, y0 + 35 + ti.height / 2, alpha=q)
    put(im, timg(c['tgt_src'], font('Medium', 34), SOFT, 900), W / 2, 1530, alpha=seg(t, 1.8, 2.2))
    i_footer(im, c); return im

def i_steps(t, c):
    im = i_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['steps_title'], font('ExtraBold', 70), IVO, 940, align='left'), 100, 300, 'tl', alpha=seg(t, 0, .4))
    per = 2.6
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; p = seg(t, t0, t0 + .45); y = 520 + i * 360
        if p <= 0: continue
        sc = 1.6 - .6 * eo(p)
        put(im, timg('0%d' % (i + 1), font('Black', 120), GOLD, 300), 175, y + 70, scale=sc, alpha=p)
        d.line((300, y + 10, 300, y + 260), fill=(52, 72, 102), width=3)
        tti = timg(tt, font('ExtraBold', 56), IVO, 660, align='left')
        put(im, tti, 340, y + 20, 'tl', alpha=p)
        put(im, timg(ss, font('Medium', 40), SOFT, 660, align='left'), 340, y + 40 + tti.height, 'tl', alpha=seg(t, t0 + .4, t0 + .8))
    i_footer(im, c); return im

def i_core(t, c):
    im = i_bg(c); d = ImageDraw.Draw(im)
    f = font('Black', 92); lines = wrap(c['core'], f, 860); st = int(92 * 1.2)
    n = sum(len(l.split(' ')) for l in lines)  # per line token count (CJK lines have no spaces)
    k = int(math.ceil(n * seg(t, .1, 1.9)))
    y0 = 960 - st * len(lines) / 2; shown = 0
    for li, l in enumerate(lines):
        ws = l.split(' '); x = 110
        for w_ in ws:
            if shown < k:
                col = GOLD if w_.strip('.,').lower() in c.get('core_gold', []) else IVO
                d.text((x, y0 + li * st), w_, font=f, fill=col)
            x += _D.textlength(w_ + ' ', font=f); shown += 1
    q = eo(seg(t, 2.0, 2.5)); d.rectangle((110, y0 + st * len(lines) + 40, 110 + 300 * q, y0 + st * len(lines) + 50), fill=GOLD)
    i_footer(im, c); return im

_logo = {}
def logo(name, h):
    if (name, h) not in _logo:
        lo = Image.open(os.path.join(HERE, 'logos', name)).convert('RGBA'); s = h / lo.height
        _logo[(name, h)] = lo.resize((int(lo.width * s), h), Image.LANCZOS)
    return _logo[(name, h)]

def i_cta(t, c):
    im = i_bg(c); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .5))
    put(im, timg(c['cta_main'], font('Black', 104), IVO, 920), W / 2, 420, scale=1.15 - .15 * p, alpha=p)
    put(im, timg(c['cta_alt'], font('SemiBold', 52), GOLD, 900), W / 2, 640, alpha=seg(t, .4, .7))
    for i, (name, role, lg) in enumerate(c['team']):
        q = eo(seg(t, .7 + i * .35, 1.1 + i * .35)); y = 780 + i * 330
        d.rounded_rectangle((110, y + 30 * (1 - q), W - 110, y + 280 + 30 * (1 - q)), 26, fill=IVO)
        if q > 0:
            put(im, logo(lg, 200), 230, y + 140 + 30 * (1 - q), alpha=q)
            put(im, timg(name, font('ExtraBold', 52), NAVY, 560, align='left'), 360, y + 70 + 30 * (1 - q), 'tl', alpha=q)
            put(im, timg(role, font('SemiBold', 40), GOLD, 560, align='left'), 360, y + 170 + 30 * (1 - q), 'tl', alpha=q)
    put(im, timg('smartlawyer.cd · fbgroup.cd', font('Bold', 54), GOLD, 960), W / 2, 1520, alpha=seg(t, 1.5, 1.8))
    i_footer(im, c); return im

INVESTOR = [(i_scene, 4.6, 'open'), (i_costs, 3.4, 'costs'), (i_target, 4.0, 'target'), (i_steps, 8.6, 'steps'), (i_core, 3.6, 'core'), (i_cta, 4.6, 'cta')]

# ============ INVESTOR · variant 'deadline' : opening (e) deadline, centred typography, one step per screen ============
_bg2 = {}
def j_bg(c):
    if 'bg' not in _bg2:
        im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
        for r in range(160, 1500, 110): d.ellipse((W - 60 - r, 140 - r, W - 60 + r, 140 + r), outline=(20, 43, 76), width=2)
        _bg2['bg'] = im
    im = _bg2['bg'].copy()
    put(im, timg(c['tag'], font('SemiBold', 32), GOLD, 900), W / 2, 92)
    return im

def j_open(t, c):
    im = j_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['dl_kicker'], font('Bold', 46), IVO, 920), W / 2, 330)
    z = 1.0 + .05 * math.sin(min(t, 3) * 2.2) * (1 - seg(t, 2.5, 3))
    put(im, timg(c['dl_big'], font('Black', c.get('dl_size', 340)), GOLD, 1000), W / 2, 600, scale=z)
    put(im, timg(c['dl_unit'], font('Black', 80), GOLD, 900), W / 2, 820)
    put(im, timg(c['dl_text'], font('ExtraBold', 58), IVO, 900), W / 2, 1000, alpha=seg(t, .3, .7))
    # timeline 30 Jul -> +180 days, with today marker
    x0, x1, y = 130, W - 130, 1270; p = eo(seg(t, .9, 2.0))
    d.line((x0, y, x1, y), fill=(52, 72, 102), width=10)
    d.line((x0, y, x0 + (x1 - x0) * c['today_frac'] * p, y), fill=GOLD, width=10)
    d.ellipse((x0 - 16, y - 16, x0 + 16, y + 16), fill=GOLD); d.ellipse((x1 - 16, y - 16, x1 + 16, y + 16), outline=GOLD, width=5, fill=NAVY)
    put(im, timg(c['tl_start'], font('SemiBold', 34), SOFT, 400, align='left'), x0 - 20, y + 40, 'tl', alpha=seg(t, .9, 1.2))
    e = timg(c['tl_end'], font('SemiBold', 34), SOFT, 300); put(im, e, x1 + 20 - e.width, y + 40, 'tl', alpha=seg(t, .9, 1.2))
    q = seg(t, 2.0, 2.3)
    if q > 0:
        tx = x0 + (x1 - x0) * c['today_frac']
        d.polygon([(tx - 18, y - 48), (tx + 18, y - 48), (tx, y - 18)], fill=IVO)
        put(im, timg(c['tl_today'], font('Bold', 36), IVO, 400), tx, y - 85, alpha=q)
    put(im, timg(c['dl_src'], font('Medium', 32), SOFT, 900), W / 2, 1480, alpha=seg(t, 2.3, 2.7))
    i_footer(im, c); return im

def j_costs(t, c):
    im = j_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['cost_title'], font('Black', 72), IVO, 900), W / 2, 380, alpha=seg(t, 0, .3))
    d.rectangle((W / 2 - 60, 450, W / 2 + 60, 458), fill=GOLD)
    for i, txt in enumerate(c['costs']):
        p = eo(seg(t, .35 + i * .6, .85 + i * .6)); y = 620 + i * 280
        ti = timg(txt, font('ExtraBold', 56), IVO, 880)
        put(im, timg('—', font('Black', 50), GOLD, 100), W / 2, y - 70, alpha=p)
        put(im, ti, W / 2, y + 60 * (1 - p) + 20, alpha=p)
    put(im, timg(c['cost_src'], font('Medium', 32), SOFT, 900), W / 2, 1500, alpha=seg(t, 2.2, 2.6))
    i_footer(im, c); return im

def j_step(k):
    def f(t, c):
        im = j_bg(c); d = ImageDraw.Draw(im)
        tt, ss = c['steps'][k]
        put(im, timg(c['steps_title'], font('Bold', 40), GOLD, 900), W / 2, 330)
        put(im, timg(str(k + 1), font('Black', 620), (24, 50, 86), 600), W / 2, 820)
        w = (W - 180) * eo(seg(t, 0, .45)); d.rectangle((90, 1180, 90 + w, 1186), fill=GOLD)
        p = eo(seg(t, .1, .55))
        put(im, timg(tt, font('Black', 76), IVO, 900), W / 2, 760 + 40 * (1 - p), alpha=p)
        put(im, timg(ss, font('Medium', 46), SOFT, 880), W / 2, 1300, alpha=seg(t, .5, .9))
        for j in range(3):
            cx = W / 2 + (j - 1) * 60; col = GOLD if j <= k else (52, 72, 102)
            d.ellipse((cx - 12, 1460 - 12, cx + 12, 1460 + 12), fill=col)
        i_footer(im, c); return im
    return f

def j_core(t, c):
    im = j_bg(c); d = ImageDraw.Draw(im)
    f = font('Black', 88); lines = wrap(c['core'], f, 880); st = int(88 * 1.22)
    y0 = 960 - st * len(lines) / 2
    for li, l in enumerate(lines):
        p = eo(seg(t, .1 + li * .35, .6 + li * .35))
        ws = l.split(' '); tw = _D.textlength(l, font=f); x = (W - tw) / 2 - 80 * (1 - p)
        if p <= 0: continue
        layer = Image.new('RGBA', (W, st + 20), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        for w_ in ws:
            col = GOLD if w_.strip('.,').lower() in c.get('core_gold', []) else IVO
            ld.text((x, 0), w_, font=f, fill=col); x += _D.textlength(w_ + ' ', font=f)
        put(im, layer, 0, y0 + li * st, 'tl', alpha=p)
    i_footer(im, c); return im

INVESTOR_DL = [(j_open, 4.8, 'open'), (j_costs, 3.6, 'costs'), (j_step(0), 2.6, 'step1'), (j_step(1), 2.6, 'step2'),
               (j_step(2), 2.8, 'step3'), (j_core, 3.4, 'core'), (i_cta, 4.6, 'cta')]

# ============ INVESTOR · variant 'question' : opening (a) direct question, left-aligned typography,
# side-sliding stacked cards, dotted background ============
_bg3 = {}
def k_bg(c):
    if c.get('bgstyle') == 'arcs': return j_bg(c)
    if c.get('bgstyle') == 'route': return r_bg(c)
    if c.get('bgstyle') == 'big': return b_bg(c)
    if 'bg' not in _bg3:
        im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
        for y in range(200, H - 220, 64):
            for x in range(60 + (y // 64 % 2) * 32, W, 64): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(26, 50, 84))
        _bg3['bg'] = im
    im = _bg3['bg'].copy()
    put(im, timg(c['tag'], font('SemiBold', 32), GOLD, 900), W / 2, 92)
    return im

def k_open(t, c):
    im = k_bg(c); d = ImageDraw.Draw(im)
    q = eo(seg(t, 0, 1.2))
    put(im, timg('?', font('Black', 900), (30, 56, 94), 700), 800, 1150, scale=.8 + .2 * q)
    z = 1.04 - .04 * eo(seg(t, 0, .8))
    ti = timg(c['q'], font('Black', 112), IVO, 860, align='left', lh=1.1)
    put(im, ti, 100, 300, 'tl', scale=z)
    d.rectangle((100, 300 + ti.height + 30, 100 + 260 * eo(seg(t, .4, 1.0)), 310 + ti.height + 30), fill=GOLD)
    put(im, timg(c['q_sub'], font('SemiBold', 52), SOFT, 860, align='left'), 100 + 60 * (1 - eo(seg(t, 1.2, 1.7))), 360 + ti.height + 40, 'tl', alpha=seg(t, 1.2, 1.7))
    i_footer(im, c); return im

def k_gap(t, c):
    im = k_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['gap_kicker'], font('Bold', 40), GOLD, 880, align='left'), 100, 260, 'tl', alpha=seg(t, 0, .3))
    for i, (lab, n, den, col) in enumerate(c['bars']):
        t0 = .3 + i * .8; p = eo(seg(t, t0, t0 + 1.0)); y = 470 + i * 330
        if t < t0: continue
        put(im, timg(lab, font('Bold', 46), IVO, 880, align='left'), 100, y, 'tl', alpha=seg(t, t0, t0 + .3))
        v = max(1, int(round(n * p)))
        put(im, timg('%d%s' % (v, ordinal(n, c['lang'])) + c['of'] + str(den), font('Black', 96), tuple(col), 900, align='left'), 100, y + 70, 'tl')
        gw = W - 200; d.rounded_rectangle((100, y + 210, 100 + gw, y + 232), 11, fill=(36, 60, 96))
        d.rounded_rectangle((100, y + 210, 100 + max(22, gw * n / den * p), y + 232), 11, fill=tuple(col))
    q = seg(t, 2.4, 2.9)
    if q > 0:
        ti = timg(c['gap_note'], font('ExtraBold', 54), IVO, 820, align='left')
        y0 = 1180; d.rounded_rectangle((90, y0, W - 90, y0 + ti.height + 80), 24, outline=GOLD, width=3)
        put(im, ti, 130, y0 + 40, 'tl', alpha=q)
    put(im, timg(c['gap_src'], font('Medium', 32), SOFT, 880, align='left'), 100, 1500, 'tl', alpha=seg(t, 2.8, 3.2))
    i_footer(im, c); return im

def k_steps(t, c):
    im = k_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['steps_title'], font('Black', 76), IVO, 900, align='left'), 100, 250, 'tl', alpha=seg(t, 0, .3))
    put(im, timg(c['steps_sub'], font('SemiBold', 42), GOLD, 880, align='left'), 100, 350, 'tl', alpha=seg(t, .2, .5))
    per = 2.5
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .5 + i * per; p = eo(seg(t, t0, t0 + .5)); y = 520 + i * 350
        if p <= 0: continue
        x0 = 90 + 900 * (1 - p)
        d.rounded_rectangle((x0, y, x0 + W - 180, y + 310), 28, fill=(20, 44, 78), outline=(52, 72, 102), width=2)
        d.ellipse((x0 + 40, y + 40, x0 + 140, y + 140), fill=GOLD)
        put(im, timg(str(i + 1), font('Black', 60), NAVY, 100), x0 + 90, y + 88)
        tti = timg(tt, font('ExtraBold', 54), IVO, 700, align='left')
        put(im, tti, x0 + 175, y + 45, 'tl')
        put(im, timg(ss, font('Medium', 38), SOFT, 700, align='left'), x0 + 175, y + 60 + tti.height, 'tl', alpha=seg(t, t0 + .4, t0 + .8))
    i_footer(im, c); return im

def k_gain(t, c):
    im = k_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['gain_title'], font('Black', 80), IVO, 900), W / 2, 420, alpha=seg(t, 0, .3))
    cols = [GOLD, SOFT, IVO]
    for i, lab in enumerate(c['gain']):
        p = seg(t, .3 + i * .4, .75 + i * .4); cx = 220 + i * 320; cy = 800
        if p <= 0: continue
        r = 110 * (back(p) if p < 1 else 1)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=cols[i], width=12)
        if i == 0: check(d, cx, cy, r * .55, seg(t, .8, 1.1), GOLD)
        elif i == 1: d.text((cx - 22, cy - 60), '?', font=font('Black', 100), fill=SOFT)
        else: d.line((cx - r * .45, cy, cx + r * .45, cy), fill=IVO, width=14)
        put(im, timg(lab, font('ExtraBold', 44), IVO, 300), cx, cy + 190, alpha=p)
    put(im, timg(c['gain_line'], font('ExtraBold', 60), IVO, 900), W / 2, 1250, alpha=seg(t, 1.6, 2.0))
    i_footer(im, c); return im

def k_core(t, c):
    im = k_bg(c); d = ImageDraw.Draw(im)
    f = font('Black', 90); lines = wrap(c['core'], f, 860); st = int(90 * 1.22)
    y0 = 900 - st * len(lines) / 2
    for li, l in enumerate(lines):
        p = eo(seg(t, .1 + li * .3, .6 + li * .3))
        if p <= 0: continue
        layer = Image.new('RGBA', (W, st + 20), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer); x = 100
        for w_ in l.split(' '):
            col = GOLD if w_.strip('.,').lower() in c.get('core_gold', []) else IVO
            ld.text((x, 0), w_, font=f, fill=col); x += _D.textlength(w_ + ' ', font=f)
        put(im, layer, W / 2, y0 + li * st + st / 2, scale=1.12 - .12 * p, alpha=p)
    d.rectangle((100, 140 + y0 + st * len(lines) - 80, 100 + 200 * eo(seg(t, 1.6, 2.1)), 150 + y0 + st * len(lines) - 80), fill=GOLD)
    i_footer(im, c); return im

def k_cta(t, c):
    im = k_bg(c); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .5))
    put(im, timg(c['cta_pre'], font('Bold', 50), GOLD, 900), W / 2, 300, alpha=p)
    put(im, timg(c['cta_main'], font('Black', 100), IVO, 920), W / 2, 470, scale=1.15 - .15 * p, alpha=p)
    put(im, timg(c['cta_alt'], font('SemiBold', 48), SOFT, 900), W / 2, 650, alpha=seg(t, .4, .7))
    for i, (name, role, lg) in enumerate(c['team']):
        q = eo(seg(t, .7 + i * .35, 1.1 + i * .35)); y = 780 + i * 330; dx = (-1 if i == 0 else 1) * 200 * (1 - q)
        d.rounded_rectangle((110 + dx, y, W - 110 + dx, y + 280), 26, fill=IVO)
        if q > 0:
            put(im, logo(lg, 200), 230 + dx, y + 140, alpha=q)
            put(im, timg(name, font('ExtraBold', 52), NAVY, 560, align='left'), 360 + dx, y + 70, 'tl', alpha=q)
            put(im, timg(role, font('SemiBold', 40), GOLD, 560, align='left'), 360 + dx, y + 170, 'tl', alpha=q)
    put(im, timg('smartlawyer.cd · fbgroup.cd', font('Bold', 54), GOLD, 960), W / 2, 1520, alpha=seg(t, 1.5, 1.8))
    i_footer(im, c); return im

INVESTOR_Q = [(k_open, 4.0, 'open'), (k_gap, 5.0, 'gap'), (k_steps, 8.4, 'steps'), (k_gain, 3.6, 'gain'), (k_core, 3.4, 'core'), (k_cta, 4.6, 'cta')]

# ============ ALERTE · variant 'law' : opening (c) highlighted legal text, document card, stairs ============
def l_bg():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 16, H), fill=RED)
    for y in range(240, H - 220, 140): d.line((60, y, W - 60, y), fill=NAVY2, width=2)
    return im

def l_open(t, c):
    im = l_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['hook'], font('ExtraBold', 76), WHITE, 940), W / 2, 330)
    x0, y0, x1 = 110, 600, W - 110
    body = [(timg(tx, font('SemiBold', 46), NAVY, x1 - x0 - 100, align='left'), hl) for tx, hl in c['doc_lines']]
    y1 = y0 + 150 + sum(b.height + 18 for b, _ in body) + 40
    d.rectangle((x0 + 14, y0 + 14, x1 + 14, y1 + 14), fill=(6, 18, 36))
    d.rectangle((x0, y0, x1, y1), fill=IVORY)
    put(im, timg(c['doc_head'], font('Bold', 28), GREY, x1 - x0 - 100, align='left'), x0 + 50, y0 + 50, 'tl')
    d.line((x0 + 50, y0 + 110, x1 - 50, y0 + 110), fill=LINE, width=3)
    hl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
    y = y0 + 140; k = 0
    for b, h in body:
        if h:
            p = eo(seg(t, .4 + k * .5, 1.0 + k * .5)); k += 1
            if p > 0: hd.rectangle((x0 + 40, y - 4, x0 + 40 + (b.width + 20) * p, y + b.height - 6), fill=(200, 38, 38, 95))
        y += b.height + 18
    im.alpha_composite(hl)
    y = y0 + 140
    for b, _ in body: put(im, b, x0 + 50, y, 'tl'); y += b.height + 18
    put(im, timg(c['doc_src'], font('Medium', 32), LGREY, 900), W / 2, y1 + 80, alpha=seg(t, 1.6, 2.0))
    sub(im, c, 'open', t - 1.6); footer(im, c, True); return im

def l_states(t, c):
    im = l_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['st_title'], font('ExtraBold', 72), WHITE, 920), W / 2, 380, alpha=seg(t, 0, .3))
    for i, lab in enumerate(c['states']):
        r, col = divmod(i, 2); cx = 300 + col * 480; cy = 640 + r * 240
        p = seg(t, .3 + i * .22, .6 + i * .22)
        if p <= 0: continue
        s = back(p) if p < 1 else 1
        d.rounded_rectangle((cx - 220 * s, cy - 90 * s, cx + 220 * s, cy + 90 * s), 22, fill=NAVY2, outline=RED if i == 1 else (52, 72, 102), width=4)
        put(im, timg(lab, font('Bold', int(46 * s) or 1), WHITE, 400), cx, cy)
    put(im, timg(c['st_note'], font('SemiBold', 44), LGREY, 900), W / 2, 1400, alpha=seg(t, 1.8, 2.2))
    sub(im, c, 'states', t); footer(im, c, True); return im

def l_stairs(t, c):
    im = l_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['sr_title'], font('ExtraBold', 70), WHITE, 920), W / 2, 330, alpha=seg(t, 0, .3))
    base = 1380
    for i, (pct, when) in enumerate(c['stairs']):
        p = eo(seg(t, .3 + i * .6, .9 + i * .6)); cx = 230 + i * 310; hgt = [300, 460, 640][i] * p
        col = RED if i == 1 else ((70, 95, 130) if i == 0 else WHITE)
        d.rectangle((cx - 120, base - hgt, cx + 120, base), fill=col)
        if p > 0:
            put(im, timg(pct, font('Black', 92), WHITE if i != 2 else GOLD, 300), cx, base - hgt - 70, alpha=p)
            put(im, timg(when, font('Bold', 40), RED if i == 1 else LGREY, 300), cx, base + 60, alpha=p)
    d.line((90, base, W - 90, base), fill=LGREY, width=4)
    put(im, timg(c['sr_src'], font('Medium', 32), LGREY, 900), W / 2, 1530, alpha=seg(t, 2.0, 2.4))
    sub(im, c, 'stairs', t); footer(im, c, True); return im

def l_excl(t, c):
    im = l_bg(); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .45))
    put(im, timg(c['ex_text'], font('ExtraBold', 76), WHITE, 880), W / 2, 700 - 40 * (1 - p), alpha=p)
    q = seg(t, .6, 1.0)
    if q > 0:
        s = 1.5 - .5 * eo(q); tw = _D.textlength(c['ex_stamp'], font=font('Black', 80))
        st = Image.new('RGBA', (int(tw + 80), 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((4, 4, st.width - 4, 146), 18, outline=GOLD, width=8); sd.text((40, 25), c['ex_stamp'], font=font('Black', 80), fill=GOLD)
        st = st.rotate(-4, expand=True, resample=Image.BICUBIC)
        put(im, st, W / 2, 1050, scale=s, alpha=q)
    sub(im, c, 'excl', t); footer(im, c, True); return im

def l_docs(t, c):
    im = l_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['dc_title'], font('ExtraBold', 70), WHITE, 900, align='left'), 110, 330, 'tl', alpha=seg(t, 0, .3))
    for i, lab in enumerate(c['docs']):
        t0 = .4 + i * 1.6; p = eo(seg(t, t0, t0 + .4)); y = 640 + i * 260
        if p <= 0: continue
        d.rounded_rectangle((110, y - 70, 250, y + 70), 18, outline=WHITE, width=6)
        ck = seg(t, t0 + .5, t0 + .9)
        if ck > 0: check(d, 180, y, 56, ck)
        put(im, timg('%d · ' % (i + 1) + lab, font('Bold', 58), WHITE, 720, align='left'), 300 + 60 * (1 - p), y - 36, 'tl', alpha=p)
    sub(im, c, 'docs', t); footer(im, c, True); return im

ALERTE_LAW = [(l_open, 4.8, 'open'), (l_states, 3.4, 'states'), (l_stairs, 4.0, 'stairs'), (l_excl, 3.0, 'excl'), (l_docs, 5.6, 'docs'), (a_cta, 4.2, 'cta')]

# ============ SOLUTION · variant 'split' : opening (f) before / after split screen, checklist in one card ============
def m_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    d.ellipse((W - 380, -260, W + 260, 380), fill=(240, 234, 220)); d.ellipse((-300, H - 640, 300, H - 40), fill=(240, 234, 220))
    return im

def m_open(t, c):
    im = m_bg(); d = ImageDraw.Draw(im)
    SPL = 900
    d.rectangle((0, 120, W, SPL), fill=(232, 228, 218))
    d.rectangle((0, SPL, W, 1660), fill=NAVY)
    # top: paused
    d.rounded_rectangle((90, 200, 90 + _D.textlength(c['top_chip'], font=font('Black', 36)) + 50, 262), 30, fill=GREY)
    d.text((115, 208), c['top_chip'], font=font('Black', 36), fill=WHITE)
    put(im, timg(c['pain1'], font('Black', 86), NAVY, 880, align='left'), 90, 320, 'tl')
    p = eo(seg(t, .3, .9)); cx, cy = 900, 230
    d.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), outline=GREY, width=8)
    d.rectangle((cx - 24, cy - 32, cx - 8, cy - 32 + 64 * p), fill=GREY); d.rectangle((cx + 8, cy - 32, cx + 24, cy - 32 + 64 * p), fill=GREY)
    put(im, timg(c['top_note'], font('Medium', 40), GREY, 880, align='left'), 90, 720, 'tl', alpha=seg(t, .8, 1.2))
    # bottom: continues
    d.rounded_rectangle((90, SPL + 80, 90 + _D.textlength(c['bot_chip'], font=font('Black', 36)) + 50, SPL + 142), 30, fill=GOLD)
    d.text((115, SPL + 88), c['bot_chip'], font=font('Black', 36), fill=NAVY)
    put(im, timg(c['pain2'], font('Black', 96), WHITE, 880, align='left'), 90, SPL + 200, 'tl')
    sy = SPL + 460 + 160 * ((t * .6) % 1)
    d.line((90, sy, W - 90, sy), fill=GOLD, width=4)
    put(im, timg(c['bot_note'], font('Medium', 34), LGREY, 880, align='left'), 90, 1540, 'tl', alpha=seg(t, 1.2, 1.6))
    footer(im, c, False); return im

def m_law(t, c):
    im = m_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['law_kicker'], font('Black', 48), GOLD, 900), W / 2, 560, alpha=seg(t, 0, .3))
    p = eo(seg(t, .2, .7))
    ti = timg(c['law_big'], font('Black', 96), NAVY, 900)
    put(im, ti, W / 2, 800, scale=1.2 - .2 * p, alpha=p)
    u = eo(seg(t, .8, 1.3)); d.rectangle((W / 2 - 300 * u, 800 + ti.height / 2 + 20, W / 2 + 300 * u, 800 + ti.height / 2 + 32), fill=GOLD)
    put(im, timg(c['law_note'], font('Medium', 40), GREY, 900), W / 2, 1150, alpha=seg(t, 1.3, 1.7))
    footer(im, c, False); return im

def m_check(t, c):
    im = m_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['check_title'], font('Black', 72), NAVY, 920), W / 2, 330, alpha=seg(t, 0, .3))
    d.rounded_rectangle((80, 470, W - 80, 1560), 34, fill=WHITE, outline=LINE, width=3)
    per = 2.7
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; y = 520 + i * 350; p = eo(seg(t, t0, t0 + .4))
        if i: d.line((130, y - 10, W - 130, y - 10), fill=LINE, width=3)
        d.rounded_rectangle((130, y + 40, 230, y + 140), 16, outline=NAVY if p > 0 else LINE, width=6)
        ck = seg(t, t0 + 1.0, t0 + 1.4)
        if ck > 0: check(d, 180, y + 90, 46, ck)
        if p > 0:
            tti = timg(tt, font('ExtraBold', 54), NAVY, 700, align='left')
            put(im, tti, 270, y + 35 + 30 * (1 - p), 'tl', alpha=p)
            put(im, timg(ss, font('Medium', 40), GREY, 700, align='left'), 270, y + 50 + tti.height, 'tl', alpha=seg(t, t0 + .4, t0 + .8))
    footer(im, c, False); return im

SOLUTION_SPLIT = [(m_open, 4.6, 'open'), (m_law, 3.0, 'law'), (m_check, 9.0, 'steps'), (s_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]

INVESTOR_DL2 = [(j_open, 4.8, 'open'), (j_costs, 3.6, 'costs'), (j_step(0), 2.6, 'step1'), (j_step(1), 2.6, 'step2'),
                (j_step(2), 2.8, 'step3'), (k_gain, 3.4, 'gain'), (j_core, 3.4, 'core'), (k_cta, 4.6, 'cta')]

# ============ INVESTOR · variant 'route' : opening (h) map / route Washington -> Kinshasa drawn in simple shapes,
# date card, steps as a vertical route with three waypoints (frise), line drawing + slide ============
_bgm = {}
NA = [(60, 330), (150, 260), (300, 240), (420, 300), (430, 380), (380, 430), (330, 520), (260, 560), (220, 640), (170, 600), (120, 480), (70, 420)]
AF = [(640, 520), (760, 470), (880, 490), (960, 560), (990, 650), (1040, 700), (990, 800), (930, 900), (880, 1040), (820, 1110),
      (770, 1080), (740, 960), (700, 860), (620, 760), (580, 650)]
def r_bg(c):
    if 'bg' not in _bgm:
        im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H; d.line((0, y, W, y), fill=tuple(int(NAVY[j] + (NAVY2[j] - NAVY[j]) * k * .7) for j in range(3)))
        for y in range(180, H - 200, 90): d.line((0, y, W, y), fill=(18, 40, 70), width=1)
        _bgm['bg'] = im
    im = _bgm['bg'].copy()
    put(im, timg(c['tag'], font('SemiBold', 32), GOLD, 900), W / 2, 92)
    return im

def bez(p0, p1, p2, s): return ((1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * p1[0] + s * s * p2[0], (1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * p1[1] + s * s * p2[1])

def r_map(d, t, oy=0, a0=0., a1=1.6):
    sh = lambda P: [(x, y + oy) for x, y in P]
    d.polygon(sh(NA), fill=(24, 50, 86), outline=(60, 84, 120))
    d.polygon(sh(AF), fill=(24, 50, 86), outline=(60, 84, 120))
    A, B, M = (330, 360 + oy), (800, 800 + oy), (560, 200 + oy)
    p = eo(seg(t, a0, a1)); N = 60
    for i in range(int(N * p)):
        if i % 2 == 0: d.line((*bez(A, M, B, i / N), *bez(A, M, B, (i + 1) / N)), fill=GOLD, width=7)
    for P, lab, al, q in ((A, c_lab[0], 'r', 1.), (B, c_lab[1], 'l', seg(t, a1 - .1, a1 + .3))):
        if q <= 0: continue
        r = 18 * (back(q) if q < 1 else 1); d.ellipse((P[0] - r, P[1] - r, P[0] + r, P[1] + r), fill=GOLD if lab == c_lab[1] else IVO)
        f = font('Bold', 40); w = d.textlength(lab, font=f)
        d.text((P[0] + 30 if al == 'r' else P[0] - w - 30, P[1] - 24), lab, font=f, fill=IVO)
    if 0 < p < 1:
        x, y = bez(A, M, B, p); d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=IVO)
c_lab = ['Washington', 'Kinshasa']

def r_open(t, c):
    im = r_bg(c); d = ImageDraw.Draw(im); c_lab[:] = c['pins']
    r_map(d, t, oy=40, a0=0., a1=1.4)
    ti = timg(c['q'], font('Black', 104), IVO, 900, align='left', lh=1.08)
    p = eo(seg(t, 0, .7))
    put(im, ti, 90 + 80 * (1 - p), 1230, 'tl', alpha=1.)
    put(im, timg(c['q_sub'], font('SemiBold', 50), GOLD, 900, align='left'), 90, 1250 + ti.height, 'tl', alpha=seg(t, 1.4, 1.9))
    i_footer(im, c); return im

def r_ctx(t, c):
    im = r_bg(c); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .6)); y = 300 - 60 * (1 - p)
    dw = timg(c['date_what'], font('Bold', 44), (90, 70, 20), 820, align='left')
    d.rounded_rectangle((90, y, W - 90, y + 240 + dw.height), 28, fill=IVO)
    if p > .05:
        put(im, timg(c['date'], font('Black', 120), NAVY, 860, align='left'), 140, y + 40, 'tl', alpha=p)
        put(im, timg(c['date_what'], font('Bold', 44), (90, 70, 20), 820, align='left'), 140, y + 200, 'tl', alpha=p)
    ti = timg(c['ctx1'], font('ExtraBold', 62), IVO, 880, align='left')
    put(im, ti, 100, 800, 'tl', alpha=seg(t, .9, 1.4))
    d.rectangle((100, 830 + ti.height, 100 + 220 * eo(seg(t, 1.6, 2.2)), 840 + ti.height), fill=GOLD)
    put(im, timg(c['ctx2'], font('ExtraBold', 62), GOLD, 880, align='left'), 100, 890 + ti.height, 'tl', alpha=seg(t, 2.0, 2.6))
    put(im, timg(c['ctx_src'], font('Medium', 32), SOFT, 880, align='left'), 100, 1540, 'tl', alpha=seg(t, 2.6, 3.0))
    i_footer(im, c); return im

def r_steps(t, c):
    im = r_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['steps_title'], font('Black', 80), IVO, 900, align='left'), 100, 220, 'tl', alpha=seg(t, 0, .3))
    x = 170; ys = [520, 860, 1200]; per = 2.6
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per
        if i < 2:
            q = eo(seg(t, t0 + .6, t0 + per))
            for k in range(int(14 * q)):
                if k % 2 == 0: d.line((x, ys[i] + 60 + k * 20, x, ys[i] + 80 + k * 20), fill=GOLD, width=6)
        p = seg(t, t0, t0 + .5)
        if p <= 0: continue
        r = 56 * (back(p) if p < 1 else 1)
        d.ellipse((x - r, ys[i] - r, x + r, ys[i] + r), fill=GOLD)
        put(im, timg(str(i + 1), font('Black', 64), NAVY, 100), x, ys[i] - 4)
        tti = timg(tt, font('ExtraBold', 58), IVO, 760, align='left')
        put(im, tti, 270 + 60 * (1 - eo(p)), ys[i] - 50, 'tl', alpha=p)
        put(im, timg(ss, font('Medium', 38), SOFT, 760, align='left'), 270, ys[i] - 40 + tti.height, 'tl', alpha=seg(t, t0 + .4, t0 + .9))
    i_footer(im, c); return im

def r_gain(t, c):
    im = r_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['gain_title'], font('Bold', 46), GOLD, 900, align='left'), 100, 300, 'tl', alpha=seg(t, 0, .3))
    put(im, timg(c['gain_line'], font('Black', 84), IVO, 880, align='left', lh=1.1), 100, 380, 'tl', alpha=seg(t, .1, .6))
    for i, lab in enumerate(c['gain']):
        p = eo(seg(t, .8 + i * .35, 1.2 + i * .35)); y = 980 + i * 150
        if p <= 0: continue
        d.rounded_rectangle((100, y, 100 + 880 * p, y + 110), 55, outline=GOLD, width=4)
        if p > .6:
            check(d, 160, y + 55, 30, seg(t, 1.2 + i * .35, 1.5 + i * .35), GOLD)
            put(im, timg(lab, font('Bold', 50), IVO, 760, align='left'), 220, y + 26, 'tl', alpha=seg(p, .6, 1))
    i_footer(im, c); return im

def r_core(t, c):
    c2 = dict(c); c2['bgstyle'] = 'route'; return k_core(t, c2)
def r_cta(t, c):
    c2 = dict(c); c2['bgstyle'] = 'route'; return k_cta(t, c2)

INVESTOR_ROUTE = [(r_open, 4.4, 'open'), (r_ctx, 5.2, 'ctx'), (r_steps, 8.6, 'steps'), (r_gain, 3.8, 'gain'), (r_core, 3.4, 'core'), (r_cta, 4.6, 'cta')]

# ============ INVESTOR · variant 'big' : opening (b) giant animated figure (10%), centred full-screen typography,
# ownership bar, steps as outlined numbers with letter-by-letter reveal, geometric triangles background ============
_bgb = {}
def b_bg(c):
    if 'bg' not in _bgb:
        im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
        for k in range(7):
            x = -200 + k * 220; d.polygon([(x, H), (x + 360, H - 520), (x + 720, H)], outline=(22, 44, 76))
        for k in range(5):
            x = 80 + k * 260; d.polygon([(x, 0), (x + 200, 300), (x + 400, 0)], outline=(20, 42, 74))
        _bgb['bg'] = im
    im = _bgb['bg'].copy()
    put(im, timg(c['tag'], font('SemiBold', 32), GOLD, 900), W / 2, 92)
    return im

def b_open(t, c):
    im = b_bg(c); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, 1.0)); v = c['big_n']
    r = 330 + 40 * p; d.ellipse((W / 2 - r, 620 - r, W / 2 + r, 620 + r), outline=(30, 56, 94), width=6)
    d.arc((W / 2 - r, 620 - r, W / 2 + r, 620 + r), -90, -90 + 36 * p, fill=GOLD, width=10)
    put(im, timg(c['big_fmt'] % v, font('Black', 360), GOLD, 1000), W / 2, 620, scale=1.12 - .12 * p)
    put(im, timg(c['big_label'], font('ExtraBold', 64), IVO, 900), W / 2, 1040)
    d.rectangle((W / 2 - 150 * eo(seg(t, .6, 1.1)), 1110, W / 2 + 150 * eo(seg(t, .6, 1.1)), 1118), fill=GOLD)
    put(im, timg(c['q'], font('Black', 76), IVO, 900, lh=1.12), W / 2, 1340, alpha=seg(t, 1.3, 1.9), scale=1.06 - .06 * eo(seg(t, 1.3, 1.9)))
    i_footer(im, c); return im

def b_ctx(t, c):
    im = b_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['law'], font('Black', 70), IVO, 900), W / 2, 300, alpha=seg(t, 0, .4))
    put(im, timg(c['law_sub'], font('SemiBold', 42), SOFT, 900), W / 2, 400, alpha=seg(t, .2, .6))
    # ownership bar
    y = 520; gw = W - 200; p = eo(seg(t, .5, 1.6))
    d.rounded_rectangle((100, y, 100 + gw, y + 120), 20, fill=(36, 60, 96))
    d.rounded_rectangle((100, y, 100 + max(40, gw * .1 * p / .1 * .1 if False else gw * .1 * p), y + 120), 20, fill=GOLD)
    put(im, timg(c['bar_a'], font('Bold', 40), GOLD, 880, align='left'), 100, y + 145, 'tl', alpha=seg(t, 1.2, 1.6))
    put(im, timg(c['bar_b'], font('Medium', 36), SOFT, 880, align='left'), 100, y + 205, 'tl', alpha=seg(t, 1.4, 1.8))
    rows = c['status']
    for i, (k, v) in enumerate(rows):
        q = eo(seg(t, 1.9 + i * .5, 2.3 + i * .5)); yy = 900 + i * 170
        if q <= 0: continue
        d.rounded_rectangle((100, yy, W - 100, yy + 140), 22, fill=(20, 44, 78), outline=(52, 72, 102), width=2)
        put(im, timg(k, font('SemiBold', 36), SOFT, 820, align='left'), 140 + 40 * (1 - q), yy + 20, 'tl', alpha=q)
        put(im, timg(v, font('ExtraBold', 46), IVO, 820, align='left'), 140 + 40 * (1 - q), yy + 70, 'tl', alpha=q)
    put(im, timg(c['ctx_src'], font('Medium', 32), SOFT, 880), W / 2, 1560, alpha=seg(t, 3.0, 3.4))
    i_footer(im, c); return im

def b_steps(t, c):
    im = b_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['steps_title'], font('Black', 80), IVO, 900), W / 2, 260, alpha=seg(t, 0, .3))
    per = 2.6
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .4 + i * per; y = 420 + i * 380
        if t < t0: continue
        num = timg('0%d' % (i + 1), font('Black', 190), (0, 0, 0, 0), 300)
        # outlined number
        f = font('Black', 190); dd = ImageDraw.Draw(im)
        dd.text((100, y), '0%d' % (i + 1), font=f, fill=None, stroke_width=3, stroke_fill=GOLD) if False else None
        lay = Image.new('RGBA', (320, 240), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((0, 0), '0%d' % (i + 1), font=f, fill=NAVY, stroke_width=4, stroke_fill=GOLD)
        put(im, lay, 90, y, 'tl', alpha=seg(t, t0, t0 + .3))
        n = int(len(tt) * seg(t, t0 + .1, t0 + .9))
        put(im, timg(tt[:n] if n else ' ', font('ExtraBold', 54), IVO, 640, align='left'), 400, y + 30, 'tl')
        tti_h = timg(tt, font('ExtraBold', 54), IVO, 640, align='left').height
        put(im, timg(ss, font('Medium', 36), SOFT, 640, align='left'), 400, y + 40 + tti_h, 'tl', alpha=seg(t, t0 + .9, t0 + 1.3))
    i_footer(im, c); return im

def b_gain(t, c):
    im = b_bg(c); d = ImageDraw.Draw(im)
    put(im, timg(c['gain_title'], font('Bold', 46), GOLD, 900), W / 2, 330, alpha=seg(t, 0, .3))
    put(im, timg(c['gain_line'], font('Black', 82), IVO, 900, lh=1.1), W / 2, 560, alpha=seg(t, .1, .6), scale=1.08 - .08 * eo(seg(t, .1, .6)))
    for i, lab in enumerate(c['gain']):
        p = seg(t, .8 + i * .3, 1.2 + i * .3); y = 900 + i * 170
        if p <= 0: continue
        s = back(p) if p < 1 else 1
        w = 760 * s; d.rounded_rectangle((W / 2 - w / 2, y, W / 2 + w / 2, y + 120), 60, fill=(20, 44, 78), outline=GOLD, width=3)
        put(im, timg(lab, font('Bold', 50), IVO, 700), W / 2, y + 60, alpha=p)
    i_footer(im, c); return im

def b_core(t, c):
    im = b_bg(c); d = ImageDraw.Draw(im)
    f = font('Black', 88); words = c['core'].split(' '); lines = wrap(c['core'], f, 900); st = int(88 * 1.22)
    y0 = 880 - st * len(lines) / 2; k = 0
    for li, l in enumerate(lines):
        ws = l.split(' '); lw = _D.textlength(l, font=f); x = (W - lw) / 2
        for w_ in ws:
            q = eo(seg(t, .1 + k * .12, .4 + k * .12)); k += 1
            col = GOLD if w_.strip('.,').lower() in c.get('core_gold', []) else IVO
            if q > 0: put(im, timg(w_, f, col, 1000), x, y0 + li * st + 20 * (1 - q), 'tl', alpha=q)
            x += _D.textlength(w_ + ' ', font=f)
    i_footer(im, c); return im

def b_cta(t, c):
    c2 = dict(c); c2['bgstyle'] = 'big'; return k_cta(t, c2)

INVESTOR_BIG = [(b_open, 4.2, 'open'), (b_ctx, 5.4, 'ctx'), (b_steps, 8.6, 'steps'), (b_gain, 3.6, 'gain'), (b_core, 3.6, 'core'), (b_cta, 4.6, 'cta')]

MODELS = {'ALERTE': ALERTE, 'SOLUTION': SOLUTION, 'PREUVE': PREUVE, 'INVESTOR': INVESTOR, 'INVESTOR_DL': INVESTOR_DL,
          'INVESTOR_Q': INVESTOR_Q, 'ALERTE_LAW': ALERTE_LAW, 'SOLUTION_SPLIT': SOLUTION_SPLIT, 'INVESTOR_DL2': INVESTOR_DL2,
          'INVESTOR_ROUTE': INVESTOR_ROUTE, 'INVESTOR_BIG': INVESTOR_BIG}

def build(c):
    scenes = MODELS[c['model']]
    fade = 4 if c['model'].startswith('ALERTE') else (8 if c['model'].startswith('INVESTOR') else 10)
    hold = c.get('hold', 1.0)
    total = sum(dur * hold for _, dur, _ in scenes)
    silent = c['out'][:-4] + '.silent.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    prev_last = None
    for idx, (fn, dur, _) in enumerate(scenes):
        n = int(round(dur * hold * FPS))
        for f in range(n):
            t = f / FPS / c.get('slow', 1.0)
            fr = fn(t, c).convert('RGB')
            # thin progress bar (gold) keeps the 'anticipation' rule
            dd = ImageDraw.Draw(fr); done = (sum(s[1] * hold for s in scenes[:idx]) + f / FPS) / total
            dd.rectangle((0, 0, W, 10), fill=(40, 60, 90) if c['model'].startswith(('ALERTE', 'INVESTOR')) else LINE); dd.rectangle((0, 0, int(W * done), 10), fill=GOLD)
            if prev_last is not None and f < fade: fr = Image.blend(prev_last, fr, (f + 1) / (fade + 1))
            p.stdin.write(fr.tobytes())
            if f == n - 1: prev_last = fr
    p.stdin.close()
    if p.wait(): raise SystemExit('ffmpeg failed')
    music = os.path.join(HERE, c['music'])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', music, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', 'afade=t=in:st=0:d=0.4,afade=t=out:st=%.2f:d=1.5' % (total - 1.5), '-c:a', 'aac', '-b:a', '192k', '-ar', '44100',
                    '-shortest', '-movflags', '+faststart', c['out']], check=True)
    os.remove(silent)

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':   # preview: python3 make_varied.py cfg.json frames
        for c in cfg:
            scenes = MODELS[c['model']]
            for fn, dur, k in scenes:
                fn(dur * .95, c).convert('RGB').save(c['out'][:-4] + f'_{k}.png')
                if k in ('open', 'myth'): fn(0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
        sys.exit()
    for c in cfg: build(c); print('ok', c['out'])
