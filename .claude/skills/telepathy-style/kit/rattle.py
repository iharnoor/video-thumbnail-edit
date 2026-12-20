"""Rattle reference graphics. Time is measured in frames at 30 fps."""
from math import sin, cos, pi
from PIL import ImageDraw, ImageFont
from render import WHITE, INK, blank, ease, fit, font, pill, pointer, sky
blue=(26,143,255)
mint=(106,249,202)
def board(n):
 im=blank()
 def night(h=960):
  im.paste(sky().resize((1080,h)),(0,0))
 def txt(y,s,size=68,c=WHITE,weight=7,x=540):
  ImageDraw.Draw(im).text((x,y),s,c,fit(s,size,940,weight),anchor='mm')
 def mono(y,s,size=50,c=WHITE):
  f=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',min(size,int(946/(len(s)*.606))))
  d.text((540,y),s,c,f,anchor='mm')
 def tag(y,s):
  f=font(45,0);w=f.getlength(s)/2+60
  d.rounded_rectangle((540-w,y-55,540+w,y+55),55,(10,18,36,221),(202,218,248,150),2)
  d.circle((512-w+65,y),10,mint)
  d.text((560,y),s,WHITE,f,anchor='mm')
 def paper(h=960):
  d.rectangle((0,0,1079,h-1),'#f7f9fe')
 def drag(y,left,width,t):
  p=ease(n,t,18)
  if p:d.rectangle((left,y-51,left+p*width,y+55),'#acdaff')
  return left+p*width
 d=ImageDraw.Draw(im)
 if n<69:
  tag(174,'Anthropic   /   Rattle')
 elif n<186:
  paper();txt(160,'Rust',91,INK)
  mono(377,'fn at(xs: &[i32], i: usize)',53,INK)
  x=drag(490,535,155,114)
  mono(490,'-> i32',77,INK)
  mono(618,'{ xs[i] }',60,INK)
  txt(773,'Return type',46,'#526886',0)
  pointer(im,x,520,blue,'type' if n>130 else '')
 elif 235<=n<322:
  night(1920)
  pill(im,'Rattle',500,1)
  for j in range(13):
   for k in range(91):
    u=k/90; amp=sin(pi*u)
    y=812+14*j+amp*(171*sin(10*u-n/13+j*.19)+50*cos(16*u+n/11))
    d.circle((45+990*u,y),2+amp*2,(122+j*9,177+j*5,255))
  txt(1230,'Two contracts',78)
 elif 322<=n<425:
  tag(175,'Code for agents')
 elif 425<=n<526 or 791<=n<932:
  night()
  pill(im,'Design by contract' if n<526 else 'Inside the function',161,1)
  active=(n>=475 if n<526 else n>=863)
  for j,(a,b) in enumerate([('requires','index < length self.now'),('ensures','specs.IsAt self.now index result.now')]):
   y=386+j*238
   col=mint if active==j else (160,181,217)
   d.rounded_rectangle((48,y-96,1032,y+96),36,'#172641',col,3)
   mono(y-35,a,47,col);mono(y+35,b,42)
  txt(810,'github.com/anthropics/rattle',35,(211,225,249),0)
  pointer(im,940,312+238*ease(n,468 if n<526 else 856,7),blue)
 elif 629<=n<734:
  night();pill(im,'Array bounds',172,1)
  mono(368,'index < 10',77)
  k=min(6,max(0,(n-642)//6))
  for i in range(10):
   x=108+i*96
   d.rounded_rectangle((x-43,502,x+43,634),15,blue if i==k else '#344768',outline='#6681a9')
   txt(565,str(i),48,WHITE,0,x)
  pointer(im,118+96*k,609,mint)
  txt(778,f'Index {k} is in bounds',54)
 elif 734<=n<791:
  paper(1920);txt(602,'Return type',89,INK)
  x=drag(891,698,152,741)
  mono(891,'fn at(…) → i32',70,INK)
  pointer(im,x,933,blue,'type')
  txt(1134,'32-bit signed integer',56,'#50627a')
 elif 977<=n<1124:
  night(1920);pill(im,'Verification',486,ease(n,977,82))
  for j,(title,desc) in enumerate([('Before','Check the index'),('After','Prove the result')]):
   y=796+282*j
   d.rounded_rectangle((95,y-117,985,y+117),49,'#182947','#627798',2)
   d.text((153,y-50),title,'#adc3eb',font(43),anchor='lm')
   d.text((153,y+32),desc,WHITE,font(59,0),anchor='lm')
   p=ease(n,993+j*48,9)
   d.circle((855,y),50,blue if p else '#405175')
   if p:d.line([(830,y),(850,y+16),(881,y-21)],WHITE,7)
  pointer(im,888,830+282*ease(n,1024,10),blue)
 elif 1253<=n<1395:
  night();pill(im,'Built with Rattle',160,1)
  # Project the corners of a rotating wireframe cube.
  pts=[]
  for i in range(8):
   x,y,z=[(1 if i&(1<<j) else -1)*141 for j in range(3)]
   a=(n-1253)/42
   x,z=x*cos(a)+z*sin(a),z*cos(a)-x*sin(a)
   pts.append((540+x,478+.86*y+.5*z))
  for i,u in enumerate(pts):
   for bit in (1,2,4):
    if not i&bit:d.line((u,pts[i|bit]),(142,205,255),5)
   d.circle(u,9,mint)
  txt(762,'Bob   /   3D engine',54,WHITE,0)
  txt(828,'@bndrw88',37,(193,213,246))
 elif n>=1395:
  tag(170,'Comment “Rattle”')
  pointer(im,792,191+72*(1-ease(n,1395,11)),mint,pulse=ease(n,1407,10))
 return im
