"""Animated promo with anticipation hooks (real motion, every frame drawn).
Usage: python3 make_motion.py config.json   (list of {lang texts..., out})
Scenes: open loop (contract + STOP stamp) > pain hook (magnifier) > teaser (3 mystery boxes)
> content (6-month timeline) > points 1-2 (unlock) > teaser #3 (lock + key) > point 3 (merge) > CTA (typed comment).
"""
import json, math, os, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = '/usr/share/fonts/opentype/inter/'
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + f'Inter-{w}.otf', s)
    return _fc[k]

IVORY = (247, 244, 236); NAVY = (11, 31, 58); GOLD = (201, 162, 39); GREEN = (30, 132, 73)
RED = (196, 40, 40); GREY = (120, 128, 140); LINE = (225, 219, 204); WHITE = (255, 255, 255)

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def ease_out(x): return 1 - (1 - x) ** 3
def ease_in_out(x): return 3 * x * x - 2 * x * x * x
def back(x, s=1.70158):
    x -= 1; return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, x): return a + (b - a) * x

def wrap(text, f, maxw):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

_tc = {}
def text_img(text, f, color, maxw=900, lh=1.15, align='center'):
    k = (text, id(f), color, maxw, align)
    if k in _tc: return _tc[k]
    lines = wrap(text, f, maxw) or [' ']
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    wmax = int(max(d.textlength(l, font=f) for l in lines)) + 8
    step = int(f.size * lh)
    im = Image.new('RGBA', (wmax, step * len(lines) + int(f.size * .35)), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (wmax - dd.textlength(l, font=f)) / 2 if align == 'center' else 0
        dd.text((x, i * step), l, font=f, fill=color)
    _tc[k] = im
    return im

def paste_c(base, im, cx, cy, scale=1., alpha=1.):
    if alpha <= 0 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if alpha < 1:
        a = im.getchannel('A').point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def paste_tl(base, im, x, y, alpha=1.):
    if alpha <= 0: return
    if alpha < 1:
        a = im.getchannel('A').point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (int(x), int(y)))

def typed(s, x):
    n = int(round(len(s) * clamp(x)))
    return s[:n]

def canvas(bg): return Image.new('RGBA', (W, H), bg + (255,))

def badge(im, c, dark):
    d = ImageDraw.Draw(im); bf = font('Bold', 34); t = c['badge']
    bw = d.textlength(t, font=bf) + 60
    d.rounded_rectangle(((W - bw) / 2, 110, (W + bw) / 2, 176), 33, outline=GOLD, width=3)
    d.text(((W - bw) / 2 + 30, 124), t, font=bf, fill=GOLD)

def footer(im, c, dark=False):
    d = ImageDraw.Draw(im); ff = font('Medium', 28)
    col = (150, 160, 180) if dark else GREY
    d.line((90, H - 175, W - 90, H - 175), fill=(40, 60, 90) if dark else LINE, width=2)
    for i, t in enumerate(['Smart Lawyer · First Business Group', c['disclaimer']]):
        d.text(((W - d.textlength(t, font=ff)) / 2, H - 150 + i * 44), t, font=ff, fill=col)

# ---------- reusable drawings ----------
def make_doc(c, w=640, h=820):
    im = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((18, 22, w + 12, h + 16), 26, fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, w, h), 26, fill=WHITE)
    d.text((60, 60), c['doc_title'], font=font('ExtraBold', 52), fill=NAVY)
    d.rectangle((60, 135, 180, 141), fill=GOLD)
    y = 190
    for i in range(9):
        ln = [520, 470, 540, 300, 510, 450, 530, 380, 260][i]
        d.rounded_rectangle((60, y, 60 + ln, y + 16), 8, fill=(222, 226, 233)); y += 46
    d.text((60, h - 210), c['doc_clause'], font=font('Bold', 30), fill=(150, 156, 168))
    d.line((60, h - 90, w - 200, h - 90), fill=(170, 176, 188), width=3)
    d.text((60, h - 78), c['doc_sign'], font=font('Medium', 26), fill=(170, 176, 188))
    return im

def make_stamp(text):
    f = font('Black', 120)
    d = ImageDraw.Draw(Image.new('L', (1, 1))); tw = d.textlength(text, font=f)
    im = Image.new('RGBA', (int(tw + 90), 210), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((6, 6, im.width - 6, im.height - 6), 22, outline=RED + (235,), width=12)
    dd.text((45, 30), text, font=f, fill=RED + (235,))
    return im.rotate(-14, expand=True, resample=Image.BICUBIC)

def pen(base, x, y):
    d = ImageDraw.Draw(base)
    # pen pointing down-left, tip at (x,y)
    pts = [(x, y), (x + 26, y - 22), (x + 190, y - 186), (x + 166, y - 210), (x + 2, y - 46)]
    d.polygon([(x, y), (x + 20, y - 46), (x + 46, y - 20)], fill=(40, 40, 40))
    d.polygon([(x + 20, y - 46), (x + 180, y - 206), (x + 206, y - 180), (x + 46, y - 20)], fill=GOLD)
    d.polygon([(x + 150, y - 176), (x + 180, y - 206), (x + 206, y - 180), (x + 176, y - 150)], fill=NAVY)

def check_mark(d, cx, cy, r, prog, col=GREEN):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    p1, p2, p3 = (cx - r * .45, cy + r * .02), (cx - r * .12, cy + r * .38), (cx + r * .52, cy - r * .36)
    if prog <= 0: return
    if prog < .4:
        k = prog / .4; d.line([p1, (lerp(p1[0], p2[0], k), lerp(p1[1], p2[1], k))], fill=WHITE, width=int(r * .24))
    else:
        k = (prog - .4) / .6
        d.line([p1, p2, (lerp(p2[0], p3[0], k), lerp(p2[1], p3[1], k))], fill=WHITE, width=int(r * .24), joint='curve')

def mystery_box(d, cx, cy, s, label='?', open_=0., col=GOLD, bg=NAVY):
    d.rounded_rectangle((cx - s, cy - s, cx + s, cy + s), int(s * .22), fill=col)
    d.rounded_rectangle((cx - s + 10, cy - s + 10, cx + s - 10, cy + s - 10), int(s * .18), outline=bg, width=5)
    f = font('Black', int(s * 1.1)); tw = d.textlength(label, font=f)
    d.text((cx - tw / 2, cy - s * .78), label, font=f, fill=bg)

def lock(d, cx, cy, s, open_):
    lift = open_ * s * .55
    d.arc((cx - s * .55, cy - s * 1.25 - lift, cx + s * .55, cy - s * .15 - lift), 180, 360, fill=GOLD, width=int(s * .2))
    d.line((cx - s * .55 + s * .1 - 2, cy - s * .7 - lift, cx - s * .55 + s * .1 - 2, cy - s * .35 - lift + (lift if open_ else 0)), fill=GOLD, width=int(s * .2))
    d.line((cx + s * .55 - s * .1 + 2, cy - s * .7 - lift, cx + s * .55 - s * .1 + 2, cy - s * .35 - lift), fill=GOLD, width=int(s * .2))
    d.rounded_rectangle((cx - s * .85, cy - s * .4, cx + s * .85, cy + s * .8), int(s * .18), fill=GOLD)
    d.ellipse((cx - s * .14, cy + s * .02, cx + s * .14, cy + s * .3), fill=NAVY)
    d.rectangle((cx - s * .05, cy + s * .2, cx + s * .05, cy + s * .55), fill=NAVY)

def key(d, x, y, s, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    d.ellipse((x - s * .35, y - s * .35, x + s * .35, y + s * .35), outline=WHITE, width=int(s * .14))
    d.line([P(s * .35, 0), P(s * 1.5, 0)], fill=WHITE, width=int(s * .16))
    d.line([P(s * 1.2, 0), P(s * 1.2, s * .3)], fill=WHITE, width=int(s * .14))
    d.line([P(s * 1.45, 0), P(s * 1.45, s * .3)], fill=WHITE, width=int(s * .14))

# ---------- scenes: each f(t, c, cache) -> RGBA image ----------
def sc_open(t, c, k):
    im = canvas(NAVY); badge(im, c, True)
    # headline slides down
    x = ease_out(seg(t, .05, .55))
    paste_c(im, text_img(c['pre_hook'], font('ExtraBold', 82), WHITE, 900), W / 2, lerp(200, 330, x), alpha=x)
    # document slides up
    y = lerp(H + 500, 1020, ease_out(seg(t, .1, .7)))
    shake = 0
    if 1.55 < t < 1.95: shake = 22 * (1 - seg(t, 1.55, 1.95)) * math.sin(t * 90)
    doc = k.setdefault('doc', make_doc(c))
    paste_c(im, doc, W / 2 + shake, y)
    dx0, dy0 = W / 2 - doc.width / 2 + shake, y - doc.height / 2
    sx, sy = dx0 + 70, dy0 + doc.height - 30 - 105
    d = ImageDraw.Draw(im)
    # signature squiggle
    sp = seg(t, 1.05, 1.55)
    if sp > 0:
        pts = [(sx + i * 6, sy - 18 * math.sin(i * .55) - 6 * math.sin(i * 1.7)) for i in range(int(55 * sp) + 1)]
        if len(pts) > 1: d.line(pts, fill=(30, 50, 120), width=6, joint='curve')
    # pen travels in then follows signature, flies away after stamp
    if t < 1.6:
        px = lerp(W + 250, sx, ease_out(seg(t, .5, 1.05))) + (55 * 6 * sp)
        py = lerp(sy - 500, sy, ease_out(seg(t, .5, 1.05))) - (18 * math.sin(55 * sp * .55) if sp > 0 else 0)
        pen(im, px, py)
    elif t < 2.1:
        q = ease_out(seg(t, 1.6, 2.1)); pen(im, lerp(sx + 330, W + 400, q), lerp(sy, sy - 600, q))
    # STOP stamp slams
    st = k.setdefault('stamp', make_stamp(c['stamp']))
    if t >= 1.5:
        s = lerp(2.4, 1.0, ease_out(seg(t, 1.5, 1.66)))
        paste_c(im, st, W / 2 + shake + 40, 1080, s, seg(t, 1.5, 1.6))
    # typed sub
    paste_c(im, text_img(typed(c['pre_sub'], seg(t, 1.9, 2.7)) or ' ', font('Bold', 56), GOLD, 900), W / 2, 1640)
    return im

def sc_pain(t, c, k):
    im = canvas(IVORY); badge(im, c, False)
    lines = c['hook_lines']  # 3 or 4 short lines
    y0 = 300
    for i, ln in enumerate(lines):
        a = .0 + i * .32
        p = seg(t, a, a + .35)
        col = RED if i == len(lines) - 1 else NAVY
        ti = text_img(ln, font('Black', 92), col, 980)
        paste_c(im, ti, W / 2, y0 + i * 112, back(p) if p < 1 else 1, p)
    # underline draws under last line
    d = ImageDraw.Draw(im)
    last = text_img(lines[-1], font('Black', 92), RED, 980)
    u = ease_out(seg(t, 1.3, 1.7)); uy = y0 + (len(lines) - 1) * 112 + 58
    if u > 0: d.rounded_rectangle((W / 2 - last.width / 2, uy, W / 2 - last.width / 2 + last.width * u, uy + 12), 6, fill=RED)
    # small doc with magnifier sweep
    doc = k.setdefault('doc_s', make_doc(c).resize((420, 540), Image.BILINEAR))
    dy = lerp(H + 300, 1180, ease_out(seg(t, .6, 1.1)))
    paste_c(im, doc, W / 2, dy)
    m = ease_in_out(seg(t, 1.2, 2.9))
    mx, my = lerp(W / 2 - 170, W / 2 + 150, m), dy - 60 + 90 * math.sin(m * math.pi)
    if m > .45:  # highlight the clause once passed
        hy = dy + 540 / 2 - 145
        d.rounded_rectangle((W / 2 - 180, hy - 6, W / 2 - 180 + 300 * ease_out(seg(m, .45, .7)), hy + 30), 8, fill=(196, 40, 40, 90))
    if t > 1.15:
        d.ellipse((mx - 95, my - 95, mx + 95, my + 95), outline=NAVY, width=16)
        d.ellipse((mx - 80, my - 80, mx + 80, my + 80), outline=(255, 255, 255, 120), width=4)
        d.line((mx + 66, my + 66, mx + 170, my + 170), fill=NAVY, width=30)
    if c.get('sub_hook'):
        paste_c(im, text_img(c['sub_hook'], font('Regular', 36), GREY, 900), W / 2, 1640, alpha=seg(t, 1.6, 2.0))
    footer(im, c)
    return im

def sc_tease(t, c, k):
    im = canvas(NAVY); badge(im, c, True); d = ImageDraw.Draw(im)
    p = seg(t, 0, .35)
    paste_c(im, text_img(c['tease'], font('ExtraBold', 84), WHITE, 900), W / 2, 380, back(p) if p < 1 else 1, p)
    for i in range(3):
        a = .35 + i * .18; q = seg(t, a, a + .4)
        cx = W / 2 + (i - 1) * 300
        cy = lerp(-200, 900, 1 - (1 - q) ** 2) if q < 1 else 900
        if q >= 1: cy -= 30 * max(0, math.sin((t - a - .4) * 14)) * math.exp(-(t - a - .4) * 5)
        if i == 2 and t > 1.2:
            cx += 10 * math.sin(t * 50) * (0.6 + 0.4 * math.sin(t * 6))
            g = int(60 + 50 * math.sin(t * 8))
            d.rounded_rectangle((cx - 140, cy - 140, cx + 140, cy + 140), 36, outline=GOLD + (g,), width=14)
        mystery_box(d, cx, cy, 115)
    paste_c(im, text_img(typed(c['tease_sub'], seg(t, 1.2, 2.2)) or ' ', font('Bold', 56), GOLD, 920), W / 2, 1180)
    if t > 1.2:  # arrow pointing to box 3
        ay = 1080 + 14 * math.sin(t * 9)
        d.polygon([(W / 2 + 300, ay - 40), (W / 2 + 270, ay + 5), (W / 2 + 330, ay + 5)], fill=GOLD)
    return im

def content_pie(im, d, t, c):
    cx, cy, r = W / 2, 820, 270
    fp = ease_in_out(seg(t, .5, 2.2)); pct = c['pie_pct']
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=LINE)
    if fp > 0: d.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * pct / 100 * fp + (8 if fp >= 1 else 0), fill=GOLD)
    d.ellipse((cx - r * .62, cy - r * .62, cx + r * .62, cy + r * .62), fill=IVORY)
    n = int(round(pct * fp)); lab = (c['pie_prefix'] if fp >= 1 else '') + f'{n}%'
    paste_c(im, text_img(lab, font('Black', 110), NAVY, 600), cx, cy - 10, 1 + .08 * math.sin(math.pi * seg(t, 2.2, 2.5)))
    paste_c(im, text_img(c['pie_label'], font('Bold', 40), GOLD, 360), cx, cy + 90, alpha=seg(t, 2.2, 2.5))

def content_date(im, d, t, c):
    cx, cy = W / 2, 820
    q = seg(t, .3, .8); y = lerp(cy - 700, cy, back(q) if q < 1 else 1)
    d.rounded_rectangle((cx - 230, y - 250, cx + 230, y + 250), 36, fill=WHITE, outline=LINE, width=4)
    d.rounded_rectangle((cx - 230, y - 250, cx + 230, y - 120), 36, fill=RED)
    d.rectangle((cx - 230, y - 160, cx + 230, y - 120), fill=RED)
    for rx in (cx - 120, cx + 120): d.rounded_rectangle((rx - 14, y - 280, rx + 14, y - 210), 10, fill=NAVY)
    ft = font('Bold', 52); m = c['date_month']
    d.text((cx - d.textlength(m, font=ft) / 2, y - 220), m, font=ft, fill=WHITE)
    fl = seg(t, .9, 1.9); day = c['date_day'] if fl >= 1 else str(1 + int(fl * 27) % 28)
    fd = font('Black', 190); d.text((cx - d.textlength(day, font=fd) / 2, y - 120), day, font=fd, fill=NAVY)
    fy = font('Bold', 46); yr = c['date_year']; d.text((cx - d.textlength(yr, font=fy) / 2, y + 150), yr, font=fy, fill=GREY)
    if t > 2.0:
        st = make_stamp(c['date_stamp']); paste_c(im, st, cx + 150, y + 335, lerp(1.8, .6, ease_out(seg(t, 2.0, 2.15))), seg(t, 2.0, 2.08))

def content_big(im, d, t, c):
    """Big number counting up (e.g. 17 countries) + label + optional red 'not' line."""
    cx, cy = W / 2, 780
    fp = ease_out(seg(t, .4, 1.8)); n = int(round(c['big_num'] * fp))
    pop = 1 + .1 * math.sin(math.pi * seg(t, 1.8, 2.1))
    d.ellipse((cx - 250, cy - 250, cx + 250, cy + 250), fill=WHITE, outline=GOLD, width=14)
    paste_c(im, text_img(str(n), font('Black', 230), NAVY, 480), cx, cy - 30, pop)
    paste_c(im, text_img(c['big_label'], font('Bold', 44), GOLD, 420), cx, cy + 130, alpha=seg(t, 1.8, 2.1))
    if c.get('big_not'):
        q = seg(t, 2.1, 2.3)
        paste_c(im, text_img(c['big_not'], font('Black', 64), RED, 900), cx, 1130, lerp(1.6, 1, ease_out(q)), q)

def sc_content(t, c, k):
    im = canvas(IVORY); badge(im, c, False); d = ImageDraw.Draw(im)
    p = seg(t, 0, .35)
    paste_c(im, text_img(c['content_title'], font('ExtraBold', 76), NAVY, 920), W / 2, 330, back(p) if p < 1 else 1, p)
    mode = c.get('content_mode', 'timeline')
    if mode != 'timeline':
        {'pie': content_pie, 'date': content_date, 'big': content_big}[mode](im, d, t, c)
        paste_c(im, text_img(c['content'], font('SemiBold', 50), NAVY, 900), W / 2, 1330, alpha=seg(t, 2.6, 3.0))
        paste_c(im, text_img(c['source'], font('Medium', 34), GREY, 900), W / 2, 1520, alpha=seg(t, 3.0, 3.3))
        footer(im, c)
        return im
    # timeline: year-end -> 6 months
    x0, x1, ty = 140, W - 140, 760
    d.rounded_rectangle((x0, ty - 14, x1, ty + 14), 14, fill=LINE)
    fp = ease_in_out(seg(t, .6, 2.4))
    d.rounded_rectangle((x0, ty - 14, x0 + (x1 - x0) * fp, ty + 14), 14, fill=GOLD)
    months = c['months']
    for i in range(7):
        x = x0 + (x1 - x0) * i / 6; on = fp >= i / 6 - 1e-6
        r = 26 if on else 20
        d.ellipse((x - r, ty - r, x + r, ty + r), fill=GOLD if on else WHITE, outline=GOLD, width=5)
        ft = font('Bold', 30); s = months[i]
        d.text((x - d.textlength(s, font=ft) / 2, ty + 48), s, font=ft, fill=NAVY if on else GREY)
    # flag at end
    fq = seg(t, 2.4, 2.75)
    if fq > 0:
        fx = x1; fy = lerp(ty - 400, ty - 40, back(fq) if fq < 1 else 1)
        d.line((fx, fy - 170, fx, fy), fill=NAVY, width=8)
        d.polygon([(fx, fy - 170), (fx - 150, fy - 135), (fx, fy - 100)], fill=RED)
    paste_c(im, text_img(c['six_label'], font('Black', 70), GOLD, 600), W / 2, 600, alpha=seg(t, 1.2, 1.6))
    # clock
    cx, cy, r = W / 2, 1060, 95
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=NAVY, width=12)
    a = -math.pi / 2 + fp * 2 * math.pi * 2
    d.line((cx, cy, cx + 70 * math.cos(a), cy + 70 * math.sin(a)), fill=RED, width=10)
    d.line((cx, cy, cx + 45 * math.cos(a / 12 - 1), cy + 45 * math.sin(a / 12 - 1)), fill=NAVY, width=12)
    paste_c(im, text_img(c['content'], font('SemiBold', 50), NAVY, 900), W / 2, 1330, alpha=seg(t, 2.6, 3.0))
    paste_c(im, text_img(c['source'], font('Medium', 34), GREY, 900), W / 2, 1520, alpha=seg(t, 3.0, 3.3))
    footer(im, c)
    return im

def steps_layout(im, c, t, states):
    """states: list of (mode, prog) per step, mode in 'locked','check'."""
    d = ImageDraw.Draw(im)
    paste_c(im, text_img(c['check_title'], font('ExtraBold', 64), NAVY, 920), W / 2, 330)
    for i, (mode, pr) in enumerate(states):
        y = 560 + i * 330
        cx = 190
        slide = ease_out(seg(pr, 0, .5)) if mode == 'check' else 1
        if mode == 'check':
            check_mark(d, cx, y, 70, seg(pr, .15, .6))
        else:
            sx = cx + (8 * math.sin(t * 40) if i == 2 else 0)
            d.ellipse((sx - 70, y - 70, sx + 70, y + 70), outline=LINE, width=6, fill=WHITE)
            lock(d, sx, y + 8, 38, 0)
        st = c['steps'][i]
        if mode == 'check':
            paste_tl(im, text_img(typed(st['t'], seg(pr, .2, .55)) or ' ', font('ExtraBold', 60), NAVY, 760, align='left'), 300 + 80 * (1 - slide), y - 62)
            paste_tl(im, text_img(st['s'], font('Medium', 38), GREY, 700, align='left'), 300, y + 14, alpha=seg(pr, .5, .75))
        else:
            paste_tl(im, text_img('? ? ?', font('ExtraBold', 60), (195, 198, 205), 760, align='left'), 300, y - 40)

def sc_points(t, c, k):
    im = canvas(IVORY); badge(im, c, False)
    s1 = ('check', seg(t, .1, 1.9)); s2 = ('check', seg(t, 2.0, 3.8)) if t >= 2.0 else ('locked', 0)
    steps_layout(im, c, t, [s1, s2, ('locked', 0)])
    footer(im, c)
    return im

def sc_tease3(t, c, k):
    im = canvas(NAVY); badge(im, c, True); d = ImageDraw.Draw(im)
    z = lerp(.6, 1.0, ease_out(seg(t, 0, .4)))
    paste_c(im, text_img(c['tease_3'], font('Black', 104), WHITE, 920), W / 2, 380, z, seg(t, 0, .3))
    op = ease_out(seg(t, 1.75, 2.05))
    sh = 0 if t > 1.6 else 14 * math.sin(t * 45)
    lock(d, W / 2 + sh, 930, 230, op)
    # key flies in and turns
    kq = ease_out(seg(t, .7, 1.4))
    kx, ky = lerp(W + 300, W / 2 + 30, kq), lerp(1500, 1010, kq)
    ang = lerp(-0.6, math.pi / 2 + .2, kq) + (math.pi / 2 * ease_out(seg(t, 1.45, 1.75)))
    if t < 2.0: key(d, kx, ky, 120, ang)
    paste_c(im, text_img(typed(c['tease_3_sub'], seg(t, .9, 1.9)) or ' ', font('Bold', 56), GOLD, 920), W / 2, 1450)
    if t > 2.05:  # flash
        fl = Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (1 - seg(t, 2.05, 2.4)) * .8)))
        im.alpha_composite(fl)
    return im

def sc_reveal(t, c, k):
    im = canvas(IVORY); badge(im, c, False); d = ImageDraw.Draw(im)
    p = seg(t, 0, .35)
    ti = text_img(c['steps'][2]['t'], font('Black', 96), NAVY, 940)
    paste_c(im, ti, W / 2, 260 + ti.height / 2, back(p) if p < 1 else 1, p)
    paste_c(im, text_img(c['steps'][2]['s'], font('Medium', 44), GREY, 900), W / 2, 300 + ti.height + 20, alpha=seg(t, .3, .6))
    m = ease_out(seg(t, .4, 1.3))
    lx, rx = lerp(-300, W / 2 - 255, m), lerp(W + 300, W / 2 + 255, m)
    cy = 900
    logos = k.setdefault('logos', [Image.open(os.path.join(HERE, 'logos', n)).convert('RGBA') for n in ('sl_logo.png', 'fbg_logo.png')])
    for x, lg, name, role in ((lx, logos[0], c['team'][0][0], c['team'][0][1]), (rx, logos[1], c['team'][1][0], c['team'][1][1])):
        d.ellipse((x - 170, cy - 170, x + 170, cy + 170), fill=WHITE, outline=GOLD, width=10)
        s = 220 / max(lg.size); li = lg.resize((int(lg.width * s), int(lg.height * s)), Image.BILINEAR)
        paste_c(im, li, x, cy)
        paste_c(im, text_img(name, font('ExtraBold', 40), NAVY, 470), x, cy + 230, alpha=seg(t, 1.2, 1.5))
        paste_c(im, text_img(role, font('Medium', 30), GOLD, 440), x, cy + 300, alpha=seg(t, 1.3, 1.6))
    # handshake spark at merge
    sp = seg(t, 1.25, 1.8)
    if 0 < sp < 1:
        for j in range(12):
            a = j * math.pi / 6; r = 40 + 200 * ease_out(sp)
            d.line((W / 2 + r * .6 * math.cos(a), cy + r * .6 * math.sin(a), W / 2 + r * math.cos(a), cy + r * math.sin(a)), fill=GOLD + (int(255 * (1 - sp)),), width=8)
    # all 3 ticks summary
    for i in range(3):
        q = seg(t, 2.0 + i * .25, 2.35 + i * .25)
        if q > 0:
            x = W / 2 + (i - 1) * 300; y = 1460
            check_mark(d, x - 110, y, 30, q)
            paste_tl(im, text_img(c['steps'][i]['short'], font('Bold', 30), NAVY, 220, align='left'), x - 72, y - 22, alpha=q)
    footer(im, c)
    return im

def sc_cta(t, c, k):
    im = canvas(GOLD); d = ImageDraw.Draw(im)
    pulse = 1 + .04 * math.sin(t * 7) * seg(t, .5, .8)
    p = seg(t, 0, .35)
    paste_c(im, text_img(c['cta_kw'], font('Black', 128), NAVY, 980), W / 2, 420, (back(p) if p < 1 else 1) * pulse, p)
    # comment box
    by = 800
    d.rounded_rectangle((110, by, W - 110, by + 150), 75, fill=WHITE)
    typ = typed(c.get('comment_kw', 'START'), seg(t, .6, 1.3))
    d.text((170, by + 40), typ or c['comment_ph'], font=font('Bold', 60) if typ else font('Medium', 48), fill=NAVY if typ else (170, 176, 188))
    if typ and int(t * 3) % 2 == 0 and t < 1.6:
        tx = 170 + d.textlength(typ, font=font('Bold', 60)); d.rectangle((tx + 6, by + 42, tx + 12, by + 110), fill=NAVY)
    bp = 1 - .15 * math.sin(math.pi * seg(t, 1.5, 1.75))
    r = 52 * bp; bx = W - 190
    d.ellipse((bx - r, by + 75 - r, bx + r, by + 75 + r), fill=NAVY)
    d.polygon([(bx - 18 * bp, by + 50), (bx + 26 * bp, by + 75), (bx - 18 * bp, by + 100)], fill=WHITE)
    # hearts float after sending
    if t > 1.75:
        rnd = random.Random(7)
        for j in range(9):
            st = 1.75 + j * .12; q = seg(t, st, st + 1.6)
            if 0 < q < 1:
                x = rnd.randint(200, W - 200) + 40 * math.sin(q * 6 + j); y = by - 20 - 260 * q; s = rnd.randint(22, 38)
                col = (RED if j % 2 else WHITE) + (int(255 * (1 - q)),)
                d.ellipse((x - s, y - s, x, y), fill=col); d.ellipse((x, y - s, x + s, y), fill=col)
                d.polygon([(x - s, y - s / 2), (x + s, y - s / 2), (x, y + s * .9)], fill=col)
    paste_c(im, text_img(c['cta_line'], font('ExtraBold', 60), NAVY, 940), W / 2, 1110, alpha=seg(t, 1.8, 2.1))
    paste_c(im, text_img(c['cta_price'], font('Medium', 42), NAVY, 940), W / 2, 1200, alpha=seg(t, 2.0, 2.3))
    paste_c(im, text_img('smartlawyer.cd · fbgroup.cd', font('Bold', 50), WHITE, 940), W / 2, 1350, alpha=seg(t, 2.2, 2.5))
    ff = font('Medium', 28); tt = c['disclaimer']
    d.text(((W - d.textlength(tt, font=ff)) / 2, H - 120), tt, font=ff, fill=NAVY)
    return im

SCENES = [(sc_open, 3.0), (sc_pain, 3.2), (sc_tease, 2.6), (sc_content, 4.0), (sc_points, 4.2),
          (sc_tease3, 2.4), (sc_reveal, 3.6), (sc_cta, 4.4)]
FADE = 6
# Reading pace (Hugo 04/12 19:04: 'a bit faster in reading, slow it'): animations play 1.3x slower
# and every scene stays on screen 1.45x longer, so text holds before the next scene.
SLOW_ANIM = float(os.environ.get('SLOW_ANIM', 1.3))
HOLD = float(os.environ.get('HOLD', 1.45))

def progress(im, frac, bg):
    d = ImageDraw.Draw(im)
    track = (40, 60, 90) if bg == NAVY else ((180, 140, 30) if bg == GOLD else LINE)
    d.rectangle((0, 0, W, 14), fill=track)
    d.rectangle((0, 0, int(W * frac), 14), fill=NAVY if bg == GOLD else GOLD)

BGS = [NAVY, IVORY, NAVY, IVORY, IVORY, NAVY, IVORY, GOLD]

def build(c, out, workdir):
    os.makedirs(workdir, exist_ok=True)
    total = sum(d * HOLD for _, d in SCENES); acc = 0; files = []; k = {}
    for idx, (fn, dur) in enumerate(SCENES):
        dur = dur * HOLD; n = int(round(dur * FPS)); tmp = os.path.join(workdir, f'_s{idx}.tmp.mp4'); fin = os.path.join(workdir, f's{idx}.mp4')
        prev = None
        if idx:
            pf, pd = SCENES[idx - 1]; prev = pf((pd * HOLD - 1 / FPS) / SLOW_ANIM, c, k).convert('RGB')
            progress_frac = (acc - 1 / FPS) / total
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                              '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                              '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        for f in range(n):
            t = f / FPS
            fr = fn(t / SLOW_ANIM, c, k).convert('RGB')
            progress(fr, (acc + t) / total, BGS[idx])
            if prev is not None and f < FADE:
                pv = prev.copy(); progress(pv, (acc + t) / total, BGS[idx - 1])
                fr = Image.blend(pv, fr, (f + 1) / (FADE + 1))
            p.stdin.write(fr.tobytes())
        p.stdin.close()
        if p.wait() != 0: raise SystemExit('ffmpeg failed on scene %d' % idx)
        os.replace(tmp, fin); files.append(fin); acc += dur
    lst = os.path.join(workdir, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
    silent = os.path.join(workdir, 'silent.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
    music = os.path.join(HERE, 'music_intro%d.wav' % (1 + sum(map(ord, os.path.basename(out))) % 2))
    tmpo = out[:-4] + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', music, '-map', '0:v', '-map', '1:a',
                    '-af', 'afade=t=in:st=0:d=0.3,afade=t=out:st=%.2f:d=1.5' % (total - 1.5), '-shortest',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmpo], check=True)
    os.replace(tmpo, out)

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if only == 'frames':
            k = {}
            for idx, ts in c.get('_frames', []):
                fn, _ = SCENES[idx]; fn(ts, c, k).convert('RGB').save(f"/tmp/frame_{c['lang']}_{idx}_{ts}.png")
            continue
        build(c, c['out'], '/tmp/motion_' + c['lang'])
        print('ok', c['out'])
