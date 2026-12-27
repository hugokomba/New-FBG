"""Constructions added 27/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_day20.py / make_day26.py.
  ALERTE_CLOCK (make_day20) reused for the news: opening (e) tear-off calendar counting down, country card, two-stop
                 vertical timeline, three tiles in a 2 + 1 grid, CTA with keyword.
  SOLUTION_BID : opening (d) concrete scene: the time in big type from frame 1 ('Friday, 4 pm'), a bid folder drawn in simple
                 shapes, its pages sliding in, a red stamp that drops and swings ('FRONT?'); then a law screen typed letter by
                 letter (make_varied s_law), the checklist as a vertical frise turning green (make_varied s_steps), team cards
                 with logos (make_daily q_team), gold CTA band whose keyword fits the width (make_day26 s_cta_fit).
                 Background: ivory with a discreet square grid (graph paper).
Usage: python3 make_day27.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese; investor configs go to make_invest)
"""
import json, math, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import W, H, IVORY, NAVY, GOLD, RED, LINE, WHITE, GREY, font, seg, eo, back, timg, put, footer
import make_day20  # registers ALERTE_CLOCK through mv.MODELS below
from make_day20 import ALERTE_CLOCK
from make_daily import q_team
from make_day26 import s_cta_fit

GRID = (236, 231, 219)
def bid_bg(c=None):
    im = Image.new('RGBA', (W, H), IVORY + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    return im

def folder(im, d, cx, cy, p, t, c):
    w, h = 640, 470; x0 = cx - w / 2; y0 = cy - h / 2 + 80 * (1 - p)
    d.rounded_rectangle((x0 + 16, y0 + 16, x0 + w + 16, y0 + h + 16), 26, fill=(215, 208, 192))
    d.polygon([(x0, y0 + 40), (x0 + 230, y0 + 40), (x0 + 270, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=NAVY)
    for k in range(3):                                                         # pages sliding out of the folder
        q = eo(seg(t, .5 + k * .25, 1.0 + k * .25))
        if q <= 0: continue
        py = y0 + 70 - 90 * q - k * 18
        d.rectangle((x0 + 60 + k * 22, py, x0 + w - 80 + k * 22, py + 260), fill=WHITE, outline=LINE, width=3)
        for j in range(4): d.rectangle((x0 + 100 + k * 22, py + 50 + j * 46, x0 + w - 160 + k * 22 - j * 40, py + 62 + j * 46), fill=LINE)
    d.rounded_rectangle((x0, y0 + 150, x0 + w, y0 + h), 22, fill=NAVY)
    put(im, timg(c['folder_label'], font('Black', 60), WHITE, w - 80), cx, y0 + 310)
    d.rectangle((cx - 120, y0 + 370, cx + 120, y0 + 378), fill=GOLD)
    q = seg(t, 1.6, 2.1)                                                       # red stamp drops and swings
    if q > 0:
        sc = 1.6 - .6 * (back(q) if q < 1 else 1)
        ang = -12 + 6 * math.sin(t * 7) * max(0., 1 - (t - 2.1) / 1.2) if t > 2.1 else -12
        ti = timg(c['stamp'], font('Black', 76), RED, 520)
        st = Image.new('RGBA', (ti.width + 80, ti.height + 60), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((4, 4, st.width - 4, st.height - 4), 18, outline=RED, width=8)
        st.alpha_composite(ti, (40, 30))
        st = st.resize((max(1, int(st.width * sc)), max(1, int(st.height * sc)))).rotate(ang, resample=Image.BICUBIC, expand=True)
        a = st.split()[3].point(lambda v: int(v * min(1., q * 1.5))); st.putalpha(a)
        im.alpha_composite(st, (int(cx + 110 - st.width / 2), int(y0 + 120 - st.height / 2)))

def bid_open(t, c):
    im = bid_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['scene_time'], font('Black', 110), NAVY, 960), W / 2, 230)                 # frame 1
    put(im, timg(c['scene_what'], font('ExtraBold', 58), GOLD, 960), W / 2, 365, alpha=seg(t, .2, .5))
    folder(im, d, W / 2, 800, eo(seg(t, .1, .7)), t, c)
    q = eo(seg(t, 2.3, 2.8))
    put(im, timg(c['pain1'], font('ExtraBold', 60), NAVY, 940, lh=1.1), W / 2, 1250, alpha=q)
    r = eo(seg(t, 3.0, 3.5))
    put(im, timg(c['pain2'], font('Black', 84), RED, 960), W / 2, 1420, alpha=r, scale=1.1 - .1 * r)
    footer(im, c, False); return im

def bid_wrap(fn):
    """same screens on today's graph-paper background"""
    def g(t, c):
        old = mv.s_bg; mv.s_bg = bid_bg
        try: return fn(t, c)
        finally: mv.s_bg = old
    return g

SOLUTION_BID = [(bid_open, 4.8, 'open'), (bid_wrap(mv.s_law), 3.4, 'law'), (bid_wrap(mv.s_steps), 8.6, 'steps'),
                (q_team, 3.0, 'team'), (bid_wrap(s_cta_fit), 4.4, 'cta')]
mv.MODELS.update({'SOLUTION_BID': SOLUTION_BID, 'ALERTE_CLOCK': ALERTE_CLOCK})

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
