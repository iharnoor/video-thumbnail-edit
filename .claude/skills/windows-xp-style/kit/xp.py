from pathlib import Path
from PIL import ImageOps
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import cv2 as cv,numpy as np
from functools import lru_cache
W,H=1280,720
@lru_cache(None)
def font(n,face='Tahoma Bold'):
 try:
  return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+face+'.ttf',n)
 except OSError:
  return ImageFont.truetype(str(Path(__file__).resolve().parents[4]/'fonts/poppins'/('Poppins-Bold.ttf' if 'Bold' in face else 'Poppins-Medium.ttf')),n)
def text(d,x,y,t,n=19,c='white',face='Tahoma Bold',anchor='lm',shadow=False):
 if shadow:d.text((x+1,y+2),t,font=font(n,face),fill='#073274',anchor=anchor)
 d.text((x,y),t,font=font(n,face),fill=c,anchor=anchor)
def wall():
 rng=np.random.default_rng(726)
 y,x=np.mgrid[:H,:W]
 def noise(w,h):return cv.resize(rng.normal(size=(h,w)),(W,H),interpolation=cv.INTER_CUBIC)
 def blend(a,b,f):return np.array(a)+(np.array(b)-a)*np.clip(f,0,1)[:,:,None]
 sky=blend([9,83,197],[137,215,255],y/468+x/6150)
 z=sum(noise(6*2**i,6*2**i)*.54**i for i in range(7))
 sky=sky+(255-sky)*np.clip((z-.58)*.91,0,.95)[:,:,None]
 for j in range(3):
  h=[427+44*np.sin(x/253),492+66*np.cos(x/288),539+71*np.sin(x/335-2.3)][j]
  delta=y-h
  land=blend([[83,145,68],[118,176,37],[146,193,36]][j],[[33,98,98],[33,106,34],[38,110,20]][j],delta/(155+60*j))
  land+=(noise(10,12)*7+noise(340,300)*5+noise(1140,603)*7)[:,:,None]
  sky=np.where((delta>noise(750,5)*.72)[:,:,None],land,sky)
 return Image.fromarray(np.uint8(np.clip(sky+noise(W,H)[:,:,None]*1.25,0,255)))
def grad(im,box,colors,r=0):
 x,y,w,h=box
 a=np.array([bytes.fromhex(c) for c in colors],dtype=object);a=np.array([list(i) for i in a])
 rgb=np.uint8(np.stack([np.interp(np.linspace(0,len(a)-1,h),np.arange(len(a)),v) for v in a.T],1))
 p=Image.fromarray(np.repeat(rgb[:,None,:],w,1));m=Image.new('L',(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,255);im.paste(p,(x,y),m)
def icon(d,x,y,cam):
 if cam:
  d.polygon([(x+13,y+8),(x+22,y+4),(x+22,y+18),(x+13,y+14)],'#ecf3ff');d.rounded_rectangle((x,y+4,x+15,y+18),3,'white');d.ellipse((x+4,y+8,x+10,y+14),'#ed4817')
 else:
  d.rectangle((x,y+1,x+22,y+20),'#e4f1fd');d.rectangle((x+2,y+4,x+20,y+18),'#0a1a2c');d.line((x+4,y+7,x+8,y+11,x+4,y+15),'#a7f671',2);d.line((x+11,y+15,x+16,y+15),'white',2)
def window(im,x,y,w,h,title,cam=False):
 m=Image.new('L',im.size);ImageDraw.Draw(m).rounded_rectangle((x+5,y+10,x+w+5,y+h+10),10,124);im.paste((1,21,59),(0,0,W,H),m.filter(ImageFilter.GaussianBlur(12)))
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((x-5,y-44,x+w+4,y+h+4),10,'#135ae7','#073aaf',2)
 grad(im,(x-3,y-43,w+6,44),['90c5ff','3281ff','0767f4','0458e7','0456e0','154ddd','0d4ec8'],9)
 d.rectangle((x-2,y-8,x+w+2,y-1),'#0d4ec8')
 icon(d,x+8,y-33,cam);text(d,x+39,y-23,title,22,'white','Trebuchet MS Bold',shadow=True)
 for k in range(3):
  a=x+w-32-k*32;b=y-37
  d.rounded_rectangle((a,b,a+28,b+28),5,'white')
  grad(im,(a+1,b+1,27,27),['ffa882','f3582c','cc320c'] if not k else ['87c2ff','488dfb','1452d9'],4)
  if k==0:
   for t in [0,14]:d.line((a+7,b+7+t,a+21,b+21-t),'white',3)
  elif k==1:d.rectangle((a+7,b+7,a+21,b+20),outline='white',width=2);d.line((a+7,b+9,a+21,b+9),'white',2)
  else:d.rectangle((a+6,b+19,a+15,b+21),'white')
def desktop():
 im=wall();d=ImageDraw.Draw(im)
 grad(im,(0,679,W,41),['6ab5ff','2368df','1b58d2','1d5ddb','2467e8','174dc0'])
 grad(im,(-13,679,145,42),['b3e584','58ae39','359928','36942c','216f20'],16)
 text(d,17,699,'›_',25,'white','Trebuchet MS Bold',shadow=True);text(d,51,699,'start',25,'white','Trebuchet MS Bold Italic',shadow=True)
 for x,cam,name in [(152,True,'Camera'),(330,False,'Agent Explorer')]:
  d.rounded_rectangle((x,684,x+172,715),4,'#3880eb' if cam else '#144ab0','#6299f9')
  icon(d,x+9,689,cam);text(d,x+40,699,name,16)
 grad(im,(1150,680,130,40),['62d4ff','0da7ed','0f92e5'])
 for i in range(4):d.rectangle((1166+5*i,706-i*4,1168+5*i,708),'white')
 return im
base=desktop()
from PIL import ImageEnhance
desk=base.copy()
bg=desk.crop((0,0,W,679)).filter(ImageFilter.GaussianBlur(3.5))
bg=ImageEnhance.Color(bg).enhance(.79)
desk.paste(Image.blend(bg,Image.new('RGB',bg.size,'#062451'),.39))
d=ImageDraw.Draw(desk)
grad(desk,(138,679,1012,41),['70adfc','215acb','1444aa','154bb9','1e5ad3','123996'])
def tab(p,x,w,name,active,cam=False):
 d=ImageDraw.Draw(p)
 grad(p,(x,684,w,32),['092865','133e94','17469a','123980'] if active else ['87b9ff','417dea','2561d1','3679ea'],4)
 d.rounded_rectangle((x,684,x+w-1,715),4,outline='#0d3897' if active else '#5992ed')
 icon(d,x+9,689,cam);text(d,x+40,699,name,16,face='Tahoma Bold' if active else 'Tahoma')
tab(desk,152,166,'Camera',False,True)
def win(p,x,y,w,h,title,cam=False):
 window(p,x,y,w,h,title,cam)
 q=p.crop((x-4,y-43,x+w+4,y))
 q=ImageEnhance.Color(q).enhance(.56 if cam else 1.05)
 p.paste(Image.blend(q,Image.new('RGB',q.size,'#8caedf' if cam else '#001d76'),.38 if cam else .23),(x-4,y-43))
win(desk,36,158,362,416,'Harnoor',True)
def smooth(u):
 u=max(0,min(1,u));return u*u*(3-2*u)

def compose(camera,screen,title,seconds=0):
 # Fit without stretching the footage. The caller controls the focus crop.
 im=desk.copy()
 def fit(s,width,n):
  s=' '.join(s.split()) or 'Screen'
  if font(n).getlength(s)<=width:return s
  while s and font(n).getlength(s+'…')>width:s=s[:-1]
  return s+'…'
 tab(im,324,220,fit(title,166,16),True)
 win(im,430,100,814,474,fit(title,640,22))
 for src,xy,size in [(camera,(36,158),(362,416)),(screen,(430,100),(814,474))]:
  im.paste(ImageOps.pad(src.convert('RGB'),size, color='#101621'),xy)
 text(ImageDraw.Draw(im),1266,699,f'{int(seconds)//60:02}:{int(seconds)%60:02}',17,anchor='rm')
 return im
