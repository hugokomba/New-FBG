"""Constructions added 21/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_day14.py / make_invest.py.
  SOLUTION_MYTH : opening (g) myth card struck through in red, reality card sliding up (ivory, dotted background);
                  'legal clock' screen: horizontal bar 0 -> 2 years (navy) -> +2 years waiver (dashed gold) -> 4 years max (red marker);
                  checklist as stacked white cards whose numbers turn into green ticks; team cards with logos; gold CTA band.
  ALERTE_Q (make_day14) is re-registered here for the news video (opening (a) direct question, pills + red stamp).
Usage: python3 make_day21.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese)
A config with a 'scenes' key is rendered with make_invest.build (investor videos), otherwise with make_varied.build.
"""
import json, sys
from PIL import ImageDraw
import make_varied as mv
from make_varied import (W, H, NAVY, GOLD, GREEN, RED, GREY, LINE, WHITE, font, seg, eo, back, timg, put, footer, s_cta,
                         p_bg, p_myth, p_cards)
from make_daily import q_team
import make_day14  # registers ALERTE_Q

def y_clock(t, c):
    im = p_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['clock_kicker'], font('Black', 40), GOLD, 900), W / 2, 300, alpha=seg(t, 0, .3))
    put(im, timg(c['clock_title'], font('Black', 70), NAVY, 920, lh=1.1), W / 2, 430, alpha=seg(t, 0, .4))
    x0, x1, y = 120, W - 120, 860; xm = (x0 + x1) / 2
    d.rounded_rectangle((x0, y - 22, x1, y + 22), 22, fill=LINE)
    p = eo(seg(t, .4, 1.4))                                           # 0 -> 2 years, navy
    if p > 0: d.rounded_rectangle((x0, y - 22, x0 + (xm - x0) * p, y + 22), 22, fill=NAVY)
    q = eo(seg(t, 1.6, 2.6))                                          # +2 years, dashed gold
    if q > 0:
        xx = xm
        end = xm + (x1 - xm) * q
        while xx + 6 < end:
            e2 = min(xx + 46, end)
            if e2 - (xx + 6) >= 4: d.rounded_rectangle((xx + 6, y - 18, e2, y + 18), min(10, (e2 - xx - 6) / 2), fill=GOLD)
            xx += 56
    for i, (x, top, bot, col, t0) in enumerate([(x0, c['clk'][0][0], c['clk'][0][1], NAVY, .2),
                                                 (xm, c['clk'][1][0], c['clk'][1][1], NAVY, 1.3),
                                                 (x1, c['clk'][2][0], c['clk'][2][1], RED, 2.5)]):
        r = seg(t, t0, t0 + .3)
        if r <= 0: continue
        rr = 34 * (back(r) if r < 1 else 1); d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=col, outline=WHITE, width=6)
        put(im, timg(top, font('Black', 54), col, 320), min(max(x, 190), W - 190), y - 110, alpha=r)
        put(im, timg(bot, font('SemiBold', 36), GREY, 300), min(max(x, 190), W - 190), y + 120, alpha=r)
    k = eo(seg(t, 2.6, 3.1))
    if k > 0:
        ti = timg(c['clock_line'], font('ExtraBold', 50), WHITE, 820)
        d.rounded_rectangle((100, 1190 + 30 * (1 - k), W - 100, 1190 + ti.height + 70 + 30 * (1 - k)), 24, fill=NAVY)
        put(im, ti, W / 2, 1190 + 35 + ti.height / 2 + 30 * (1 - k), alpha=k)
    put(im, timg(c['clock_src'], font('Medium', 30), GREY, 900), W / 2, 1540, alpha=seg(t, 2.9, 3.3))
    footer(im, c, False); return im

SOLUTION_MYTH = [(p_myth, 5.0, 'open'), (y_clock, 4.8, 'clock'), (p_cards, 9.0, 'steps'), (q_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]
mv.MODELS.update({'SOLUTION_MYTH': SOLUTION_MYTH})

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
