from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, numpy as np
FD='/usr/share/fonts/opentype/inter/'
def F(s,w='Black'): return ImageFont.truetype(FD+f'Inter-{w}.otf',s)
CY=(34,211,238); GOLD=(245,181,68); TXT=(245,248,255); MUT=(140,160,190); GRN=(52,211,153); RED=(244,63,94)
src=Image.open('/mnt/user-data/uploads/b49e3f23-image.jpg').convert('RGB')
a=np.asarray(src.crop((150,130,900,880))).astype(float)/255
m=a.max(axis=2); al=np.clip((m-0.06)*1.6,0,1)
rgb=np.where(al[...,None]>0,np.clip(a/np.maximum(al[...,None],1e-3),0,1),0)
EM=Image.fromarray((np.dstack([rgb,al])*255).astype('uint8'),'RGBA')
W,H=1080,1920; im=Image.new('RGB',(W,H),(6,10,22)); d=ImageDraw.Draw(im)
for y in range(H):
    c=int(14*math.sin(y/H*math.pi)); d.line([(0,y),(W,y)],fill=(6,10+c//2,22+c))
g=Image.new('L',(W,H),0); ImageDraw.Draw(g).ellipse((140,560,940,1300),fill=120); g=g.filter(ImageFilter.GaussianBlur(160))
im=Image.composite(Image.new('RGB',(W,H),(10,70,90)),im,g); d=ImageDraw.Draw(im)
e=EM.resize((110,110),Image.LANCZOS); im.paste(e,(60,70),e)
d.text((185,125),'RANKCORE',font=F(44),fill=TXT,anchor='lm'); d.text((185+d.textlength('RANKCORE',font=F(44)),125),'.AI',font=F(44),fill=CY,anchor='lm')
PUR=(167,139,250); PINK=(244,114,182)
from PIL import ImageFont
M=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
d.text((540,235),'LINUX COMMANDS',font=F(92),fill=TXT,anchor='mm')
d.text((540,335),'CRASH COURSE',font=F(80),fill=TXT,anchor='mm')
d.rounded_rectangle((330,395,750,485),45,fill=CY); d.text((540,440),'PART 2',font=F(60),fill=(8,12,20),anchor='mm')
d.text((540,545),'10 commands for developers',font=F(42,'Bold'),fill=GOLD,anchor='mm')
CM=['ping -c 4','ip a','dig +short','wget -c','apt update','dpkg -l','sudo !!','uname -r','free -h','crontab -e']
for i,c in enumerate(CM):
    x=90+(i%2)*460; y=630+(i//2)*150
    d.rounded_rectangle((x,y,x+440,y+125),22,fill=(13,20,34),outline=CY if i%3==0 else (GOLD if i%3==1 else GRN),width=4)
    d.text((x+30,y+62),str(i+1),font=F(40),fill=(148,166,196),anchor='lm')
    d.text((x+95,y+62),c,font=M(40),fill=TXT,anchor='lm')
d.text((540,1440),'+ the detail that trips everyone up',font=F(40,'Bold'),fill=RED,anchor='mm')
d.text((540,1560),'@rankcore.ai',font=F(46,'ExtraBold'),fill=CY,anchor='mm')
im.save('/home/claude/out/Cover_Linux-Crash-Course-Part-2_1080x1920.png'); im.resize((360,640)).save('cov.jpg')
