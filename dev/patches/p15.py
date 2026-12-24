p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# helpers
r("function draw(now){","""let shkT=0;const GLW=[['#ffffff','#fff1b8','#ff9a3c','#7a1e05'],['#ffffff','#dff1ff','#6fb8ff','#0a2a66'],['#ffffff','#fff0d0','#ffb24a','#6a2a00']].map(c=>{const g=document.createElement('canvas');g.width=g.height=64;const x=g.getContext('2d'),q=x.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,c[0]);q.addColorStop(.18,c[1]);q.addColorStop(.45,c[2]+'cc');q.addColorStop(.75,c[3]+'55');q.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=q;x.fillRect(0,0,64,64);return g});
function dotAt(f){const n=Math.max(1,Math.min(f.dots.length,Math.ceil(f.ships/f.max*f.dots.length))),d=f.dots[(Math.random()*n)|0]||{x:0,y:0},c=Math.cos(f.h),q=Math.sin(f.h);return[f.x+d.x*c-d.y*q,f.y+d.x*q+d.y*c]}
function hitFx(x,y,big){const m=big?1.8:1;parts.push({t:'fl',x,y,vx:0,vy:0,life:.22,max:.22,r:14*m});
  for(let i=0;i<(big?5:2);i++)parts.push({x:x+(Math.random()-.5)*8,y:y+(Math.random()-.5)*8,vx:(Math.random()-.5)*26,vy:(Math.random()-.5)*26,life:.5+Math.random()*.4,max:.9,r:(2+Math.random()*3)*m});
  for(let i=0;i<(big?9:4);i++){const a=Math.random()*TAU,v=40+Math.random()*130;parts.push({t:'sp',x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:.3+Math.random()*.5,max:.8,r:1})}}
function boomFx(t){shkT=performance.now()+650;
  parts.push({t:'fl',x:t.x,y:t.y,vx:0,vy:0,life:.7,max:.7,r:150},{t:'sw',x:t.x,y:t.y,vx:0,vy:0,life:1.3,max:1.3,r:240},{t:'sw',x:t.x,y:t.y,vx:0,vy:0,life:.8,max:.8,r:120,d:.25});
  for(let i=0;i<50;i++){const a=Math.random()*TAU,v=Math.random()*70;parts.push({x:t.x,y:t.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:1+Math.random()*.9,max:1.9,r:3+Math.random()*7})}
  for(let i=0;i<60;i++){const a=Math.random()*TAU,v=60+Math.random()*260;parts.push({t:'sp',x:t.x,y:t.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:.6+Math.random()*1.1,max:1.7,r:1})}
  for(let i=0;i<16;i++){const d=t.dots[(Math.random()*t.dots.length)|0]||{x:0,y:0},c=Math.cos(t.h),q=Math.sin(t.h),x=t.x+d.x*c-d.y*q,y=t.y+d.x*q+d.y*c,dl=.1+Math.random()*1.4;
    parts.push({t:'fl',x,y,vx:0,vy:0,life:.3,max:.3,r:22+Math.random()*20,d:dl});
    for(let k=0;k<4;k++)parts.push({x,y,vx:(Math.random()-.5)*40,vy:(Math.random()-.5)*40,life:.7,max:.7,r:3+Math.random()*4,d:dl});
    for(let k=0;k<5;k++){const a=Math.random()*TAU,v=50+Math.random()*120;parts.push({t:'sp',x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:.5,max:.5,r:1,d:dl})}}}
function draw(now){""")
# spawn
r("if(Math.random()<dmg*.012&&parts.length<500){sfx('hit');const a=Math.random()*TAU,r=Math.random()*45;parts.push({x:t.x+Math.cos(a)*r,y:t.y+Math.sin(a)*r,vx:(Math.random()-.5)*20,vy:(Math.random()-.5)*20,life:.6,max:.6,r:2+Math.random()*3})}",
"""if(!a.tr&&parts.length<900&&Math.random()<dt*(3+Math.min(7,a.ships/1500))){const o=dotAt(a),e=dotAt(t),ms=Math.random()<.22,ex=e[0]+(Math.random()-.5)*10,ey=e[1]+(Math.random()-.5)*10;
      if(ms)parts.push({t:'ms',x:o[0],y:o[1],x2:ex,y2:ey,vx:0,vy:0,life:.55,max:.55,s:a.side});
      else{parts.push({t:'bm',x:o[0],y:o[1],x2:ex,y2:ey,vx:0,vy:0,life:.16,max:.16,s:a.side,w:Math.random()<.2?2.2:1.1});
        if(Math.random()<.55)parts.push({t:'sh',x:ex,y:ey,vx:0,vy:0,life:.3,max:.3,s:t.side,a:Math.atan2(o[1]-ey,o[0]-ex)});else hitFx(ex,ey)}}
    if(Math.random()<dmg*.012&&parts.length<900){sfx('hit');const e=dotAt(t);hitFx(e[0],e[1],true)}""")
r("for(let i=0;i<60;i++){const a=Math.random()*TAU,v=Math.random()*90;parts.push({x:t.x,y:t.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:1.4,max:1.4,r:2+Math.random()*5})}","boomFx(t);")
r("for(const p of parts){p.x+=p.vx*dt;p.y+=p.vy*dt;p.life-=dt}","for(const p of parts){if(p.d>0){p.d-=dt;continue}if(p.t==='ms'&&p.life-dt<=0)hitFx(p.x2,p.y2);p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.t==='sp'){p.vx*=1-dt*.9;p.vy*=1-dt*.9}p.life-=dt}")
# shake
r("  ctx.setTransform(DPR*S,0,0,DPR*S,DPR*OX,DPR*OY);","  {const sk=Math.max(0,(shkT-performance.now())/650),am=sk*sk*9;ctx.setTransform(DPR*S,0,0,DPR*S,DPR*(OX+(Math.random()-.5)*am),DPR*(OY+(Math.random()-.5)*am))}")
# old beams
a=s.index("  if(!paused)for(const a of fleets){\n    const t=a.tgt;");b=s.index("  for(const f of fleets)if(f.tr&&f.alive&&!f.rout){ctx.strokeStyle=f.side?'rgba(240,174,69,.3)'")
s=s[:a]+"""  if(!paused)for(const a of fleets){
    const t=a.tgt;if(!a.alive||!t||!t.alive||!(a.wv>.2))continue;
    ctx.strokeStyle=a.side?'#ffe0b0':'#d6ecff';ctx.lineWidth=1/S;ctx.globalAlpha=.8;ctx.beginPath();
    const an=Math.atan2(t.y-a.y,t.x-a.x),cx=Math.cos(an)*5,cy=Math.sin(an)*5;
    for(let k=0;k<7;k++){const q=Math.random(),x=a.x+(t.x-a.x)*q+Math.random()*22-11,y=a.y+(t.y-a.y)*q+Math.random()*22-11,sg=k%2?1:-1;ctx.moveTo(x,y);ctx.lineTo(x+cx*sg,y+cy*sg)}
    ctx.stroke();ctx.globalAlpha=1;
  }
"""+s[b:]
# engine glow under ships when moving + particle draw
a=s.index("  for(const p of parts){\n    const k=p.life/p.max;");b=s.index("  ctx.globalAlpha=1;\n  if(drag&&drag.moved")
s=s[:a]+"""  ctx.globalCompositeOperation='lighter';
  for(const p of parts){
    if(p.d>0)continue;const k=Math.max(0,Math.min(1,p.life/p.max));
    if(p.ring)continue;
    if(p.t==='bm'){const col=p.s?'#ffb04a':'#62b4ff';ctx.lineCap='round';ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(p.x2,p.y2);
      ctx.globalAlpha=k*.3;ctx.strokeStyle=col;ctx.lineWidth=p.w*5.5;ctx.stroke();ctx.globalAlpha=k*.75;ctx.lineWidth=p.w*2.2;ctx.stroke();ctx.globalAlpha=k;ctx.strokeStyle='#fff';ctx.lineWidth=p.w*.8;ctx.stroke();
      const G=GLW[p.s?2:1];ctx.globalAlpha=k;ctx.drawImage(G,p.x-7,p.y-7,14,14);ctx.drawImage(G,p.x2-9,p.y2-9,18,18)}
    else if(p.t==='ms'){const q=1-k,e=q*q*(3-2*q),x=p.x+(p.x2-p.x)*e,y=p.y+(p.y2-p.y)*e,e0=Math.max(0,e-.16),x0=p.x+(p.x2-p.x)*e0,y0=p.y+(p.y2-p.y)*e0;
      ctx.globalAlpha=.5;ctx.strokeStyle=p.s?'#ffcf90':'#bfe0ff';ctx.lineWidth=1.3;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x,y);ctx.stroke();ctx.globalAlpha=1;ctx.drawImage(GLW[0],x-4,y-4,8,8)}
    else if(p.t==='sh'){ctx.globalAlpha=k*.85;ctx.strokeStyle=p.s?'#ffd9a0':'#a8dcff';ctx.lineWidth=1.6;ctx.beginPath();ctx.arc(p.x-Math.cos(p.a)*9,p.y-Math.sin(p.a)*9,15+(1-k)*4,p.a-.8,p.a+.8);ctx.stroke();ctx.globalAlpha=k*.6;ctx.drawImage(GLW[p.s?2:1],p.x-9,p.y-9,18,18)}
    else if(p.t==='sp'){ctx.globalAlpha=k;ctx.strokeStyle=k>.5?'#fff2c8':'#ff9a4a';ctx.lineWidth=1.1;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(p.x-p.vx*.05,p.y-p.vy*.05);ctx.stroke()}
    else if(p.t==='fl'){const R=p.r*(.7+(1-k)*.9);ctx.globalAlpha=k*k;ctx.drawImage(GLW[0],p.x-R,p.y-R,R*2,R*2)}
    else if(p.t==='sw'){const q=1-k,R=p.r*(1-Math.pow(1-q,3));ctx.globalAlpha=k*.55;ctx.strokeStyle='#ffe3b0';ctx.lineWidth=1+k*5;ctx.beginPath();ctx.arc(p.x,p.y,R,0,TAU);ctx.stroke();ctx.globalAlpha=k*.18;ctx.lineWidth=12+k*10;ctx.strokeStyle='#ff9a4a';ctx.stroke()}
    else{const R=p.r*(1.5+(1-k)*2.2);ctx.globalAlpha=k*.9;ctx.drawImage(GLW[0],p.x-R,p.y-R,R*2,R*2)}
  }
  ctx.globalCompositeOperation='source-over';ctx.lineCap='butt';
  for(const p of parts)if(p.ring){const k=p.life/p.max;ctx.strokeStyle=p.ring;ctx.globalAlpha=k;ctx.lineWidth=2/S;ctx.beginPath();ctx.arc(p.x,p.y,p.r*(1.3-k*.5),0,TAU);ctx.stroke()}
"""+s[b:]
open(p,'w').write(s);print('ok')
