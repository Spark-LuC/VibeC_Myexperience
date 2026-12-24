exec(open('art/art.py').read().split('for k in range(5):tree')[0])
import shapefile,numpy as np
shapes=shapefile.Reader('art/land.zip').shapes()
def noise(w,h,n):
 return np.array(Image.fromarray(np.random.default_rng(n).random((h//n,w//n)).astype('float32')).resize((w,h),Image.Resampling.BICUBIC))
def world(name,w,h,x0,y0,s,sy):
 global im,d
 start(w,h)
 for shape in shapes:
  pts=shape.points
  for i,j in zip(shape.parts,list(shape.parts[1:])+[len(pts)]):
   for offset in [-360,0,360]:
    path=[(int(x0+s*(x+offset)),int(y0-sy*y)) for x,y in pts[i:j]]
    if max(x for x,y in path)<0 or min(x for x,y in path)>w:continue
    p(path,'ffffff')
 mask=im.getchannel('A')
 a=np.array(mask)>0
 z=noise(w,h,60)*.44+noise(w,h,18)*.31+noise(w,h,6)*.12+noise(w,h,45)*.13
 ocean=np.array([[28,94,159],[32,111,177],[35,128,190],[37,145,201],[44,158,207],[62,174,214]])
 land=np.array([[30,114,94],[47,138,91],[69,160,91],[103,179,90],[142,196,93],[171,207,102],[201,216,119]])
 y,x=np.mgrid[:h,:w];lat=(y0-y)/sy;lon=(x-x0)/s
 sand=np.array([[181,148,82],[203,166,90],[218,183,99],[234,201,119],[244,219,141]])
 colormap=land[np.clip(((z-.15)*9).astype(int),0,6)]
 dry=(((lat>13)&(lat<34)&(lon>-18)&(lon<60))|((lat<-18)&(lat>-33)&(lon>115)&(lon<147))|((lat>36)&(lat<47)&(lon>65)&(lon<103)))&(z>.27)
 colormap[dry]=sand[np.clip((z*6).astype(int),0,4)][dry]
 colormap[lat+z*11>72]=[206,234,205];colormap[lat+z*11>76]=[246,250,227]
 water=ocean[np.clip(((z-.14)*7).astype(int),0,5)]
 for k,f in [(17,[46,169,209]),(9,[55,192,215]),(5,[101,220,222]),(3,[193,242,218])]:
  coast=np.array(mask.filter(ImageFilter.MaxFilter(k)))>0;water[coast]=f
 for k,f in [(5,[16,85,105]),(4,[25,103,91]),(2,[165,140,75]),(1,[251,219,135])]:water[np.roll(a,k,axis=0)]=f
 water[a]=colormap[a]
 im=Image.fromarray(water.astype('uint8')).convert('RGBA');d=ImageDraw.Draw(im)
 for i in range(w*h//99):
  x=r(6,w-7);y=r(8,h-8)
  if not a[y,x]:
   if r(0,3)==0:
    b(x,y,r(2,8),1,c(['70cce1','4db5de','a8e2e9']))
    if r(0,4)==0:b(x-2,y+2,3,1,'7ad9e5')
  elif a[y+2,x] and not dry[y,x] and lat[y,x]<65:
   if z[y,x]<.46:
    for j in range(3):
     u=x+r(-4,4);v=y+r(-1,2);e(u,v,3,2,'297852');e(u-1,v-2,2,2,c(['469749','54ac54','308a53']));b(u-2,v-4,2,1,'a8cb56')
   else:b(x,y,r(2,4),1,'c0d665')
 def peak(x,y,h):
  w=int(.95*h)
  p([x-w,y,x,y-h,x+w,y,x+3,y+2],'587558')
  p([x-w+1,y,x,y-h+1,x+2,y-4,x-4,y],'cfac72')
  p([x+1,y-h+2,x+w-1,y-1,x+4,y,x+1,y-4],'77695c')
  p([x-w//2,y-h//2,x,y-h,x+w//2,y-h//2,x+1,y-h//2-2,x-2,y-h//2+1,x-2,y-h//2-2],'fff6d9')
 for i in range(375 if s<5 else 260):
  if s<5:
   u,v=c([(-116,50),(-109,37),(-73,-17),(-70,-34),(83,31),(97,33),(42,37),(11,46),(56,55),(109,47),(29,-4),(140,-6),(148,-30)])
   x=int(x0+s*(u+r(-8,8)));y=int(y0-sy*(v+r(-7,7)))
  else:x=r(0,w-1);y=r(0,h-1)
  if 6<x<w-6 and 12<y<h-4 and a[y,x] and a[y,x+4] and a[y,x-4] and (s<5 or x<x0+115*s or x>x0+125*s):
   peak(x,y,r(5,11) if s<5 else r(9,20))
 save(name)
world('world',1240,1180,707,584,2.32,2.68)
world('east',920,850,510-121.5*20,484+31.2*20,20,20)



