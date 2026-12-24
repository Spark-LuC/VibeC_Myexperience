from pathlib import Path
f=Path('src/maps.ts');s=f.read_text()
s=s[:s.index('  const size')] + """  draw('glow',x,y,1.9)
  draw('star',x,y,.9)
""" + s[s.index('  if (flying)'):]
f.write_text(s)
f=Path('src/main.ts');s=f.read_text(encoding='utf8')
s=s[:s.index('const available')] + Path('art/flow.txt').read_text(encoding='utf8')+s[s.index('function frame'):]
s=s.replace('office(t, dt)','region(t,dt)').replace("draw('view' + scene, x, y, z)","draw(scene===3?'campus':'view' + scene, x, y, z)") 
s=s.replace('for (let i = 0; i < 5; i++)','for (let i = 0; i < (scene===3?0:5); i++)')
s=s.replace('arm(x, y - 53 * z, j * 53 * z, 118 * z)',"draw('',x,y-53*z,128*z,1,1,0,.5,Math.atan2(118,j*53),5*z)!.tint=0x37446b")
s=s[:s.index("      draw('lse'")]+"""      const px=x+(dt-8.93)*Math.min(88,W*.19)
      person(px,H*.82,t,Math.floor(t*9)%8,1,0,2.2)
      for(let i=0;i<6;i++)draw('leaf',(i*138+t*13)%W,(i*83+t*35)%H)
    }
"""+s[s.index('    if (scene > 0'):]
s=s[:s.index('      person(x, H * 0.82')]+"""      const foot=H*(mobile?.73:.78)
      draw('case',x-28*s,foot-16*s,s)
      if(a>1.9&&a<4.4){
        draw('shade',x,foot,.46*s)
        const j=Math.min(5,Math.floor((a-1.9)*19),Math.floor((4.4-a)*19),Math.round(4+Math.sin(a*8)))
        draw('wave'+j,x,foot,s,1,1,23/52,45/52)
      }else person(x,foot,t,-1,1,a>.8?1:0,s)
"""+s[s.index("      if (page === 'intro' && a > 1)"):]
s=s.replace("  'world',","  'world','coast','campus',...Object.keys(cities),...Array.from({length:6},(_,i)=>'wave'+i),...Array.from({length:6},(_,i)=>'work'+i),")
f.write_text(s,encoding='utf8')
