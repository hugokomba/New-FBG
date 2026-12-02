import json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n+'.otf', s)
NAVY=(11,31,58); GOLD=(201,162,39); GOLDD=(150,116,20); IVORY=(247,244,236); GREY=(92,100,112); WHITE=(255,255,255)
W,H=1080,1350
def wrap(d,t,fo,mw):
    ws=[w for w in t.split(' ') if w]; L=[]; c=''
    for w in ws:
        x=(c+' '+w).strip()
        if d.textlength(x,font=fo)<=mw: c=x
        else: L.append(c); c=w
    if c: L.append(c)
    return L
def block(d,t,fo,y,col,mw,lh=1.2,x0=None,draw=True):
    for ln in wrap(d,t,fo,mw):
        x=(W-d.textlength(ln,font=fo))/2 if x0 is None else x0
        if draw: d.text((x,y),ln,font=fo,fill=col)
        y+=int(fo.size*lh)
    return y
def logo(name,h):
    im=Image.open('logos/%s_logo.png'%name); return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
def company(q,out):
    # try sizes until it fits
    for s in range(84,50,-4):
        im=Image.new('RGB',(W,H),IVORY); d=ImageDraw.Draw(im)
        fe,fe2,ff,ff2=f('InterDisplay-Bold',s),f('Inter-Regular',int(s*0.40)),f('InterDisplay-SemiBoldItalic',int(s*0.52)),f('Inter-Italic',int(s*0.34))
        top=300
        y=block(d,q['en'],fe,top,NAVY,860,1.12,draw=False); y+=28
        y=block(d,q['en2'],fe2,y,GREY,820,1.4,draw=False); y+=70
        y=block(d,q['fr'],ff,y,GOLDD,860,1.18,draw=False); y+=18
        y=block(d,q['fr2'],ff2,y,GREY,820,1.4,draw=False)
        if y<1080: break
    off=(1080-y)//2
    # frame
    d.rectangle((36,36,W-37,H-37),outline=GOLD,width=3); d.rectangle((50,50,W-51,H-51),outline=(226,210,160),width=1)
    # watermark quote mark
    wm=Image.new('RGBA',(W,H),(0,0,0,0)); dw=ImageDraw.Draw(wm); dw.text((60,40),'“',font=f('InterDisplay-Black',520),fill=(201,162,39,38)); im.paste(wm,(0,0),wm); d=ImageDraw.Draw(im)
    lab=f('Inter-SemiBold',24); t='BUSINESS WISDOM  ·  SAGESSE D’AFFAIRES'
    tw=d.textlength(t,font=lab)+0; d.text(((W-tw)/2,120),t,font=lab,fill=GOLDD)
    d.line(((W-60)/2,170,(W+60)/2,170),fill=GOLD,width=3)
    y=top+off
    y=block(d,q['en'],fe,y,NAVY,860,1.12); y+=28
    y=block(d,q['en2'],fe2,y,GREY,820,1.4); y+=34
    d.line(((W-90)/2,y,(W+90)/2,y),fill=GOLD,width=3); y+=36
    y=block(d,q['fr'],ff,y,GOLDD,860,1.18); y+=18
    y=block(d,q['fr2'],ff2,y,GREY,820,1.4)
    # footer logos
    a,b=logo('sl',118),logo('fbg',118); gap=70; tot=a.width+b.width+gap+40
    x=(W-tot)//2; im.paste(a,(x,1112),a); xs=x+a.width+gap//2+20
    d.text((xs-8,1140),'×',font=f('Inter-Light',44),fill=GOLD)
    im.paste(b,(x+a.width+gap+40,1112),b)
    ft=f('Inter-Medium',22); t='smartlawyer.cd  ·  fbgroup.cd'; d.text(((W-d.textlength(t,font=ft))/2,1262),t,font=ft,fill=GREY)
    im.save(out,quality=95)
data=json.load(open('data.json'))
import os; os.makedirs('out',exist_ok=True)
for i,q in enumerate(data['company'],1):
    company(q,'out/SL-FBG_Wisdom_%02d.jpg'%i)
print('ok')
