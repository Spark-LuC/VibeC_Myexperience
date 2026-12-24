exec(open('art/art.py').read().split('for k in range(5):tree')[0])
import json
start(1800,1500)
for i,f in enumerate(json.load(open('art/china.json',encoding='utf8'))['features']):
 for poly in f['geometry']['coordinates']:
  if f['geometry']['type']=='Polygon':poly=[poly]
  pts=[(round((x-88)*30),round((56-y)*35)) for x,y in poly[0]]
  if len(pts)>2:p(pts,['aacc80','c2d887','d7da8d','b0d89b','c3db93'][i%5],'78a673')
mask=im.getchannel('A')
land=im
start(1800,1500)
b(0,0,1800,1500,'71bfd4')
for size,color in [(38,'80cfd5'),(16,'98ddd6'),(8,'e6f5cf'),(5,'568a72'),(2,'dbbf7c')]:
 im.paste('#'+color,(0,size//6),mask.filter(ImageFilter.MaxFilter(2*(size//2)+1)))
im.alpha_composite(land)
for i in range(15000):
 x=r(0,1799);y=r(0,1499)
 if mask.getpixel((x,y)):
  if r(1,8)==2:
   for j in range(r(3,10)):
    u=x+r(-16,16);v=y+r(-7,7)
    e(u,v,6,3,'84aa63');e(u,v-3,4,5,'548954');e(u-1,v-5,3,4,'76aa55');b(u-3,v-8,3,2,'b0d675')
  else:b(x,y,5,2,'d5e897')
 else:b(x,y,r(4,14),1,c(['9fdcdd','88d0da']))
save('coast')
for j in range(6):
 start(52,52)
 im.alpha_composite(Image.open(out+'boy1_0.png'))
 # Pivot the forearm around a fixed elbow with a constant wrist distance.
 elbow=(35,25)
 angle=M.radians(-46-j*5)
 u=round(elbow[0]+8*M.cos(angle))
 v=round(elbow[1]+8*M.sin(angle))
 for w,f in [(7,ink),(5,'335582'),(2,'52709b')]:
  l([29,25,*elbow,u,v],f,w)
 b(u-2,v-3,5,5,ink);b(u-1,v-2,3,3,'ffba78')
 save('wave'+str(j))
for j in range(6):
 start(132,88)
 im.alpha_composite(Image.open(out+'desk.png').resize((95,58),0),(35,22))
 b(7,45,24,32,ink);b(9,47,19,27,'526180')
 im.alpha_composite(Image.open(out+'boy0_15.png'),(6,26+(3 if j==4 else 0)))
 for i in [-1,1]:
  x=28+i*5;y=54
  u=x+13;v=60+(j+i)%3
  if j==3:v=51;u=x+10
  if j==4:v=65;u=x+6
  if j==5:u=x+i*10;v=44
  for w,f in [(6,ink),(4,'355484')]:l([x,y,x+i*5,60,u,v],f,w)
  b(u-1,v-2,4,4,'ffbf81')
 b(97,49,9,10,'fff5cf');b(98,49,7,2,'734428')
 im.alpha_composite(Image.open(out+'bag.png'),(0,66));save('work'+str(j))
start(850,420)
for y in range(420):b(0,y,850,1,(min(247,116+y//2),min(235,177+y//4),218))
for x in range(0,850,35):
 y=r(122,206);b(x,y,38,280-y,'91abbb');b(x+6,y-14,12,14,'91abbb')
b(0,265,850,155,'efcf99')
for y in range(272,418,19):
 for x in range(-40,850,87):l([x+y%38,y,x+76+y%38,y],'d7b589')
for x in [140,240,610,706]:
 im.alpha_composite(Image.open(out+'tree0.png').resize((151,169),0),(x-76,118))
im.alpha_composite(Image.open(out+'school.png').resize((300,228),0),(275,55))
im.alpha_composite(Image.open(out+'lse.png').resize((38,38),0),(333,160))
for x in [140,620]:
 im.alpha_composite(Image.open(out+'tree1.png').resize((212,236),0),(x-85,94))
save('campus')

