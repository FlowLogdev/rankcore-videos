exec(open(__import__('os').environ['PIPE']+'/cover_base.py').read())
from PIL import ImageFont
M=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
d.text((540,250),'PYTHON',font=F(110),fill=TXT,anchor='mm')
d.text((540,360),'CRASH COURSE',font=F(80),fill=TXT,anchor='mm')
d.rounded_rectangle((330,420,750,510),45,fill=CY); d.text((540,465),'PART 1',font=F(60),fill=(8,12,20),anchor='mm')
d.text((540,580),'Variables & Types',font=F(56,'ExtraBold'),fill=GOLD,anchor='mm')
TY=[('int','29',(245,158,11)),('float','19.99',CY),('str','"Ana"',GOLD),('bool','True',PUR)]
for i,(n,e,c) in enumerate(TY):
    x=90+(i%2)*460; y=660+(i//2)*190
    d.rounded_rectangle((x,y,x+440,y+165),24,fill=(13,20,34),outline=c,width=5)
    d.text((x+220,y+60),n,font=M(56),fill=c,anchor='mm'); d.text((x+220,y+122),e,font=M(36),fill=TXT,anchor='mm')
d.text((540,1080),'3 traps every beginner hits',font=F(46,'ExtraBold'),fill=RED,anchor='mm')
for i,(a,b) in enumerate([('"5" + "5"','"55"'),('7 / 2','3.5'),('0.1 + 0.2','0.30000000000000004')]):
    y=1160+i*120
    d.rounded_rectangle((90,y,990,y+100),22,fill=(13,20,34),outline=(80,40,60),width=3)
    d.text((130,y+50),a,font=M(40),fill=TXT,anchor='lm'); d.text((950,y+50),b,font=M(36 if len(b)<8 else 30),fill=RED,anchor='rm')
d.text((540,1600),'@rankcore.ai',font=F(46,'ExtraBold'),fill=CY,anchor='mm')
im.save('/home/claude/out/Cover_Python-Crash-Course-Part-1_1080x1920.png'); im.resize((540,960)).save('cov.jpg')
