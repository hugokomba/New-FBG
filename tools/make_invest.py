"""Modular INVESTOR videos (Hugo 06/12/2026: weekly production, one charter, varied openings and layouts).
Each config lists its own scenes, so openings, layouts and motions can be combined freely:
  python3 make_invest.py config.json            -> renders every config of the list
  python3 make_invest.py config.json frames     -> one still per scene (preview, end of each scene)
Scene names:
  openings : q_open (a question) · myth_open (g myth/reality) · scene_open (d concrete scene) · split_open (f before/after)
             map_open (h route) · law_open (c highlighted text) · dl_open (e deadline / timeline) · big_open (b giant figure)
  context  : ctx_card · ctx_big · ctx_list · ctx_cards
  steps    : steps_cards · steps_list · steps_frise · steps_outline · step1/step2/step3 (one per screen)
  gain     : gain_icons · gain_pills · gain_center
  core     : core_words · core_lines · core_zoom · core_fade
  cta      : cta
Background ('bg'): grad · arcs · dots · lines · tri (navy palette only, no alert red).
"""
import json, math, os, subprocess, sys
import make_varied as mv
from make_varied import (Image, ImageDraw, W, H, FPS, IVO, NAVY, NAVY2, GOLD, SOFT, timg, put, font, seg, eo, back,
                         wrap, _D, HERE)

ORIG = dict(grad=mv.i_bg, arcs=mv.j_bg, dots=mv.k_bg, lines=mv.r_bg, tri=mv.b_bg)
def BG(c):
    s = c.get('bg', 'grad')
    c2 = dict(c); c2.pop('bgstyle', None)
    return ORIG[s](c2)
for _n in ('i_bg', 'j_bg', 'k_bg', 'r_bg', 'b_bg'): setattr(mv, _n, BG)
foot = mv.i_footer
CARD = (20, 44, 78); EDGE = (52, 72, 102)

def chip(d, x, y, text, bg, fg, size=36):
    f = font('Black', size); w = _D.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + w + 56, y + size + 30), (size + 30) // 2, fill=bg)
    d.text((x + 28, y + 13), text, font=f, fill=fg)

# ---------- (f) before / after split screen ----------
def o_split(t, c):
    im = BG(c); d = ImageDraw.Draw(im); SPL = 940
    d.rectangle((0, 150, W, SPL), fill=(17, 38, 68))
    chip(d, 90, 210, c['top_chip'], SOFT, NAVY)
    ti = timg(c['top'], font('Black', 84), IVO, 900, align='left', lh=1.1)
    put(im, ti, 90, 310, 'tl')
    put(im, timg(c['top_note'], font('Medium', 40), SOFT, 900, align='left'), 90, 340 + ti.height, 'tl', alpha=seg(t, .3, .7))
    w = W * eo(seg(t, .5, 1.1)); d.rectangle((0, SPL - 4, w, SPL + 4), fill=GOLD)
    p = eo(seg(t, .9, 1.5)); dx = 120 * (1 - p)
    if p > 0:
        chip(d, 90 + dx, SPL + 70, c['bot_chip'], GOLD, NAVY)
        tb = timg(c['bot'], font('Black', 84), GOLD, 900, align='left', lh=1.1)
        put(im, tb, 90 + dx, SPL + 170, 'tl', alpha=p)
        put(im, timg(c['bot_note'], font('Medium', 40), IVO, 900, align='left'), 90, SPL + 200 + tb.height, 'tl', alpha=seg(t, 1.6, 2.0))
    foot(im, c); return im

# ---------- (g) myth / reality ----------
def o_myth(t, c):
    im = BG(c); d = ImageDraw.Draw(im)
    chip(d, 90, 230, c['myth_chip'], SOFT, NAVY)
    f = font('Black', 86); lines = wrap(c['myth'], f, 880); st = int(86 * 1.15); y0 = 350
    for i, l in enumerate(lines):
        d.text((90, y0 + i * st), l, font=f, fill=IVO if t < .9 else SOFT)
        q = eo(seg(t, .9 + i * .25, 1.3 + i * .25))
        if q > 0:
            lw = _D.textlength(l, font=f)
            d.rectangle((86, y0 + i * st + st * .45, 86 + (lw + 8) * q, y0 + i * st + st * .45 + 12), fill=GOLD)
    yr = y0 + st * len(lines) + 110
    p = eo(seg(t, 1.7, 2.3)); dy = 60 * (1 - p)
    if p > 0:
        rt = timg(c['reality'], font('ExtraBold', 74), IVO, 820, align='left', lh=1.12)
        d.rounded_rectangle((70, yr + dy, W - 70, yr + dy + rt.height + 190), 30, fill=CARD, outline=GOLD, width=4)
        chip(d, 110, yr + 40 + dy, c['real_chip'], GOLD, NAVY)
        put(im, rt, 110, yr + 140 + dy, 'tl', alpha=p)
    if c.get('myth_src'): put(im, timg(c['myth_src'], font('Medium', 32), SOFT, 900), W / 2, 1580, alpha=seg(t, 2.4, 2.8))
    foot(im, c); return im

# ---------- (d) concrete scene, with a simple drawn icon ----------
def scales(d, cx, cy, p):
    a = math.radians(-12 * math.sin(p * math.pi * 2) * (1 - p))
    d.rectangle((cx - 8, cy - 160, cx + 8, cy + 140), fill=IVO); d.rectangle((cx - 90, cy + 130, cx + 90, cy + 150), fill=IVO)
    L = 230; x1, y1 = cx - L * math.cos(a), cy - 150 - L * math.sin(a); x2, y2 = cx + L * math.cos(a), cy - 150 + L * math.sin(a)
    d.line((x1, y1, x2, y2), fill=GOLD, width=12); d.ellipse((cx - 20, cy - 170, cx + 20, cy - 130), fill=GOLD)
    for x, y in ((x1, y1), (x2, y2)):
        d.line((x, y, x - 60, y + 120), fill=SOFT, width=4); d.line((x, y, x + 60, y + 120), fill=SOFT, width=4)
        d.chord((x - 80, y + 70, x + 80, y + 170), 0, 180, fill=GOLD)

def strike_card(im, d, cx, cy, text, p):
    ti = timg(text, font('ExtraBold', 50), NAVY, 820)
    w, h = ti.width + 80, ti.height + 60
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 20, fill=IVO)
    put(im, ti, cx, cy)
    if p > 0: d.line((cx - w / 2 - 20, cy + h / 2 + 10, cx - w / 2 - 20 + (w + 40) * p, cy + h / 2 + 10 - (h + 20) * p), fill=GOLD, width=14)

def o_scene(t, c):
    im = BG(c); d = ImageDraw.Draw(im)
    d.rectangle((90, 230, 100, 230 + 8 + 700 * eo(seg(t, 0, .8))), fill=GOLD)
    y = 230
    for i, (txt, col, wt, sz) in enumerate(c['scene']):
        k0 = c.get('scene_first', 1); p = 1. if i < k0 else eo(seg(t, .25 + (i - k0) * .8, .7 + (i - k0) * .8))
        ti = timg(txt, font(wt, sz), tuple(col), 840, align='left')
        put(im, ti, 140, y + 40 * (1 - p), 'tl', alpha=p); y += ti.height + 30
    ic = c.get('scene_icon', 'barrier'); q = eo(seg(t, 1.9, 2.6))
    if ic == 'barrier': mv.barrier(d, 300, 1180, q, True)
    elif ic == 'scales': scales(d, W / 2, 1220, q)
    elif ic == 'strike' and q > 0: strike_card(im, d, W / 2, 1180, c['strike_text'], seg(t, 2.4, 2.9))
    if c.get('scene_label'): put(im, timg(c['scene_label'], font('Bold', 40), IVO, 400), 820, 1100, alpha=seg(t, 2.4, 2.8))
    put(im, timg(c['scene_src'], font('Medium', 34), SOFT, 900, align='left'), 100, 1440, 'tl', alpha=seg(t, 2.6, 3.0))
    foot(im, c); return im

# ---------- (c) highlighted text card (navy version, gold highlighter, a summary, never a fake quote) ----------
def o_law(t, c):
    im = BG(c); d = ImageDraw.Draw(im)
    put(im, timg(c['hook'], font('Black', 80), IVO, 920, lh=1.1), W / 2, 330)
    x0, y0, x1 = 100, 610, W - 100
    body = [(timg(tx, font('SemiBold', 48), NAVY, x1 - x0 - 110, align='left'), hl) for tx, hl in c['doc_lines']]
    hd = timg(c['doc_head'], font('Bold', 32), (110, 110, 110), x1 - x0 - 110, align='left')
    y1 = y0 + 80 + hd.height + sum(b.height + 22 for b, _ in body) + 30
    p = eo(seg(t, .2, .7)); dy = 40 * (1 - p)
    d.rounded_rectangle((x0 + 12, y0 + 12 + dy, x1 + 12, y1 + 12 + dy), 18, fill=(6, 18, 36))
    d.rounded_rectangle((x0, y0 + dy, x1, y1 + dy), 18, fill=IVO)
    d.rectangle((x0, y0 + dy, x0 + 14, y1 + dy), fill=GOLD)
    put(im, hd, x0 + 55, y0 + 45 + dy, 'tl')
    y = y0 + 75 + hd.height + dy; k = 0
    for b, hl in body:
        if hl:
            q = eo(seg(t, .9 + k * .5, 1.5 + k * .5)); k += 1
            if q > 0:
                hl_im = Image.new('RGBA', (int((b.width + 20) * q) + 1, b.height + 4), GOLD + (110,))
                im.alpha_composite(hl_im, (int(x0 + 45), int(y - 2)))
        put(im, b, x0 + 55, y, 'tl'); y += b.height + 22
    put(im, timg(c['law_src'], font('Medium', 32), SOFT, 900), W / 2, max(y1 + 120, 1500), alpha=seg(t, 2.2, 2.6))
    foot(im, c); return im

# ---------- (b) giant figure ----------
def o_map(t, c):
    im = BG(c); d = ImageDraw.Draw(im); mv.c_lab[:] = c['pins']
    mv.r_map(d, t, oy=0, a0=0., a1=1.4)
    ti = timg(c['q'], font('Black', c.get('q_size', 100)), IVO, 900, align='left', lh=1.08)
    p = eo(seg(t, 0, .7))
    put(im, ti, 90 + 80 * (1 - p), c.get('q_y', 1150), 'tl')
    put(im, timg(c['q_sub'], font('SemiBold', 48), GOLD, 900, align='left'), 90, c.get('q_y', 1150) + 30 + ti.height, 'tl', alpha=seg(t, 1.4, 1.9))
    foot(im, c); return im

def o_big(t, c):
    im = BG(c); d = ImageDraw.Draw(im)
    p = eo(seg(t, 0, 1.0))
    r = 330 + 40 * p; d.ellipse((W / 2 - r, 620 - r, W / 2 + r, 620 + r), outline=(30, 56, 94), width=6)
    d.arc((W / 2 - r, 620 - r, W / 2 + r, 620 + r), -90, -90 + c.get('arc_deg', 360) * p, fill=GOLD, width=10)
    put(im, timg(c['big_txt'], font('Black', c.get('big_size', 360)), GOLD, 1000), W / 2, 620, scale=1.12 - .12 * p)
    put(im, timg(c['big_label'], font('ExtraBold', 60), IVO, 900), W / 2, 1040)
    d.rectangle((W / 2 - 150 * eo(seg(t, .6, 1.1)), 1110, W / 2 + 150 * eo(seg(t, .6, 1.1)), 1118), fill=GOLD)
    put(im, timg(c['q'], font('Black', 74), IVO, 920, lh=1.12), W / 2, 1330, alpha=seg(t, 1.3, 1.9), scale=1.06 - .06 * eo(seg(t, 1.3, 1.9)))
    foot(im, c); return im

def ctx_cards(t, c):
    im = mv.i_costs(t, c)
    if c.get('cost_src'): put(im, timg(c['cost_src'], font('Medium', 32), SOFT, 900), W / 2, 1500, alpha=seg(t, 2.0, 2.4))
    return im

# ---------- five numbered questions (16/12/2026) ----------
def q5_list(t, c):
    im = BG(c); d = ImageDraw.Draw(im)
    put(im, timg(c['q5_title'], font('Black', 70), IVO, 900), W / 2, 330, alpha=seg(t, 0, .3))
    d.rectangle((W / 2 - 70, 400, W / 2 + 70, 408), fill=GOLD)
    for i, txt in enumerate(c['q5']):
        p = eo(seg(t, .3 + i * .45, .75 + i * .45)); y = 500 + i * 205
        d.rounded_rectangle((90 + 60 * (1 - p), y, W - 90 + 60 * (1 - p), y + 170), 24, fill=CARD, outline=EDGE, width=2)
        if p > 0:
            d.ellipse((120 + 60 * (1 - p), y + 35, 220 + 60 * (1 - p), y + 135), fill=GOLD)
            put(im, timg(str(i + 1), font('Black', 58), NAVY, 100), 170 + 60 * (1 - p), y + 85)
            ti = timg(txt, font('ExtraBold', 48), IVO, 700, align='left')
            put(im, ti, 255 + 60 * (1 - p), y + 85 - ti.height / 2, 'tl', alpha=p)
    if c.get('q5_src'): put(im, timg(c['q5_src'], font('Medium', 32), SOFT, 900), W / 2, 1560, alpha=seg(t, 2.6, 3.0))
    foot(im, c); return im

S = {'q5_list': q5_list, 'q_open': mv.k_open, 'myth_open': o_myth, 'scene_open': o_scene, 'split_open': o_split, 'map_open': o_map,
     'law_open': o_law, 'dl_open': mv.j_open, 'big_open': o_big,
     'ctx_card': mv.r_ctx, 'ctx_big': mv.i_target, 'ctx_list': mv.j_costs, 'ctx_cards': ctx_cards,
     'steps_cards': mv.k_steps, 'steps_list': mv.i_steps, 'steps_frise': mv.r_steps, 'steps_outline': mv.b_steps,
     'step1': mv.j_step(0), 'step2': mv.j_step(1), 'step3': mv.j_step(2),
     'gain_icons': mv.k_gain, 'gain_pills': mv.r_gain, 'gain_center': mv.b_gain,
     'core_words': mv.i_core, 'core_lines': mv.j_core, 'core_zoom': mv.k_core, 'core_fade': mv.b_core, 'cta': mv.k_cta}

def build(c):
    scenes = [(S[n], dur) for n, dur in c['scenes']]
    hold = c.get('hold', 1.0); fade = 8
    total = sum(dur * hold for _, dur in scenes)
    silent = c['out'][:-4] + '.silent.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    prev = None; el = 0.
    for fn, dur in scenes:
        n = int(round(dur * hold * FPS))
        for f in range(n):
            t = f / FPS / c.get('slow', 1.0)
            fr = fn(t, c).convert('RGB'); dd = ImageDraw.Draw(fr)
            dd.rectangle((0, 0, W, 10), fill=(40, 60, 90)); dd.rectangle((0, 0, int(W * (el + f / FPS) / total), 10), fill=GOLD)
            if prev is not None and f < fade: fr = Image.blend(prev, fr, (f + 1) / (fade + 1))
            p.stdin.write(fr.tobytes())
            if f == n - 1: prev = fr
        el += n / FPS
    p.stdin.close()
    if p.wait(): raise SystemExit('ffmpeg failed')
    music = os.path.join(HERE, c['music'])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', music, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', 'afade=t=in:st=0:d=0.4,afade=t=out:st=%.2f:d=1.5' % (total - 1.5), '-c:a', 'aac', '-b:a', '192k', '-ar', '44100',
                    '-shortest', '-movflags', '+faststart', c['out']], check=True)
    os.remove(silent)

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for c in cfg:
            for i, (n, dur) in enumerate(c['scenes']):
                S[n](dur * c.get('hold', 1.0) / c.get('slow', 1.0) * .97, c).convert('RGB').save(c['out'][:-4] + f'_{i}{n}.png')
            S[c['scenes'][0][0]](0.0, c).convert('RGB').save(c['out'][:-4] + '_open0.png')
        sys.exit()
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if only and only not in c['out']: continue
        build(c); print('ok', c['out'], flush=True)
