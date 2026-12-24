p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
css=r"""
body[data-mode="battle"] #hud,body[data-mode="battle"] #dock{background:linear-gradient(180deg,#1a2336 0,#111828 45%,#0a0f1a 100%);box-shadow:inset 0 1px 0 rgba(160,190,235,.16),inset 0 -1px 0 rgba(0,0,0,.6);position:relative}
body[data-mode="battle"] #hud{border-bottom:1px solid #000}
body[data-mode="battle"] #dock{border-top:1px solid #000}
body[data-mode="battle"] #hud::after,body[data-mode="battle"] #dock::before{content:"";position:absolute;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,rgba(114,185,255,.7) 20%,rgba(114,185,255,.25) 50%,rgba(240,174,69,.7) 80%,transparent);pointer-events:none}
body[data-mode="battle"] #hud::after{bottom:-2px} body[data-mode="battle"] #dock::before{top:-2px}
body[data-mode="battle"] #mname{font-size:12px;letter-spacing:.08em;color:#9fb0cc;padding:3px 8px;border:1px solid #2a3855;border-radius:2px;background:rgba(0,0,0,.35)}
body[data-mode="battle"] #force{font-size:14px;font-weight:600;font-family:ui-monospace,"SF Mono",Menlo,monospace;gap:4px 10px}
body[data-mode="battle"] #fp{text-shadow:0 0 8px rgba(114,185,255,.7)} body[data-mode="battle"] #fe{text-shadow:0 0 8px rgba(240,174,69,.7)}
body[data-mode="battle"] #force .bar{height:14px;border-radius:1px;border:1px solid #000;box-shadow:0 0 0 1px #2c3a58,inset 0 0 6px rgba(0,0,0,.6);position:relative;background:linear-gradient(180deg,#ffc76a,#c07a1c)}
body[data-mode="battle"] #force .bar i{background:linear-gradient(180deg,#9ad0ff,#2f79c4);border-right:2px solid #fff;box-shadow:2px 0 8px #fff;transition:width .3s}
body[data-mode="battle"] #force .bar::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 9px,rgba(0,0,0,.55) 9px 10px),linear-gradient(180deg,rgba(255,255,255,.28),transparent 45%);pointer-events:none}
body[data-mode="battle"] #force .bar::before{content:"";position:absolute;left:50%;top:-2px;bottom:-2px;width:1px;background:#fff;opacity:.6;z-index:1}
body[data-mode="battle"] #ctl button,body[data-mode="battle"] #forms button{background:linear-gradient(180deg,#2a3650,#161e30 55%,#10172a);border:1px solid #05080f;border-radius:3px;box-shadow:inset 0 1px 0 rgba(190,215,255,.22),inset 0 -2px 0 rgba(0,0,0,.45),0 1px 2px rgba(0,0,0,.7);letter-spacing:.03em;text-shadow:0 1px 0 #000}
body[data-mode="battle"] #ctl button:hover:not(:disabled),body[data-mode="battle"] #forms button:hover:not(:disabled){background:linear-gradient(180deg,#34446a,#1b2640 55%,#131c33);border-color:#05080f}
body[data-mode="battle"] #ctl button:active:not(:disabled),body[data-mode="battle"] #forms button:active:not(:disabled){transform:translateY(1px);box-shadow:inset 0 2px 4px rgba(0,0,0,.7)}
body[data-mode="battle"] #ctl button[aria-pressed="true"],body[data-mode="battle"] #forms button[aria-pressed="true"]{background:linear-gradient(180deg,#bfe2ff,#5aa9f0 60%,#3d86cc);color:#04101f;text-shadow:none;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 0 12px rgba(114,185,255,.65)}
body[data-mode="battle"] #forms button[data-o]{border-left:3px solid #b9a4ff}
body[data-mode="battle"] #forms button[data-f]{border-left:3px solid var(--union)}
body[data-mode="battle"] #bmenu{border-left:3px solid var(--danger)}
body[data-mode="battle"] #forms small{font-size:12px;border-left:1px solid #2a3855;padding-left:10px}
body[data-mode="battle"] .card{position:relative;flex-basis:204px;background:linear-gradient(180deg,rgba(24,34,56,.95),rgba(8,12,22,.98));border:1px solid #05080f;border-radius:2px;box-shadow:inset 0 0 0 1px #26334f,inset 0 1px 0 rgba(190,215,255,.18),0 2px 4px rgba(0,0,0,.6);padding:7px 9px 8px}
body[data-mode="battle"] .card::before,body[data-mode="battle"] .card::after{content:"";position:absolute;width:9px;height:9px;border:2px solid #53688f;pointer-events:none}
body[data-mode="battle"] .card::before{left:2px;top:2px;border-right:0;border-bottom:0} body[data-mode="battle"] .card::after{right:2px;bottom:2px;border-left:0;border-top:0}
body[data-mode="battle"] .card.sel{box-shadow:inset 0 0 0 1px var(--union),inset 0 0 18px rgba(114,185,255,.22),0 0 12px rgba(114,185,255,.45)}
body[data-mode="battle"] .card.sel::before,body[data-mode="battle"] .card.sel::after{border-color:#fff}
body[data-mode="battle"] .card.out{opacity:.45;filter:grayscale(.8)}
body[data-mode="battle"] .card .n{font-family:ui-monospace,"SF Mono",Menlo,monospace;font-size:11px;color:#b8c7e0}
body[data-mode="battle"] .card .meter{position:relative;overflow:visible;margin-left:30px;height:6px;border-radius:0;background:#05080f;box-shadow:0 0 0 1px #26334f}
body[data-mode="battle"] .card .meter i{box-shadow:0 0 6px currentColor;transition:width .25s}
body[data-mode="battle"] .card .meter::before{position:absolute;left:-30px;top:-4px;font-size:9px;line-height:14px;color:#8fa0bd;letter-spacing:.05em}
body[data-mode="battle"] .card .meter.s::before{content:"병력"} body[data-mode="battle"] .card .meter.m::before{content:"사기"} body[data-mode="battle"] .card .meter.p::before{content:"물자"}
body[data-mode="battle"] .card .meter::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 6px,#05080f 6px 7px);pointer-events:none}
body[data-mode="battle"] .card .meter.s{color:var(--union)} body[data-mode="battle"] .card .meter.m{color:var(--ok)} body[data-mode="battle"] .card .meter.p{color:#b9a4ff}
"""
r("#ov{position:absolute;inset:0;display:flex;",css.strip()+"\n#ov{position:absolute;inset:0;display:flex;")
# selection reticle
r("ctx.strokeStyle=C.union;ctx.lineWidth=1.5/S;ctx.beginPath();ctx.arc(f.x,f.y,72,0,TAU);ctx.stroke();",
"""{const rt=performance.now()/2600;ctx.strokeStyle='rgba(114,185,255,.35)';ctx.lineWidth=1/S;ctx.beginPath();ctx.arc(f.x,f.y,72,0,TAU);ctx.stroke();
      ctx.strokeStyle='#bfe2ff';ctx.lineWidth=2.4/S;for(let k=0;k<4;k++){const a0=rt+k*TAU/4;ctx.beginPath();ctx.arc(f.x,f.y,76,a0-.28,a0+.28);ctx.stroke();ctx.beginPath();ctx.moveTo(f.x+Math.cos(a0)*76,f.y+Math.sin(a0)*76);ctx.lineTo(f.x+Math.cos(a0)*86,f.y+Math.sin(a0)*86);ctx.stroke()}
      ctx.strokeStyle='rgba(255,255,255,.75)';ctx.lineWidth=1.4/S;ctx.beginPath();ctx.moveTo(f.x,f.y);ctx.lineTo(f.x+Math.cos(f.h)*96,f.y+Math.sin(f.h)*96);ctx.setLineDash([3,5]);ctx.stroke();ctx.setLineDash([])}""")
a=s.index("  ctx.textAlign='center';ctx.textBaseline='top';\n  for(const f of fleets){\n    if(!f.alive)continue;\n    const x=OX+f.x*S,y=OY+f.y*S+Math.max(30,76*S);")
b=s.index("  if(paused&&state==='play'){ctx.textAlign='center';ctx.font='800 20px")
new=r"""  // 전술 화면 테두리: 비네트, 주사선, 모서리 괄호
  {const g=ctx.createRadialGradient(CW/2,CH/2,Math.min(CW,CH)*.42,CW/2,CH/2,Math.max(CW,CH)*.72);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,3,10,.62)');ctx.fillStyle=g;ctx.fillRect(0,0,CW,CH);
    ctx.fillStyle='rgba(120,170,230,.022)';for(let y=0;y<CH;y+=3)ctx.fillRect(0,y,CW,1);
    ctx.strokeStyle='rgba(150,195,245,.55)';ctx.lineWidth=1.5;const L=26,m=8;ctx.beginPath();
    for(const[cx,cy,sx,sy]of[[m,m,1,1],[CW-m,m,-1,1],[m,CH-m,1,-1],[CW-m,CH-m,-1,-1]]){ctx.moveTo(cx+sx*L,cy);ctx.lineTo(cx,cy);ctx.lineTo(cx,cy+sy*L)}ctx.stroke();
    ctx.strokeStyle='rgba(150,195,245,.3)';ctx.lineWidth=1;ctx.beginPath();for(let i=1;i<20;i++){const x=CW*i/20,l=i%5?4:9;ctx.moveTo(x,CH-m);ctx.lineTo(x,CH-m-l)}for(let i=1;i<12;i++){const y=CH*i/12,l=i%3?4:9;ctx.moveTo(m,y);ctx.lineTo(m+l,y)}ctx.stroke()}
  const MONO='ui-monospace,"SF Mono",Menlo,monospace',KR='"IBM Plex Sans KR","Apple SD Gothic Neo",sans-serif';
  ctx.textBaseline='top';
  for(const f of fleets){
    if(!f.alive)continue;
    const col=f.rout?C.dim:(f.side?C.empire:C.union),fx=OX+f.x*S,fy=OY+f.y*S,y=fy+Math.max(34,80*S);
    const nm=(f.cmd?'★ ':'')+f.name+(f.rout?' 패주':''),num=fmt(f.ships);
    const stt=f.fxv>0?'일제 사격':f.fxg>0?'방어 태세':f.fxb>0?'전속 기동':f.mined?'기뢰원 — 피해 중':f.reform>0?'진형 변경 중':f.tr?'':f.sup<=0?'물자 고갈':f.fed&&f.sup<99?'보급 중':'';
    ctx.font='600 11px '+KR;const w1=ctx.measureText(nm).width;ctx.font='600 11px '+MONO;const w2=ctx.measureText(num).width;
    const bw=Math.max(92,w1+w2+22),bh=stt?44:31,x0=Math.round(fx-bw/2),y0=Math.round(y);
    ctx.strokeStyle=col;ctx.globalAlpha=.5;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(fx,fy+Math.max(14,40*S));ctx.lineTo(fx,y0);ctx.stroke();ctx.globalAlpha=1;
    ctx.fillStyle='rgba(4,8,16,.78)';ctx.fillRect(x0,y0,bw,bh);ctx.fillStyle=col;ctx.fillRect(x0,y0,3,bh);
    ctx.strokeStyle=col;ctx.globalAlpha=.45;ctx.strokeRect(x0+.5,y0+.5,bw-1,bh-1);ctx.globalAlpha=1;
    ctx.textAlign='left';ctx.font='600 11px '+KR;ctx.fillStyle=col;ctx.fillText(nm,x0+8,y0+4);
    ctx.textAlign='right';ctx.font='600 11px '+MONO;ctx.fillStyle='#eef4ff';ctx.fillText(num,x0+bw-6,y0+4);
    const mw=bw-14,mx=x0+8;
    ctx.fillStyle='#05080f';ctx.fillRect(mx,y0+20,mw,3);ctx.fillRect(mx,y0+25,mw,2);
    ctx.fillStyle=f.morale<40?C.danger:C.ok;ctx.fillRect(mx,y0+20,mw*f.morale/100,3);ctx.fillStyle='#b9a4ff';ctx.fillRect(mx,y0+25,mw*f.sup/100,2);
    ctx.fillStyle='rgba(4,8,16,.9)';for(let k=1;k<10;k++)ctx.fillRect(mx+mw*k/10,y0+20,1,7);
    if(stt){const warn=f.mined||f.sup<=0&&!f.tr;ctx.textAlign='left';ctx.font='10px '+KR;ctx.fillStyle=warn&&Math.floor(performance.now()/350)%2?C.danger:warn?'#ffd0c8':C.ink;ctx.fillText('▸ '+stt,x0+8,y0+30)}
    if(f.under>0&&!f.rout){ctx.strokeStyle=C.danger;ctx.globalAlpha=Math.min(1,f.under)*.8;ctx.strokeRect(x0-1.5,y0-1.5,bw+3,bh+3);ctx.globalAlpha=1}
  }
  // 교전 시계와 축척
  {const mm=Math.floor(time/60),ss=Math.floor(time%60),tx='T+'+String(mm).padStart(2,'0')+':'+String(ss).padStart(2,'0');
    ctx.font='600 13px '+MONO;ctx.textAlign='right';const tw=ctx.measureText(tx).width;ctx.fillStyle='rgba(4,8,16,.7)';ctx.fillRect(CW-tw-34,14,tw+18,24);ctx.strokeStyle='rgba(150,195,245,.4)';ctx.strokeRect(CW-tw-33.5,14.5,tw+17,23);
    ctx.fillStyle=paused?C.empire:'#cfe4ff';ctx.fillText(tx,CW-25,19);
    const sl=200*S;ctx.strokeStyle='rgba(190,215,250,.7)';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(22,CH-26);ctx.lineTo(22,CH-20);ctx.lineTo(22+sl,CH-20);ctx.lineTo(22+sl,CH-26);ctx.moveTo(22+sl/2,CH-20);ctx.lineTo(22+sl/2,CH-24);ctx.stroke();
    ctx.font='10px '+MONO;ctx.textAlign='left';ctx.fillStyle='rgba(190,215,250,.8)';ctx.fillText('0.2 광초',22,CH-40)}
  // 전술 레이더
  if(CW>700){const rw=176,rh=rw*H/W,rx=CW-rw-18,ry=CH-rh-18;
    ctx.fillStyle='rgba(3,8,16,.8)';ctx.fillRect(rx,ry,rw,rh);ctx.strokeStyle='rgba(150,195,245,.5)';ctx.lineWidth=1;ctx.strokeRect(rx+.5,ry+.5,rw-1,rh-1);
    ctx.strokeStyle='rgba(150,195,245,.13)';ctx.beginPath();for(let i=1;i<4;i++){ctx.moveTo(rx+rw*i/4,ry);ctx.lineTo(rx+rw*i/4,ry+rh)}for(let i=1;i<3;i++){ctx.moveTo(rx,ry+rh*i/3);ctx.lineTo(rx+rw,ry+rh*i/3)}ctx.stroke();
    ctx.save();ctx.beginPath();ctx.rect(rx,ry,rw,rh);ctx.clip();const k=rw/W;
    for(const a of mission.ast){ctx.fillStyle='rgba(160,150,135,.28)';ctx.beginPath();ctx.arc(rx+a[0]*k,ry+a[1]*k,a[2]*k,0,TAU);ctx.fill()}
    for(const a of mission.mine){ctx.fillStyle='rgba(239,106,91,.22)';ctx.beginPath();ctx.arc(rx+a[0]*k,ry+a[1]*k,a[2]*k,0,TAU);ctx.fill()}
    if(mission.planet){const P=mission.planet;ctx.fillStyle='rgba(150,195,245,.3)';ctx.beginPath();ctx.arc(rx+P.x*k,ry+P.y*k,P.r*k,0,TAU);ctx.fill()}
    const sw=(performance.now()/2400%1)*rw;const sg=ctx.createLinearGradient(rx+sw-40,0,rx+sw,0);sg.addColorStop(0,'rgba(114,185,255,0)');sg.addColorStop(1,'rgba(114,185,255,.2)');ctx.fillStyle=sg;ctx.fillRect(rx+sw-40,ry,40,rh);
    for(const f of fleets){if(!f.alive)continue;const px=rx+f.x*k,py=ry+f.y*k,c2=f.side?C.empire:C.union;ctx.fillStyle=c2;ctx.globalAlpha=f.rout?.45:1;
      if(f.tr){ctx.fillRect(px-2,py-2,4,4)}else{ctx.save();ctx.translate(px,py);ctx.rotate(f.h);ctx.beginPath();ctx.moveTo(6,0);ctx.lineTo(-4,-4);ctx.lineTo(-4,4);ctx.closePath();ctx.fill();ctx.restore()}
      if(sel.has(f)){ctx.strokeStyle='#fff';ctx.strokeRect(px-6.5,py-6.5,13,13)}ctx.globalAlpha=1}
    ctx.restore();ctx.font='9px '+MONO;ctx.textAlign='left';ctx.fillStyle='rgba(190,215,250,.8)';ctx.fillText('전술 레이더',rx+4,ry-13)}
  // 통신 기록
  ctx.textAlign='left';ctx.font='500 13px '+KR;
  msgs.forEach((m,i)=>{const yy=Math.max(14,OY+12)+i*24,xx=Math.max(18,OX+14),tw=ctx.measureText(m.t).width;ctx.globalAlpha=Math.min(1,m.life);ctx.fillStyle='rgba(4,8,16,.72)';ctx.fillRect(xx-6,yy-4,tw+20,21);ctx.fillStyle=m.c;ctx.fillRect(xx-6,yy-4,3,21);ctx.fillText(m.t,xx+5,yy)});
  ctx.globalAlpha=1;
"""
s=s[:a]+new+s[b:]
open(p,'w').write(s);print('ok')
