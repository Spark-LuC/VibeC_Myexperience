from PIL import Image,ImageDraw,ImageFilter,ImageChops
import random as R,math as M
R.seed(43)
r=R.randint;c=R.choice
out='public/'
def start(w,h):
 global im,d
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
def save(n):im.save(out+n+'.png',optimize=True)
def col(a):return '#'+a if isinstance(a,str) else a
def p(v,f,o=None):d.polygon(v,col(f),col(o))
def l(v,f,w=1):d.line(v,col(f),w)
def b(x,y,w,h,f):d.rectangle((x,y,x+w-1,y+h-1),col(f))
def e(x,y,w,h,f):d.ellipse((x-w,y-h,x+w,y+h),col(f))
ink='273450'
pal=['18374b 235051 397052 699648 98bd4d cde065','432941 7e3741 b34231 e65e2c ff9538 ffd765','18314a 184957 186454 27856a 63b66a c1d868','392641 773640 a83837 d6402d f46f2e ffb445','284241 446139 668b31 94b839 cadd52 fff090']
def crown(x,y,w,k=0,h=None):
 h=h or int(w*.74);a=pal[k].split()
 pts=[(x+r(-w,w)*.74,y+r(-h,h)*.68,r(max(2,w//5),max(3,w//3))) for i in range(w*2)]
 for i in range(2):
  j=1-i;e(x,y,w*.92+j,h*.94+j,a[i])
  for u,v,t in pts:e(u,v,t+j,t*.78+j,a[i])
 for level in range(2,6):
  for u,v,t in pts:
   if v-y+(u-x)*.31>h*(1.65-level*.43)+r(-3,3):continue
   u=int(u);v=int(v)-level//2
   if level<5:e(u,v,t*.86,t*.65,a[level])
   for _ in range(4):b(u+r(-t,t),v+r(-t//2,t//2),r(1,4),r(1,3),a[level])
def tree(k):
 start(136,152)
 for j in range(6):
  x=64+r(-45,45);y=r(35,92)
  for w,f in [(8,ink),(5,'72474a'),(2,'be7953')]:l([68,144,64,119,70,98,x, y],f,w)
 for i in range(7):l([67,124,65+r(-14,14),r(141,148)],c([ink,'604343']),3)
 for x,y,w in [(35,77,23),(75,75,31),(101,69,23),(53,57,31),(85,44,29),(29,46,18),(58,29,25),(88,23,16),(100,52,16),(44,76,17)]:crown(x,y,w,k)
 save('tree'+str(k))
for k in range(5):tree(k)
start(112,156)
for x,y,w in [(56,149,9),(24,141,6),(88,152,6),(69,139,4)]:
 for i in range(8):
  z=y-19*i;b(x,z-19,w,19,'224544');b(x+1,z-18,w-2,17,'608c38');b(x+1,z-18,2,16,'bada54')
  if i<2:continue
  for j in range(7):
   u=x+r(-24,24);v=z+r(-16,7);l([x,z,u,v],'324f36')
   p([u,v,u+4,v+1,u+r(-10,13),v+r(6,15)],c(['204d40','427431','90b83a','bbce34']))
save('bamboo')
start(110,155)
l([55,150,48,60,58,12],ink,9);l([52,150,45,60,55,12],'985d48',3)
for i in range(5):
 for j in [-1,1,0]:
  x=53+(34-i*6)*j;y=101-i*20+r(-6,5);l([50,y+15,x,y],ink,4);crown(x,y,20-i,2,12)
save('pine')
def grass(x,y):
 f=c(['558039','629039','c6d957','dae864'])
 for j in range(4):l([x+j,y,x+j+r(-2,1),y-r(1,5)],f)
def rock(x,y,w,h,s):
 f=c(['ab7054','c38a5e','bc7750','d79a66'] if s<0 else ['49405a','624852','775354','925e4d'])
 t=int(w*s/2)
 p([x,y,x+w,y+t,x+w,y+t+h-3,x+w-3,y+h+t,x+3,y+h,x,y+h-3],f,'433547')
 l([x+1,y+h-5,x+1,y+2,x+w-2,y+t+2],'edb678' if s<0 else 'b27b60',2)
 p([x+w-6,y+t+h-4,x+w-1,y+t+h-12,x+w-1,y+t+h-2,x+w-5,y+t+h], '68424a')
 if r(0,2)==1:l([x+6,y+s*3,x+8,y+7,x+5,y+10,x+7,y+14],'704746')
def tile(x,y,w=12,t=12,h=4,wood=False):
 a=x-w;y0=y+w//2
 p([a,y0,x+t-w,y0+t//2,x+t-w,y0+t//2+h,x-w,y0+h], '976447','65484a')
 p([x+t-w,y0+t//2,x+t,y+t//2,x+t,y+t//2+h,x+t-w,y0+t//2+h],'c08d67','664443')
 p([a,y0,x,y,x+t,y+t//2,x+t-w,y0+t//2],c(['d5a05f','b77a50'] if wood else ['f5dca4','ffebba','edd09b','ffe6b3']),'a68662')
 l([a+2,y0,x,y+1,x+t-3,y+t//2],'fff5cc' if not wood else 'ffd981')
 if r(0,4)==0:l([a+4,y0+2,a+7,y0+2,a+7,y0,a+10,y0-1],'bc996e')
for k in range(5):
 start(252,226)
 w=[108,116,94,110,98][k]
 p([126-w,70,126+w,70,181,144,119,184,64,150],ink)
 for j in range(-w,w,18):
  s=1 if j<0 else -1;x=126+j;y=70+(w-abs(j))//2
  h=r(2,3)+int(abs(j)<51)
  for i in reversed(range(h)):
   rock(x,y+i*23,18,27,s)
  for i in range(3):rock(x+i*6,y+i*3*s,6,r(6,12),s)
 p([126-w,70,126,70-w//2,126+w,70,126,70+w//2],'94bf50','395945')
 for i in range(270):
  j=r(-w,w);v=(w-abs(j))//2;u=r(-v,v);x=126+j;y=70+u
  b(x,y,r(2,8),2,c(['88b445','a3c852','a6c851']))
  if i%3==0:grass(x,y)
  if i%6==0 and abs(u)>17:b(x,y,2,2,c(['fff9c1','f99c46']))
 for j in range(-w+4,w,4):
  x=126+j;y=70+(w-abs(j))//2
  l([x,y-1,x,y+r(2,9)],c(['4b743d','72973a','769e39']),4)
  grass(x,y)
  if r(0,8)==2:crown(x,y+2,r(6,12))
 save('base'+str(k))
 original=im
 start(252,226)
 for j in range(-4,4):
  for i in range(-2,2):tile(126-12*j+12*i,70+6*(j+i))
 for j in range(32):
  x=r(-50,50);y=-x//2+c([-1,1])*r(19,28);grass(x+126,y+70)
 for x,y in [(66,56),(163,95),(95,103),(183,57)]:crown(x,y,r(9,16),c([0,4]))
 save('path'+str(k))
 original.alpha_composite(im);im=original;save('land'+str(k))
for k in range(4):
 start(86,56)
 for i in range(4):tile(16+i*14,3+i*7,14,14,11,k==3)
 if k!=3:
  for j in range(5):
   x=c([6,55])+r(1,10);grass(x,10+x//2)
 save('step'+str(k))
for k in range(3):
 start(340,164)
 clouds=[(x,109-int(40*M.sin(x/100)),r(20,48)) for x in range(48,300,29)]
 clouds+=[(r(46,294),r(89,124),r(13,34)) for i in range(23)]
 for j,f in enumerate(['87c5e7','b8e4f4','e5f8fa','fffef0']):
  for x,y,w in clouds:
   y=y-j*6;e(x,y,w,w*.68,f)
   for i in range(10):
    a=R.random()*6.28;e(x+M.sin(a)*w,y+M.cos(a)*w*.65,w*.21,w*.18,f)
 save('cloud'+str(k))



