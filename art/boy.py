exec(open('art/art.py').read())
def bag(x,y):
 b(x+2,y,9,16,'472e32');b(x,y+2,13,12,'472e32');b(x+1,y+2,11,11,'994825');b(x+2,y+1,8,11,'df8233');b(x+2,y+2,7,2,'ffbd54');b(x+2,y+7,9,6,'743825');b(x+2,y+8,8,4,'bf5b24');b(x+2,y+8,7,1,'ffb44b');b(x+6,y+6,2,3,'ffe397')
start(15,17);bag(1,0);save('bag')
for back in [0,1]:
 for a in range(16):
  start(52,52)
  sit=a in [8,9,15];bend=a in [10,11,14]
  z=7 if sit else 4 if bend else -1 if a in [1,3,5,7] else 0
  for j in [-1,1]:
   x=23+j*3;y=31+z
   t=round(5*M.sin(a*M.pi/4)*j) if a<8 else 0
   v=x+t;u=42-(max(0,t) if back else max(0,-t))
   if sit:v=x+9+(2 if a==9 else -1)*j;u=46+(2 if a==9 else -1)*j
   for w,f in [(6,'151e36'),(3,'334565' if j>0 else '242e4c')]:l([x,y,v, y+3,v,u],f,w)
   b(v-3,u-2,8,5,ink);b(v-2,u-2,5,3,'d2cebd');b(v-2,u,7,2,'fff4d4')
  x=23+(3 if bend else 0);y=19+z
  b(x-8,y+2,16,13,ink);b(x-7,y+1,14,12,'254475');b(x-6,y+1,11,3,'4975a3');b(x+4,y+2,2,10,'d88b42')
  if a not in [12,13,15]:bag(x-(10 if back else 12),y+(1 if a in [2,6] else 0))
  v=x+(-4 if back else 5);t=round(4*M.sin(a*M.pi/4)) if a<8 else 0
  u=v+1+t;g=y+12
  if bend or a in [12,13]:u=x+12;g=y+(11 if a==11 else 6)
  if a==14:u=x+7;g=y+3
  for w,f in [(6,ink),(4,'375886')]:l([v,y+5,u,g],f,w)
  b(u-2,g,5,4,ink);b(u-1,g,3,3,'ffb87a')
  if back and a!=15:bag(x-9+(1 if a in [3,4] else 0),y+(1 if a in [2,6] else 0))
  if a in [12,13]:bag(3,28)
  if a==12:
   p([u-7,g-5,u,g-3,u+8,g-6,u+8,g,u,g+3,u-7,g+1],'fff4cd','793932')
  if a==13:b(u-4,g-2,10,3,'872d2b')
  head=['     **  **          ','   ************      ',' ****************    ','  *****************  ',' ******************* ','***++****++*****+****',' **+***++++++******  ','******************** ',' ******************  ',' ****************#** ','  ****++*******#ss*  ','  ***********#sssss  ','  ****##***#sss#sss  ','   **#ss#*sssss#sss  ','   **#sssssssss#ssss ','    **#s#sssssssss#  ','     **##sssrrssss#  ','       #rrsssssss#   ','        #rrrssss#    ','          ######     ']
  for i,row in enumerate(head):
   for j,q in enumerate(row):
    if q==' ':continue
    if back and i>8 and j<17 and q not in '*+' and i<17:q='*'
    b(x-10+j,i+z+2,1,1,{'*':'192036' if i>7 else '222841','+':'414968','#':'292036','s':'ffc381','r':'df805b'}[q])
  save('boy'+str(back)+'_'+str(a))
start(80,60);e(40,30,35,10,(32,38,60,105));save('shade')
start(64,64)
for i in reversed(range(1,33)):e(32,32,i,i,(255,187,50,int(190*(1-i/33)**1.6)))
save('glow')
start(19,28)
e(9,6,4,5,ink);e(9,6,2,4,(0,0,0,0));b(2,9,15,18,ink);b(4,10,11,14,'ee8225');b(6,12,7,10,'ffda43');b(8,13,4,9,'fffbd5');b(0,8,19,3,'613337');b(1,25,17,2,'663834');b(4,8,10,1,'ed9a42');save('lamp')

