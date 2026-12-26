"""Constructions added 26/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py / make_day13.py / make_day25.py.
  ALERTE_HOLD  : opening (b) giant figure '180' in a red ring (make_day13 b_open), decision card with red side bar,
                 one requirement per screen (big outlined numeral + gold chip, make_day25 e_point), sober question screen,
                 CTA with keyword.
  SOLUTION_DIGI : opening (g) myth card struck in red then reality card (make_varied p_myth, dotted ivory), law card with
                 gold edge sliding in (make_day13 c_rule), checklist as a horizontal stepper turning to green ticks
                 (make_day13 c_steps), team cards with logos, gold CTA band.
Chinese renders: VIDEO_LANG=ZH python3 make_day26.py cfg_zh.json
Usage: python3 make_day26.py config.json [frames|<name filter>]   (investor configs with 'scenes' go to make_invest)
"""
import json, sys
import make_varied as mv
from make_varied import a_cta, s_cta, p_myth
from make_day13 import b_open, b_decision, c_rule, c_steps, t_team
from make_day25 import e_point, e_end

def s_cta_fit(t, c):
    """s_cta with the keyword shrunk to fit the width (long FR keywords such as NUMERIQUE)."""
    from make_varied import timg, put, font, seg, back, footer, s_bg, NAVY, GREY, GOLD, W
    from PIL import ImageDraw
    import math
    im = s_bg(c); d = ImageDraw.Draw(im)
    p = mv.eo(seg(t, 0, .5))
    d.rectangle((0, 420, W, 420 + 520 * p), fill=GOLD)
    put(im, timg(c['cta_pre'], font('Bold', 50), NAVY, 900), W / 2, 520, alpha=seg(t, .3, .6))
    fs = 190
    while fs > 90 and timg(c['cta_kw'], font('Black', fs), NAVY, 3000).width > 940: fs -= 6
    q = seg(t, .4, .8)
    put(im, timg(c['cta_kw'], font('Black', fs), NAVY, 1000), W / 2, 720, scale=back(q) if q < 1 else 1 + .02 * math.sin(t * 5), alpha=q)
    put(im, timg(c['cta_line'], font('ExtraBold', 60), NAVY, 940), W / 2, 1080, alpha=seg(t, .8, 1.1))
    put(im, timg(c['cta_price'], font('Medium', 44), GREY, 940), W / 2, 1170, alpha=seg(t, 1.0, 1.3))
    put(im, timg('smartlawyer.cd · fbgroup.cd', font('Bold', 54), NAVY, 960), W / 2, 1320, alpha=seg(t, 1.2, 1.5))
    footer(im, c, False); return im

ALERTE_HOLD = [(b_open, 4.6, 'open'), (b_decision, 3.8, 'decision'), (e_point(0), 3.2, 'pt1'), (e_point(1), 3.6, 'pt2'),
               (e_point(2), 3.4, 'pt3'), (e_end, 3.4, 'end'), (a_cta, 4.2, 'cta')]
SOLUTION_DIGI = [(p_myth, 5.0, 'open'), (c_rule, 3.4, 'rule'), (c_steps, 8.4, 'steps'), (t_team, 3.0, 'team'), (s_cta_fit, 4.4, 'cta')]
mv.MODELS.update({'ALERTE_HOLD': ALERTE_HOLD, 'SOLUTION_DIGI': SOLUTION_DIGI})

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
