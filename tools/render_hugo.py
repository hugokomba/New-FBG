import json
from PIL import Image, ImageDraw
exec(open('render.py').read().split('def company')[0])
PH='/home/claude/photos/'
def hugo(q,out):
    ph=Image.open(PH+q['photo']).convert('RGB'); ph=ph.resize((1080,int(ph.height*1080/ph.width)),Image.LANCZOS)
    PHH=700; ph=ph.crop((0,q['y'],1080,q['y']+PHH))
    for s in range(64,40,-3):
        im=Image.new('RGB',(W,H),NAVY); im.paste(ph,(0,0))
        # gradient fade photo -> navy
        g=Image.new('L',(1,260)); g.putdata([int(255*(i/259)**1.6) for i in range(260)]); g=g.resize((W,260))
        im.paste(Image.new('RGB',(W,260),NAVY),(0,PHH-260),g)
        d=ImageDraw.Draw(im)
        fe,fe2,ff,ff2=f('InterDisplay-Bold',s),f('Inter-Regular',int(s*0.46)),f('InterDisplay-SemiBoldItalic',int(s*0.6)),f('Inter-Italic',int(s*0.4))
        y0=640
        y=block(d,q['en'],fe,y0,WHITE,900,1.12,draw=False); y+=18
        y=block(d,q['en2'],fe2,y,(200,206,216),880,1.38,draw=False); y+=40
        y=block(d,q['fr'],ff,y,GOLD,900,1.16,draw=False); y+=12
        y=block(d,q['fr2'],ff2,y,(170,178,190),880,1.38,draw=False)
        if y<1165: break
    lab=f('Inter-SemiBold',22); t='AFRICAN WISDOM  ·  SAGESSE AFRICAINE'
    bw=d.textlength(t,font=lab)+44; d.rounded_rectangle(((W-bw)/2,592,(W+bw)/2,630),19,fill=NAVY,outline=GOLD,width=2)
    d.text(((W-d.textlength(t,font=lab))/2,600),t,font=lab,fill=GOLD)
    y=y0+12
    y=block(d,q['en'],fe,y,WHITE,900,1.12); y+=18
    y=block(d,q['en2'],fe2,y,(200,206,216),880,1.38); y+=24
    d.line(((W-80)/2,y,(W+80)/2,y),fill=GOLD,width=3); y+=26
    y=block(d,q['fr'],ff,y,GOLD,900,1.16); y+=12
    y=block(d,q['fr2'],ff2,y,(170,178,190),880,1.38)
    d.line((90,1205,W-90,1205),fill=(48,68,98),width=1)
    n1=f('InterDisplay-Bold',34); t1='Shared by Hugo Komba  ·  Partagé par Hugo Komba'
    d.text(((W-d.textlength(t1,font=n1))/2,1228),t1,font=n1,fill=WHITE)
    n2=f('Inter-Medium',22); t2='Managing Partner · Smart Lawyer & First Business Group'
    d.text(((W-d.textlength(t2,font=n2))/2,1278),t2,font=n2,fill=GOLD)
    im.save(out,quality=95)
data=json.load(open('data.json'))
for i,q in enumerate(data['hugo'],1):
    hugo(q,'out/Hugo_Komba_Wisdom_%02d.jpg'%i)
print('ok')
