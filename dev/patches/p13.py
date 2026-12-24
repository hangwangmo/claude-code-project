p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
a=s.index("function draw(now){");s=s[:a]+open('bg.jsfrag').read()+s[a:]
a=s.index("  ctx.fillStyle='#060a13';ctx.fillRect(0,0,CW,CH);\n  let g=ctx.createRadialGradient");b=s.index("  if(!mission)return;",a)
s=s[:a]+"""  {const seed=mission?curSys*7+(zfight[curSys]||0)+1:0,key=cv.width+'x'+cv.height+':'+seed;if(bgKey!==key&&cv.width>0){bgKey=key;bgC=mkBg(cv.width,cv.height,seed)}}
  if(bgC)ctx.drawImage(bgC,0,0,CW,CH);
  ctx.fillStyle='#fff';for(let i=0;i<stars.length;i+=3){const s=stars[i];ctx.globalAlpha=reduce?.5:.2+.5*(.5+.5*Math.sin(now/700+s.p));ctx.beginPath();ctx.arc(s.x*CW,s.y*CH,s.r*.6,0,TAU);ctx.fill()}
  ctx.globalAlpha=1;
"""+s[b:]
r("ctx.strokeStyle='rgba(37,50,77,.35)';ctx.beginPath();for(let x=200;","ctx.strokeStyle='rgba(60,80,120,.14)';ctx.beginPath();for(let x=200;")
# nebula terrain
a=s.index("  for(const a of mission.neb){const g2=ctx.createRadialGradient");b=s.index("ctx.setLineDash([])}",a)+len("ctx.setLineDash([])}")
s=s[:a]+"""  for(const a of mission.neb){ctx.globalCompositeOperation='lighter';
    for(let i=0;i<10;i++){const t=i*2.4+a[0],q=i?a[2]*.6*((i*37%10)/10):0,px=a[0]+Math.cos(t)*q,py=a[1]+Math.sin(t)*q,rr=a[2]*(i?.4+(i*53%10)/25:1),cc=i%3===0?'150,110,230':i%3===1?'220,100,170':'90,150,230',g2=ctx.createRadialGradient(px,py,0,px,py,rr);
      g2.addColorStop(0,`rgba(${cc},${i?.17:.2})`);g2.addColorStop(.6,`rgba(${cc},.07)`);g2.addColorStop(1,`rgba(${cc},0)`);ctx.fillStyle=g2;ctx.beginPath();ctx.arc(px,py,rr,0,TAU);ctx.fill()}
    ctx.globalCompositeOperation='source-over';ctx.strokeStyle='rgba(170,140,240,.3)';ctx.setLineDash([3,7]);ctx.lineWidth=1/S;ctx.beginPath();ctx.arc(a[0],a[1],a[2],0,TAU);ctx.stroke();ctx.setLineDash([])}"""+s[b:]
# asteroids
r("for(let i=0;i<a[2]/3;i++){const t=i*2.399,r=Math.sqrt((i*7919%97)/97)*a[2]*.95;ctx.fillRect(a[0]+Math.cos(t)*r,a[1]+Math.sin(t)*r,2+(i%3),2+(i%2))}",
"""for(let i=0;i<a[2]/3.2;i++){const t=i*2.399,r=Math.sqrt((i*7919%97)/97)*a[2]*.95,px=a[0]+Math.cos(t)*r,py=a[1]+Math.sin(t)*r,sz=2.2+(i*31%7)*.95,n=5+i%3;
      ctx.beginPath();for(let k=0;k<n;k++){const an=k/n*TAU+i,rr=sz*(.7+((i*13+k*29)%10)/25),qx=px+Math.cos(an)*rr,qy=py+Math.sin(an)*rr;k?ctx.lineTo(qx,qy):ctx.moveTo(qx,qy)}ctx.closePath();
      ctx.fillStyle=i%4?'#5d564d':'#74675a';ctx.fill();ctx.save();ctx.clip();ctx.fillStyle='rgba(255,240,215,.3)';ctx.beginPath();ctx.arc(px-sz*.3,py-sz*.35,sz*.6,0,TAU);ctx.fill();ctx.fillStyle='rgba(0,0,0,.42)';ctx.beginPath();ctx.arc(px+sz*.4,py+sz*.45,sz*.7,0,TAU);ctx.fill();ctx.restore()}""")
# planet
a=s.index("  if(mission.planet){const P=mission.planet,g3=");b=s.index("  for(const a of mission.ast){",a)
s=s[:a]+"""  if(mission.planet){const P=mission.planet,e=mission.own,lx=P.x>800?-1:1,cc=e?['#f0d09a','#a8703a','#3e2410']:['#a9d8f8','#3f7db8','#10294a'];
    let g3=ctx.createRadialGradient(P.x,P.y,P.r*.95,P.x,P.y,P.r*1.16);g3.addColorStop(0,e?'rgba(255,190,110,.55)':'rgba(130,200,255,.55)');g3.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=g3;ctx.beginPath();ctx.arc(P.x,P.y,P.r*1.16,0,TAU);ctx.fill();
    ctx.save();ctx.beginPath();ctx.arc(P.x,P.y,P.r,0,TAU);ctx.clip();
    g3=ctx.createRadialGradient(P.x+lx*P.r*.45,P.y-P.r*.35,P.r*.1,P.x,P.y,P.r*1.05);g3.addColorStop(0,cc[0]);g3.addColorStop(.55,cc[1]);g3.addColorStop(1,cc[2]);ctx.fillStyle=g3;ctx.fillRect(P.x-P.r,P.y-P.r,P.r*2,P.r*2);
    for(let i=0;i<18;i++){const yy=P.y-P.r+((i*37+curSys*11)%100)/100*P.r*2,hh=P.r*(.025+((i*17)%10)/80),xx=P.x-P.r*.5+((i*53+curSys*7)%100)/100*P.r;ctx.fillStyle=i%3?'rgba(255,255,255,.08)':(e?'rgba(90,40,10,.25)':'rgba(20,80,55,.3)');ctx.beginPath();ctx.ellipse(xx,yy,P.r*(.3+((i*29)%10)/14),hh,0,0,TAU);ctx.fill()}
    g3=ctx.createRadialGradient(P.x+lx*P.r*.55,P.y-P.r*.35,P.r*.45,P.x+lx*P.r*.2,P.y-P.r*.1,P.r*1.45);g3.addColorStop(0,'rgba(0,0,0,0)');g3.addColorStop(1,'rgba(0,0,6,.9)');ctx.fillStyle=g3;ctx.fillRect(P.x-P.r,P.y-P.r,P.r*2,P.r*2);
    ctx.restore();ctx.strokeStyle=e?'rgba(255,200,130,.4)':'rgba(150,210,255,.4)';ctx.lineWidth=1.5/S;ctx.beginPath();ctx.arc(P.x,P.y,P.r,0,TAU);ctx.stroke()}
"""+s[b:]
open(p,'w').write(s);print('ok')
