import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, numpy as np
FD='/usr/share/fonts/opentype/inter/'
def F(s,w='Black'): return ImageFont.truetype(FD+f'Inter-{w}.otf',s)
CY=(34,211,238); GOLD=(245,181,68); TXT=(245,248,255); MUT=(140,160,190); GRN=(52,211,153); RED=(244,63,94)
src=Image.open(os.path.join(os.environ.get('PIPE','.'),'logo','brand_source.jpg')).convert('RGB')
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
