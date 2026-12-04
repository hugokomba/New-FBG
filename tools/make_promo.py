"""Modèle SOLUTION : fond ivoire, checklist 1-2-3, bandeau or final. 1080x1920, 30 fps."""
import subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
F = '/usr/share/fonts/opentype/inter/'
def font(w, s): return ImageFont.truetype(F + f'Inter-{w}.otf', s)
IVORY = (247, 244, 236); NAVY = (11, 31, 58); GOLD = (201, 162, 39); GREEN = (30, 132, 73)
GREY = (120, 128, 140); LINE = (225, 219, 204)

def wrap(d, text, f, maxw):
    words, lines, cur = [w for w in text.split(' ') if w], [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(d, text, f, y, color, maxw=900, align='center', lh=1.18):
    lines = wrap(d, text, f, maxw)
    for ln in lines:
        x = (W - d.textlength(ln, font=f)) / 2 if align == 'center' else 90
        d.text((x, y), ln, font=f, fill=color)
        y += int(f.size * lh)
    return y

def base(c):
    im = Image.new('RGB', (W, H), IVORY); d = ImageDraw.Draw(im)
    # badge
    bf = font('Bold', 34); bw = d.textlength(c['badge'], font=bf) + 60
    d.rounded_rectangle(((W - bw) / 2, 110, (W + bw) / 2, 176), 33, outline=GOLD, width=3)
    d.text(((W - bw) / 2 + 30, 124), c['badge'], font=bf, fill=GOLD)
    # footer
    ff = font('Medium', 28)
    d.line((90, H - 175, W - 90, H - 175), fill=LINE, width=2)
    for i, t in enumerate(['Smart Lawyer · First Business Group', c['disclaimer']]):
        d.text(((W - d.textlength(t, font=ff)) / 2, H - 150 + i * 44), t, font=ff, fill=GREY)
    return im, d

def screen_hook(c):
    im, d = base(c)
    y = text_block(d, c['hook'], font('ExtraBold', 96), 640, NAVY)
    if c.get('sub_hook'): text_block(d, c['sub_hook'], font('Regular', 40), y + 40, GREY)
    return im

def screen_context(c):
    im, d = base(c)
    d.rectangle((90, 560, 102, 980), fill=GOLD)
    y = text_block(d, c['context'], font('SemiBold', 64), 600, NAVY, maxw=840)
    if c.get('sub_context'): text_block(d, c['sub_context'], font('Regular', 38), y + 40, GREY, maxw=840)
    return im

def screen_check(c, n_done, highlight):
    im, d = base(c)
    d.text((90, 330), c['check_title'], font=font('Bold', 56), fill=NAVY)
    y = 470
    for i, item in enumerate(c['steps']):
        done = i < n_done
        cx, cy = 150, y + 52
        if done:
            d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), fill=GREEN)
            d.line((cx - 22, cy + 2, cx - 6, cy + 20, cx + 26, cy - 18), fill='white', width=11, joint='curve')
        else:
            d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline=LINE, width=5)
            nf = font('Bold', 44); t = str(i + 1)
            d.text((cx - d.textlength(t, font=nf) / 2, cy - 27), t, font=nf, fill=GREY)
        col = NAVY if (done or i == highlight) else (170, 175, 185)
        ty = y
        for ln in wrap(d, item['t'], font('Bold', 52), 760):
            d.text((230, ty), ln, font=font('Bold', 52), fill=col); ty += 62
        if item.get('s'):
            for ln in wrap(d, item['s'], font('Regular', 34), 760):
                d.text((230, ty + 6), ln, font=font('Regular', 34), fill=GREY if (done or i == highlight) else (195, 198, 205)); ty += 44
        y = max(ty, y + 110) + 70
    return im

def screen_team(c):
    im, d = base(c)
    y = 640
    for name, role in c['team']:
        y = text_block(d, name, font('ExtraBold', 76), y, NAVY)
        y = text_block(d, role, font('Medium', 44), y + 4, GOLD) + 70
    if c.get('team_sub'): text_block(d, c['team_sub'], font('Regular', 38), y, GREY)
    return im

def screen_cta(c):
    im = Image.new('RGB', (W, H), GOLD); d = ImageDraw.Draw(im)
    y = text_block(d, c['cta_kw'], font('Black', 120), 560, NAVY)
    y = text_block(d, c['cta_line'], font('Bold', 54), y + 50, NAVY)
    y = text_block(d, c['cta_price'], font('Medium', 40), y + 40, NAVY)
    text_block(d, 'smartlawyer.cd · fbgroup.cd', font('SemiBold', 46), y + 90, (255, 255, 255))
    ff = font('Medium', 28); t = c['disclaimer']
    d.text(((W - d.textlength(t, font=ff)) / 2, H - 120), t, font=ff, fill=NAVY)
    return im

def screen_tease(c, text, sub=None, dots=None):
    """Anticipation screen (open loop): navy background, teaser that withholds the payoff."""
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    bf = font('Bold', 34); bw = d.textlength(c['badge'], font=bf) + 60
    d.rounded_rectangle(((W - bw) / 2, 110, (W + bw) / 2, 176), 33, outline=GOLD, width=3)
    d.text(((W - bw) / 2 + 30, 124), c['badge'], font=bf, fill=GOLD)
    y = text_block(d, text, font('ExtraBold', 92), 620, (255, 255, 255))
    if sub: y = text_block(d, sub, font('SemiBold', 46), y + 50, GOLD)
    if dots:
        n, lit = dots
        x0 = W / 2 - (n * 120 - 40) / 2
        for i in range(n):
            x = x0 + i * 120
            if i < lit: d.ellipse((x, y + 90, x + 80, y + 170), fill=GOLD)
            else: d.ellipse((x, y + 90, x + 80, y + 170), outline=GOLD, width=5)
            nf = font('Bold', 40); t = '?' if i >= lit else str(i + 1)
            d.text((x + 40 - d.textlength(t, font=nf) / 2, y + 106), t, font=nf, fill=NAVY if i < lit else GOLD)
    return im

def progress(img, frac):
    """Thin gold progress bar at the very top: keeps viewers waiting for the end."""
    im = img.copy(); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 14), fill=(220, 214, 200) if im.getpixel((5, 300)) != NAVY else (40, 60, 90))
    d.rectangle((0, 0, int(W * frac), 14), fill=GOLD if im.getpixel((5, 300)) != GOLD else NAVY)
    return im

def build(c, out):
    seq = []
    # Anticipation hooks first (optional keys, the old configs still work)
    if c.get('pre_hook'): seq.append((screen_tease(c, c['pre_hook'], c.get('pre_sub')), 2.8))
    seq.append((screen_hook(c), 3.0))
    if c.get('tease'): seq.append((screen_tease(c, c['tease'], c.get('tease_sub'), (3, 0)), 2.6))
    seq.append((screen_context(c), 4.2))
    for k in range(3):
        if k == 2 and c.get('tease_3'):
            seq.append((screen_tease(c, c['tease_3'], c.get('tease_3_sub'), (3, 2)), 2.2))
        seq.append((screen_check(c, k, k), 1.4))
        seq.append((screen_check(c, k + 1, k), 2.4))
    seq += [(screen_team(c), 3.4), (screen_cta(c), 4.6)]
    if c.get('pre_hook') or c.get('tease'):
        tot = sum(d for _, d in seq); acc = 0; s2 = []
        for img, dur in seq:
            acc += dur; s2.append((progress(img, acc / tot), dur))
        seq = s2
    proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                             '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-i', __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'music_intro%d.wav' % (1 + sum(map(ord, __import__('os').path.basename(out))) % 2)),
                             '-af', 'afade=t=in:st=0:d=0.4,afade=t=out:st=%.2f:d=1.5' % max(0.5, sum(d for _, d in seq) - 1.5),
                             '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23',
                             '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out],
                            stdin=subprocess.PIPE)
    prev = None; FADE = 8
    for idx, (img, dur) in enumerate(seq):
        n = int(dur * FPS)
        for f in range(n):
            if prev is not None and f < FADE:
                frame = Image.blend(prev, img, (f + 1) / FADE)
            else:
                frame = img
            proc.stdin.write(frame.tobytes())
        prev = img
    proc.stdin.close(); proc.wait()

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    for c in cfg:
        build(c, c['out'])
        print('ok', c['out'])
