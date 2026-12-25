"""Constructions added 25/12/2026 (rotation VARIER LES VIDEOS), built on make_varied.py helpers.
  ALERTE_LEASE  : opening (c) highlighted summary of a law on an ivory document (red highlighter, red edge bar);
                  sober toll screen (no red, condolences first); one article per screen (big outlined numeral on the
                  left, article chip, text sliding up); 'today' list with ticked boxes; sober end screen WITHOUT keyword
                  (Kinshasa in mourning: no commercial call before 28/12, Strategist and Spy instruction).
  SOLUTION_PAPERS : opening (f) split screen (waiting / in writing) from make_varied, law card, checklist in one white
                  card, team cards with logos (make_day13), gold CTA band.
Chinese renders: VIDEO_LANG=ZH python3 make_day25.py cfg_zh.json
Usage: python3 make_day25.py config.json [frames|<name filter>]   (investor configs with 'scenes' go to make_invest)
"""
import json, sys
from PIL import Image, ImageDraw
import make_varied as mv
from make_varied import (W, H, IVORY, NAVY, NAVY2, GOLD, RED, GREY, LGREY, WHITE, font, seg, eo, back, timg, put,
                         footer, sub, check, l_open, l_docs, l_bg, m_open, m_law, m_check, s_cta)
from make_day13 import t_team

SOFTW = (200, 208, 222)

def e_toll(t, c):
    im = l_bg(); d = ImageDraw.Draw(im)
    put(im, timg(c['toll_pre'], font('ExtraBold', 66), WHITE, 900), W / 2, 420, alpha=seg(t, 0, .5))
    p = eo(seg(t, .5, 1.2))
    put(im, timg(c['toll_big'], font('Black', 132), WHITE, 980), W / 2, 790, alpha=p, scale=1.06 - .06 * p)
    w = 520 * eo(seg(t, 1.0, 1.5)); d.rectangle((W / 2 - w / 2, 1010, W / 2 + w / 2, 1016), fill=LGREY)
    put(im, timg(c['toll_note'], font('SemiBold', 46), SOFTW, 900), W / 2, 1120, alpha=seg(t, 1.2, 1.6))
    put(im, timg(c['toll_src'], font('Medium', 32), LGREY, 900), W / 2, 1400, alpha=seg(t, 1.6, 2.0))
    sub(im, c, 'toll', t); footer(im, c, True); return im

def e_point(k):
    def f(t, c):
        im = l_bg(); d = ImageDraw.Draw(im)
        num, art, title, note = c['points'][k]
        put(im, timg(c['pt_kicker'], font('Bold', 38), GOLD, 900, align='left'), 110, 300, 'tl', alpha=seg(t, 0, .3))
        p = eo(seg(t, 0, .5))
        nf = font('Black', 380); tw = d.textlength(num, font=nf)
        d.text((110, 380 - 30 * (1 - p)), num, font=nf, fill=NAVY, stroke_width=6, stroke_fill=(70, 95, 130))
        ai = timg(art, font('Black', 38), NAVY, 600)
        cx = 140 + tw + 60
        d.rounded_rectangle((cx, 520, cx + ai.width + 56, 520 + ai.height + 30), (ai.height + 30) // 2, fill=GOLD)
        put(im, ai, cx + 28, 535, 'tl')
        q = eo(seg(t, .3, .8))
        ti = timg(title, font('Black', 74), WHITE, 860, align='left', lh=1.12)
        put(im, ti, 110, 880 + 50 * (1 - q), 'tl', alpha=q)
        put(im, timg(note, font('Medium', 46), SOFTW, 860, align='left'), 110, 920 + ti.height, 'tl', alpha=seg(t, .9, 1.3))
        sub(im, c, 'pt%d' % (k + 1), t); footer(im, c, True); return im
    return f

def e_end(t, c):
    im = l_bg(); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, .6))
    put(im, timg(c['end_line'], font('Black', 88), WHITE, 900, lh=1.12), W / 2, 640 - 40 * (1 - p), alpha=p)
    w = 300 * eo(seg(t, .5, 1.0)); d.rectangle((W / 2 - w / 2, 860, W / 2 + w / 2, 868), fill=GOLD)
    put(im, timg(c['end_note'], font('SemiBold', 48), SOFTW, 900), W / 2, 1000, alpha=seg(t, .7, 1.1))
    put(im, timg('Smart Lawyer · First Business Group', font('ExtraBold', 52), WHITE, 960), W / 2, 1220, alpha=seg(t, 1.0, 1.4))
    put(im, timg('smartlawyer.cd · fbgroup.cd', font('Bold', 54), GOLD, 960), W / 2, 1320, alpha=seg(t, 1.2, 1.6))
    sub(im, c, 'end', t); footer(im, c, True); return im

ALERTE_LEASE = [(l_open, 5.2, 'open'), (e_toll, 3.8, 'toll'), (e_point(0), 3.4, 'pt1'), (e_point(1), 3.6, 'pt2'),
                (e_point(2), 3.4, 'pt3'), (l_docs, 5.4, 'docs'), (e_end, 3.6, 'end')]
SOLUTION_PAPERS = [(m_open, 4.6, 'open'), (m_law, 3.0, 'law'), (m_check, 9.0, 'steps'), (t_team, 3.0, 'team'), (s_cta, 4.4, 'cta')]
mv.MODELS.update({'ALERTE_LEASE': ALERTE_LEASE, 'SOLUTION_PAPERS': SOLUTION_PAPERS})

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
