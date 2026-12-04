exec(open(__import__('os').environ['PIPE']+'/cover_base.py').read())
from PIL import ImageFont
M=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
d.text((540,250),'PYTHON',font=F(110),fill=TXT,anchor='mm')
d.text((540,360),'CRASH COURSE',font=F(80),fill=TXT,anchor='mm')
d.rounded_rectangle((330,420,750,510),45,fill=CY); d.text((540,465),'PART 2',font=F(60),fill=(8,12,20),anchor='mm')
d.text((540,585),'Strings',font=F(72,'ExtraBold'),fill=GOLD,anchor='mm')
for k,ch in enumerate('Python'):
    x=105+k*148; y=680
    on=k<3
    d.rounded_rectangle((x,y,x+130,y+130),22,fill=(13,20,34) if not on else (10,60,75),outline=CY if on else (60,80,110),width=5 if on else 3)
    d.text((x+65,y+65),ch,font=M(70),fill=CY if on else TXT,anchor='mm')
    d.text((x+65,y+170),str(k),font=M(34),fill=(245,158,11),anchor='mm')
d.text((540,920),'lang[0:3]  ->  "Pyt"',font=M(44),fill=TXT,anchor='mm')
for i,(a,b,c) in enumerate([('f"Hi {name}"','Hi Ana',GOLD),('lang[0] = "J"','TypeError',RED),('" Ana@Mail ".strip().lower()','ana@mail',GRN)]):
    y=1020+i*125
    d.rounded_rectangle((70,y,1010,y+105),22,fill=(13,20,34),outline=c,width=3)
    d.text((105,y+52),a,font=M(36 if len(a)<20 else 30),fill=TXT,anchor='lm'); d.text((975,y+52),b,font=M(34),fill=c,anchor='rm')
d.text((540,1450),'+ the rule that confuses everyone',font=F(44,'ExtraBold'),fill=RED,anchor='mm')
d.text((540,1600),'@rankcore.ai',font=F(46,'ExtraBold'),fill=CY,anchor='mm')
im.save('/home/claude/out/Cover_Python-Crash-Course-Part-2_1080x1920.png'); im.resize((540,960)).save('cov.jpg')
