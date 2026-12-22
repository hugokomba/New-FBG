"""Runner of 22/12/2026 (rotation VARIER LES VIDEOS). No new scene: it registers existing constructions.
  ALERTE_BIG   (make_day13) : news, opening (b) giant date inside a red ring.
  SOLUTION_LAW (make_day14) : promo, opening (c) highlighted summary on a white document.
  Investor configs (key 'scenes') are rendered with make_invest.build: split_open (f) and dl_open (e, new 'dl_size').
Usage: python3 make_day22.py config.json [frames|<name filter>]   (VIDEO_LANG=ZH for Chinese)
"""
import json, sys
import make_varied as mv
import make_day13  # registers ALERTE_BIG
import make_day14  # registers SOLUTION_LAW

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
