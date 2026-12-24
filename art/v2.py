exec(open('art/art.py').read().split('for k in range(5):tree')[0])
import json
start(640,440)
for i,f in enumerate(json.load(open('art/china.json',encoding='utf8'))['features']):
 for poly in f['geometry']['coordinates']:
  if f['geometry']['type']=='Polygon':poly=[poly]
  pts=[(round(15+(x-73)*9),round(30+(54-y)*11)) if y>=18 else (round(457+(x-105)*4),round(376+(18-y)*3)) for x,y in poly[0]]
  if len(pts)>2:p(pts,['a6c684','c5d98e','e2df9c','b6d99e','cedc94'][i%5],'527e68')
save('china')
for n in ['bj','sh','hz','nb','gz','sz']:
 start(88,88);e(44,77,40,9,'367775');e(44,75,40,8,'95b75e')
 if n in ['bj','nb']:
  for x,y,w in [(21,65,18),(66,65,18),(44,70,27),(44,49,20)]:
   b(x-w+4,y-20,2*w-8,23,ink);b(x-w+6,y-18,2*w-12,19,'b63924' if n=='bj' else 'f7deae')
   for j in range(x-w+8,x+w-8,7):b(j,y-14,4,13,'563437');b(j,y-12,3,5,'ffbc62')
   for j in range(12):
    u=w-12+j;b(x-u,y-29+j,u*2,1,(['ffcb36','e48421'] if n=='bj' else ['304557','58717a'])[j%2])
   l([x-w-4,y-22,x-w,y-17,x+w,y-17,x+w+4,y-22],ink,3);b(x-4,y-33,8,4,'e9a52d')
  for j in range(4):b(32-j,73+j*2,24+2*j,2,['fff0be','b58b65'][j%2])
  if n=='nb':crown(16,61,14)
 elif n=='hz':
  e(44,71,42,12,'47aeca')
  for i in range(18):b(r(10,70),r(68,79),6,1,'bdefee')
  for j in range(9):d.arc((7,47+j,80,93+j),180,360,col(['50495a','f8d790','e9b673'][j%3]),2)
  l([15,69,19,32,31,21],'6d4537',5);crown(22,28,17)
  for j in range(20):
   x=r(6,39);l([x,28,x-4,r(40,65)],c(['497b36','8caf39']),2)
 elif n=='sh':
  for x in [27,44,61]:l([x,76,44,44,44,3],ink,4);l([x,76,44,44,44,3],'f6e1c0',2)
  for y,w in [(55,15),(26,10),(11,4)]:
   for j,f in enumerate([ink,'ba2652','f54a60','ff9780']):e(44-j,y-j,max(1,w-j*2),max(1,w-j*2),f)
   b(44-w,y,2*w,3,ink)
 elif n=='gz':
  for i in range(-10,11):
   l([44+i*1.6,76,44-i*1.4,19],['574e86','fd9681','eae1ba'][i%3],2)
  e(44,19,15,4,'9c3962');l([40,19,40,1],ink,2)
 else:
  for j,f in [(17,ink),(14,'357599'),(9,'68b8d0'),(4,'e1ffff')]:p([44-j,77,44-j*.5,22,44,1,44+j*.6,22,44+j,77],f)
  for y in range(25,77,5):l([35,y,53,y],'376488')
 save(n)
start(124,76)
p([1,46,64,20,122,44,122,56,61,75,1,57],'794335',ink)
p([1,46,64,20,122,44,61,66],'eaaa61',ink)
for i in range(4):b(78,52-i*3,24,3,['733f39','fff4cd'][i%2])
b(53,10,8,31,ink);b(32,1,55,34,ink);b(35,4,49,27,'36618a')
for i in range(6):b(40,7+i*3,r(9,35),1,'a8efda')
b(32,42,40,10,ink)
for j in range(3):
 for i in range(10):b(34+i*4,43+j*3,3,2,'eeeecc')
save('desk')
start(66,32);b(1,2,64,26,'b72b33');b(4,4,58,21,'f14838')
for y in [5,17]:
 for x in range(5,61,8):b(x,y,6,7,ink);b(x,y,5,4,'84bccc')
for x in [13,53]:e(x,28,4,4,ink)
save('bus')
start(28,35);b(10,0,9,19,ink);b(1,9,26,24,'733a28');b(3,11,22,20,'da8231');b(6,11,3,20,'ffcf65');b(18,11,3,20,'ac4b25');save('case')
for scene in range(5):
 start(800,420)
 for i in range(420):
  a=min(1,i/260);b(0,i,800,1,tuple(round(u*(1-a)+v*a) for u,v in zip((73,151,216) if scene<2 else (106,97,159),(201,242,238) if scene<2 else (255,184,116))))
 if scene>1:e(514,210,42,42,'fff1b2')
 for k in range(2):
  for x in range(0,800,13):
   y=r(155,235)+k*35;w=r(12,34);f=['7899b5','546c94'][k] if scene<2 else ['b48188','725777'][k]
   b(x,y,w,300-y,f);b(x+4,y-6,w//2,8,f)
   for j in range(y+4,274,8):b(x+4,j,5,3,c(['f9ca81',f]))
 if scene in [1,4]:
  for x in range(123,610,17):
   b(x,186,18,90,'a96543');b(x,178,4,95,'f5b865')
   for j in range(3):b(x+6,194+24*j,7,18,ink);b(x+7,196+24*j,3,13,'ffce72')
  x=345
  for w,y,h in [(26,129,143),(32,77,55),(23,61,18)]:
   b(x-w,y,2*w,h,ink);b(x-w+2,y+2,w*2-4,h-5,'c88544')
   for i in range(x-w+4,x+w,6):b(i,y,2,h,'ffd580')
  p([317,61,345,6,373,61],ink);p([326,57,345,12,344,57],'459080')
  e(x,104,23,23,ink);e(x,104,20,20,'ffecb8')
  for i in range(12):e(x+17*M.sin(i*.524),104+17*M.cos(i*.524),1,1,ink)
  l([333,98,345,104,357,89],ink,3)
 b(0,270,800,150,'4786a8' if scene<2 else '965e79')
 for i in range(850):b(r(0,799),r(270,420),r(5,36),2,c(['ffd487','d59488','775672'] if scene>1 else ['97cdd6','639ac6']))
 if scene==3:
  for x in range(0,800,158):im.alpha_composite(Image.open(out+'school.png').resize((235,180),0),(x,105))
  b(0,277,800,143,'ab806c')
  for y in range(280,420,14):
   for x in range(-30,800,51):b(x+y%28,y,49,12,c(['e2b891','c89c7c']))
 if scene==0:
  for i in range(4):
   for x in range(-20,830,12):e(x,365-i*3+32*M.sin(x/90),37,43,['39766a','62994b','9aba49','accf55'][i])
  b(0,371,800,49,'accf55')
  for i in range(550):
   x=r(1,797);y=r(368,419);l([x,y,x+3,y-6],'63943f',2);b(x+2,y-8,3,3,c(['fff5ad','fffefa','ffaf42']))
 elif scene!=3:
  for x in range(0,800,21):b(x,329,4,45,ink)
  b(0,328,800,6,ink);b(0,359,800,62,'583f54');b(0,363,800,10,'c28060')
 save('view'+str(scene))
start(212,212)
for i in range(36):
 x=106+99*M.sin(i*M.pi/18);y=106+99*M.cos(i*M.pi/18);l([106,106,x,y],'f3beaf');e(x,y,5,4,ink)
for j in [7,10]:d.ellipse((j,j,212-j,212-j),outline='#fff1bd',width=2)
save('eye')


