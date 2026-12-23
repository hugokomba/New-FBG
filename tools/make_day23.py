"""Runner of 23/12/2026 (rotation VARIER LES VIDEOS).
  ALERTE_ROUTE  (make_day16) : news, opening (h) route drawn between two pins, giant figure, stamped notice, known/unknown/to do.
  SOLUTION_SIGN (new)        : promo, opening (d) concrete scene: the time in big type, a shop front drawn in simple shapes whose
                               sign carries a placeholder name ('YOUR NAME'), a red '?' tag swings on the sign; then tiles that pop
                               (sign / truck / app), vertical frise checklist turning green, 'where the two banks differ' card,
                               team cards, gold CTA band. Background: ivory with a discreet brick-course pattern on the lower third.
  Investor and PREUVE configs (key 'scenes') are rendered with make_invest.build (q_open (a), law_open (c), myth_open (g)).
Usage: python3 make_day23.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese)
"""
import json, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import W, H, IVORY, NAVY, GOLD, RED, LINE, WHITE, font, seg, eo, back, timg, put, footer
import make_day08 as d8
import make_day16  # registers ALERTE_ROUTE
from make_daily import q_team
from make_varied import s_cta

def sg_bg():
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for r, y in enumerate(range(H - 470, H - 200, 60)):          # brick courses, lower third
        off = 0 if r % 2 == 0 else 90
        d.line((0, y, W, y), fill=LINE, width=2)
        for x in range(-off, W, 180): d.line((x, y, x, y + 60), fill=LINE, width=2)
    return im, d

d8.d_bg = sg_bg   # tiles / frise / warn screens share today's background

def shop(im, d, cx, cy, p, c, t):
    w, h = 760, 560
    x0, y0 = cx - w / 2, cy - h / 2 + 70 * (1 - p)
    d.rectangle((x0, y0 + 170, x0 + w, y0 + h), fill=WHITE, outline=NAVY, width=8)            # wall
    for k in range(7):                                                                         # awning stripes
        col = GOLD if k % 2 == 0 else NAVY
        d.polygon([(x0 + k * w / 7, y0 + 170), (x0 + (k + 1) * w / 7, y0 + 170),
                   (x0 + (k + 1) * w / 7 + 6, y0 + 240), (x0 + k * w / 7 + 6, y0 + 240)], fill=col)
    d.rounded_rectangle((x0 + 40, y0, x0 + w - 40, y0 + 150), 18, fill=NAVY)                 # sign board
    put(im, timg(c['sign_name'], font('Black', 78), WHITE, w - 140), cx, y0 + 75)
    d.rectangle((x0 + 90, y0 + 300, x0 + 330, y0 + h), fill=(214, 222, 232), outline=NAVY, width=6)   # door
    d.rectangle((x0 + 400, y0 + 300, x0 + w - 70, y0 + 470), fill=(214, 222, 232), outline=NAVY, width=6)  # window
    q = eo(seg(t, 1.4, 1.9))                                                                   # red '?' tag on the sign
    if q > 0:
        ang = 14 * (1 - q) * (1 if int(t * 6) % 2 else -1)
        tag = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
        td.ellipse((5, 5, 165, 165), fill=RED)
        tg = timg('?', font('Black', 120), WHITE, 160); tag.alpha_composite(tg, (int(85 - tg.width / 2), int(85 - tg.height / 2)))
        tag = tag.rotate(ang, resample=Image.BICUBIC)
        im.alpha_composite(tag, (int(x0 + w - 130), int(y0 - 70)))

def sg_open(t, c):
    im, d = sg_bg()
    put(im, timg(c['scene_time'], font('Black', 104), NAVY, 960), W / 2, 220)                 # frame 1
    put(im, timg(c['scene_what'], font('ExtraBold', 56), GOLD, 960), W / 2, 350, alpha=seg(t, .2, .5))
    shop(im, d, W / 2, 790, eo(seg(t, .2, .8)), c, t)
    q = eo(seg(t, 2.0, 2.5))
    put(im, timg(c['pain1'], font('ExtraBold', 64), NAVY, 940), W / 2, 1250, alpha=q)
    r = eo(seg(t, 2.8, 3.3))
    put(im, timg(c['pain2'], font('Black', 80), RED, 940), W / 2, 1385, alpha=r, scale=1.12 - .12 * r)
    footer(im, c, False); return im

SOLUTION_SIGN = [(sg_open, 4.8, 'open'), (d8.d_tiles, 3.2, 'ctx'), (d8.d_frise, 8.4, 'steps'), (d8.d_warn, 3.4, 'warn'),
                 (q_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]
mv.MODELS.update({'SOLUTION_SIGN': SOLUTION_SIGN})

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
