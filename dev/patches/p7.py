import re
p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
s,n=re.subn(r"  mission=\{name:SYS\[s\]\.n\+' · '\+zname\(s,zk\),.*\n","  mission=Object.assign({name:SYS[s].n+' · '+zname(s,zk),own:camp.own[s]},field(s,zk));\n",s);assert n==1
r("function briefBattle(s){","""function field(s,zk){
  const S0=SYS[s],o=camp.own[s],dx=o?1130:470,sci=['lab','obs','acad'].includes(S0.t);
  const F={ast:S0.ast||[],neb:S0.neb||[],mine:[],planet:null,depot:{x:800,y:S0.ast===A1?130:450,r:105,own:-1,v:0},label:(S0.ast?'소행성대':S0.neb?'성운':'개활 공간')+' · 중앙에 중립 보급 거점'};
  if(zk===ZN(s)-1){F.planet={x:o?1640:-40,y:450,r:200};F.ast=[[o?1020:580,170,115],[o?1020:580,730,115]];F.neb=S0.neb?[[800,450,150]]:[];F.label='행성 궤도 — 수비 측 뒤는 행성이 막고, 앞에 위성 암석대 둘'+(S0.neb?', 중앙에 성운':'')}
  else if(zk===1){F.depot={x:dx,y:450,r:120,own:o,v:o?-1:1};if(sci){F.ast=[];F.neb=[[800,450,180]];F.label='시설 앞 성운 장막'}else{F.ast=[[dx,140,120],[dx,760,120]];F.neb=S0.neb?[[800,450,140]]:[];F.label='시설 양옆 잔해대'+(S0.neb?', 중앙에 성운':'')}F.label+=' — 수비 측이 장악한 시설 거점'}
  else if(zk===2){F.ast=[];F.neb=[];F.mine=[[800,165,175],[800,735,175]];F.label='기뢰원 둘 사이의 좁은 회랑 — 기뢰원 안의 침공 함대는 계속 병력을 잃음'}
  return F;
}
function briefBattle(s){""")
r("<b>${SYS[s].ast?'소행성대':SYS[s].neb?'성운':'개활'}</b><span>전장 · ","<b>${zk===ZN(s)-1?'행성 궤도':zk===1?'시설 구역':zk===2?'기뢰 방위선':'외곽 항로'}</b><span>${field(s,zk).label} · ")
r("    else{f.x=clamp(f.x,30,W-30);f.y=clamp(f.y,30,H-30)}","""    else{f.x=clamp(f.x,30,W-30);f.y=clamp(f.y,30,H-30);
      const P=mission.planet;if(P){const d=Math.hypot(f.x-P.x,f.y-P.y)||1;if(d<P.r+45){f.x=P.x+(f.x-P.x)/d*(P.r+45);f.y=P.y+(f.y-P.y)/d*(P.r+45)}}
      f.mined=false;if(f.side!==mission.own)for(const a of mission.mine)if(Math.hypot(f.x-a[0],f.y-a[1])<a[2]){f.mined=true;f.ships=Math.max(Math.max(f.max*.04,150)+1,f.ships-f.max*.006*dt);f.morale=Math.max(0,f.morale-1.5*dt)}}""")
r("  for(const a of mission.ast){\n    ctx.fillStyle='rgba(133,147,171,.07)';","""  for(const a of mission.mine){ctx.fillStyle='rgba(239,106,91,.07)';ctx.beginPath();ctx.arc(a[0],a[1],a[2],0,TAU);ctx.fill();ctx.strokeStyle='rgba(239,106,91,.5)';ctx.setLineDash([2,6]);ctx.lineWidth=1/S;ctx.stroke();ctx.setLineDash([]);
    ctx.fillStyle='rgba(239,106,91,.75)';for(let i=0;i<a[2]/4;i++){const t=i*2.399,q=Math.sqrt((i*6151%89)/89)*a[2]*.93,x=a[0]+Math.cos(t)*q,y=a[1]+Math.sin(t)*q;ctx.fillRect(x-1.5,y-1.5,3,3);ctx.fillRect(x-3,y-.5,6,1);ctx.fillRect(x-.5,y-3,1,6)}}
  if(mission.planet){const P=mission.planet,g3=ctx.createRadialGradient(P.x-(P.x>800?70:-70),P.y-60,20,P.x,P.y,P.r);g3.addColorStop(0,mission.own?'#b98a4a':'#5f93c9');g3.addColorStop(.7,mission.own?'#5a3f1e':'#24486f');g3.addColorStop(1,'#0b1220');ctx.fillStyle=g3;ctx.beginPath();ctx.arc(P.x,P.y,P.r,0,TAU);ctx.fill();ctx.strokeStyle=mission.own?'rgba(240,174,69,.35)':'rgba(114,185,255,.35)';ctx.lineWidth=6/S;ctx.beginPath();ctx.arc(P.x,P.y,P.r+10,0,TAU);ctx.stroke()}
  for(const a of mission.ast){\n    ctx.fillStyle='rgba(133,147,171,.07)';""")
r("f.reform>0?'진형 변경 중':f.tr?'':","f.mined?'기뢰원 — 피해 중':f.reform>0?'진형 변경 중':f.tr?'':")
r("<tr><td>지형</td><td>","<tr><td>지역 전장</td><td>외곽 항로는 그 성계 고유 지형과 중앙의 중립 보급 거점, 시설 구역은 수비 측이 처음부터 쥔 시설 거점과 잔해대(연구·관측 시설은 성운 장막), 수도 방위선은 기뢰원 사이 회랑, 주성·수도는 수비 측 뒤를 행성이 막는 궤도 전장입니다</td></tr><tr><td>지형</td><td>")
open(p,'w').write(s);print('ok')
