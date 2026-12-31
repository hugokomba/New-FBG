"""Constructions added 31/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_day13.py / make_day26.py.
  ALERTE_PAY     : news, opening (b) giant figure '+2%' in a red ring (make_day13 b_open) on a NEW navy background with
                   faint concentric rings; NEW payslip screen (a white payslip drawn line by line: gross pay, AMO employer
                   share in red, employee share withheld, paid to the fund); start-date clock bar with an unknown end
                   (make_day13 b_clock); ticket checklist (make_day13 b_checks); CTA with keyword.
  SOLUTION_CHAIN : promo, opening (g) myth struck in red then reality (make_varied p_myth) on a NEW ivory background with
                   gold corner brackets; law card (make_day13 c_rule); NEW checklist 'chain': a COMPANY box at the top,
                   a HOLDING box at the bottom, three step cards linked by a gold line that fills down, each card ticking
                   green; team cards; gold CTA band with the keyword (make_day26 s_cta_fit).
  Investors      : investor configs ('scenes') go to make_invest (gain_checks from make_day30 is registered on import).
Usage: python3 make_day31.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese)
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import W, H, IVORY, NAVY, GOLD, RED, GREEN, LINE, WHITE, GREY, LGREY, font, seg, eo, back, timg, put, footer, sub, check
import make_day13 as d13
from make_day26 import s_cta_fit
from make_day28 import with_bg
import make_daily
import make_invest as mi
import make_day30  # noqa: F401  registers gain_checks / scene_pass in make_invest

# ---------------- backgrounds ----------------
def rings_navy():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    for r in range(160, 1500, 130):
        d.ellipse((W + 80 - r, -120 - r, W + 80 + r, -120 + r), outline=(17, 39, 69), width=3)
    return im, d

def corners_ivory():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    C = (228, 210, 150); L = 120; w = 6
    for (x, y, sx, sy) in ((60, 60, 1, 1), (W - 60, 60, -1, 1), (60, H - 230, 1, -1), (W - 60, H - 230, -1, -1)):
        d.line((x, y, x + sx * L, y), fill=C, width=w); d.line((x, y, x, y + sy * L), fill=C, width=w)
    return im, d
def corners_ivory1(c=None): return corners_ivory()[0]

# ---------------- news · payslip screen ----------------
def slip(t, c):
    im, d = rings_navy(); d13.kick(im, c)
    put(im, timg(c['slip_title'], font('ExtraBold', 62), WHITE, 940), W / 2, 290, alpha=seg(t, 0, .3))
    p = eo(seg(t, .1, .6)); x0, x1 = 120, W - 120; y0 = 400 + 60 * (1 - p); y1 = y0 + 860
    d.rounded_rectangle((x0 + 14, y0 + 14, x1 + 14, y1 + 14), 22, fill=(6, 18, 36))
    d.rounded_rectangle((x0, y0, x1, y1), 22, fill=WHITE)
    hi = timg(c['slip_head'], font('Black', 44), NAVY, 760, align='left'); hb = max(110, hi.height + 50)
    d.rectangle((x0, y0, x1, y0 + hb), fill=(232, 236, 242))
    put(im, hi, x0 + 50, y0 + hb / 2 - hi.height / 2 + 4, 'tl')
    y0 += hb - 110
    rows = c['slip_rows']                       # [label, value, colour key]
    cols = {'n': NAVY, 'r': RED, 'g': GOLD, 'k': GREEN}
    for i, (lab, val, ck) in enumerate(rows):
        q = eo(seg(t, .6 + i * .55, 1.0 + i * .55))
        if q <= 0: continue
        y = y0 + 170 + i * 165
        col = cols[ck]
        li = timg(lab, font('Bold', 42), col if ck != 'n' else NAVY, 520, align='left')
        put(im, li, x0 + 50 + 40 * (1 - q), y + 40 - li.height / 2, 'tl', alpha=q)
        vi = timg(val, font('Black', 58), col, 300, align='right')
        put(im, vi, x1 - 50 - vi.width, y + 40 - vi.height / 2, 'tl', alpha=q)
        if i < len(rows) - 1: d.line((x0 + 50, y + 115, x1 - 50, y + 115), fill=LINE, width=3)
        if ck == 'r':
            d.rectangle((x0, y - 10, x0 + 12, y + 90), fill=RED)
    put(im, timg(c['src'], font('Medium', 30), LGREY, 880), W / 2, 1420, alpha=seg(t, 2.6, 3.0))
    sub(im, c, 'slip', t); footer(im, c, True); return im

ALERTE_PAY = [(with_bg(d13.b_open, d13, 'b_bg', rings_navy), 4.6, 'open'), (slip, 5.2, 'slip'),
              (with_bg(d13.b_clock, d13, 'b_bg', rings_navy), 4.0, 'clock'),
              (with_bg(d13.b_checks, d13, 'b_bg', rings_navy), 6.6, 'checks'), (mv.a_cta, 4.2, 'cta')]

# ---------------- promo · chain checklist ----------------
def ch_steps(t, c):
    im, d = corners_ivory()
    put(im, timg(c['steps_title'], font('ExtraBold', 60), NAVY, 940), W / 2, 230, alpha=seg(t, 0, .4))
    def box(y, text, fill, fg):
        f = font('Black', 44); w = d.textlength(text, font=f) + 90
        d.rounded_rectangle((W / 2 - w / 2, y - 45, W / 2 + w / 2, y + 45), 45, fill=fill)
        d.text((W / 2 - d.textlength(text, font=f) / 2, y - 28), text, font=f, fill=fg)
    yt, yb = 380, 1500
    per = 2.5
    fill = clamp = max(0., min(1., (t - .3) / (per * 3)))
    d.line((W / 2, yt, W / 2, yb), fill=LINE, width=10)
    d.line((W / 2, yt, W / 2, yt + (yb - yt) * fill), fill=GOLD, width=10)
    box(yt, c['top_box'], NAVY, WHITE)
    box(yb, c['bot_box'], GOLD if fill >= 1 else LINE, NAVY)
    for i, (tt, ss) in enumerate(c['steps']):
        t0 = .3 + i * per; p = eo(seg(t, t0, t0 + .5)); y = 520 + i * 320
        if p <= 0: continue
        dx = (1 if i % 2 == 0 else -1) * 160 * (1 - p)
        d.rounded_rectangle((110 + dx, y, W - 110 + dx, y + 260), 26, fill=WHITE, outline=GOLD if seg(t, t0 + 1.3, t0 + 1.7) <= 0 else GREEN, width=4)
        ok = seg(t, t0 + 1.3, t0 + 1.7)
        if ok > 0: check(d, 200 + dx, y + 130, 52, ok)
        else:
            d.ellipse((148 + dx, y + 78, 252 + dx, y + 182), fill=WHITE, outline=NAVY, width=6)
            put(im, timg(str(i + 1), font('Black', 56), NAVY, 100), 200 + dx, y + 128)
        ti = timg(tt, font('ExtraBold', 46), NAVY, 640, align='left'); si = timg(ss, font('Medium', 36), GREY, 640, align='left')
        yy = y + 130 - (ti.height + 10 + si.height) / 2
        put(im, ti, 290 + dx, yy, 'tl', alpha=p); put(im, si, 290 + dx, yy + ti.height + 10, 'tl', alpha=seg(t, t0 + .3, t0 + .7))
    footer(im, c, False); return im

SOLUTION_CHAIN = [(with_bg(mv.p_myth, mv, 'p_bg', corners_ivory1), 5.0, 'open'), (with_bg(d13.c_rule, d13, 'iv', corners_ivory), 3.6, 'rule'),
                  (ch_steps, 8.4, 'steps'), (with_bg(d13.t_team, d13, 'q_bg', corners_ivory), 3.0, 'team'),
                  (with_bg(s_cta_fit, mv, 's_bg', corners_ivory1), 4.4, 'cta')]
mv.MODELS.update({'ALERTE_PAY': ALERTE_PAY, 'SOLUTION_CHAIN': SOLUTION_CHAIN})

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    inv = 'scenes' in cfg[0]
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
