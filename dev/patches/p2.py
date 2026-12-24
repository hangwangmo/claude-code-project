p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
# convoy creation
r("  {const ef=fleets.filter(f=>f.side);if(ef.length>=2)ef[1].dep=true}",
"""  {const ef=fleets.filter(f=>f.side);if(ef.length>=2)ef[1].dep=true}
  for(const sd of[0,1]){const L=fleets.filter(f=>f.side===sd);if(L.every(f=>f.src.iso))continue;
    const n=clamp(Math.round(L.reduce((t,f)=>t+f.ships,0)*.08),600,4000),c=mkFleet(L[0].src,sd?1500:110,450,sd?Math.PI:0,null),dots=[];
    for(let i=0;i<12;i++){const u=Math.random(),v=Math.random(),q=slot('sphere',u,v);dots.push({u,v,x:q[0],y:q[1],c:0})}
    fleets.push(Object.assign(c,{tr:true,auto:true,src:null,idx:-1,name:(sd?'적 ':'')+'보급부대',adm:'',ships:n,max:n,atk:0,def:.6,mob:.72,rm:1,rt:0,mr:0,wv:0,sig:-1,rank:0,lead:0,sup:100,form:'sphere',dots}))}""")
r("for(const sd of[0,1]){const L=fleets.filter(f=>f.side===sd),cm=L.reduce(","for(const sd of[0,1]){const L=fleets.filter(f=>f.side===sd&&!f.tr),cm=L.reduce(")
r("  if(!f.alive||f.rout||f['cd'+o]>0)return false;","  if(!f.alive||f.rout||f['cd'+o]>0||(f.tr&&o!=='b'))return false;")
r("function setForm(f,k){if(f.form===k||f.rout)return;","function setForm(f,k){if(f.form===k||f.rout||f.tr)return;")
# enemy think targeting
r("for(const o of foes){const sc=dist(f,o)-(o.under>0?90:0)-(1-o.ships/o.max)*120;","for(const o of foes){const sc=o.tr?dist(f,o)+(f.ai==='flank'?-350:foes.length>1?260:0):dist(f,o)-(o.under>0?90:0)-(1-o.ships/o.max)*120;")
r("    if(f.side===1&&!f.rout){f.think-=dt;if(f.think<=0){f.think=.6;think(f)}}",
"""    if(f.side===1&&!f.rout&&!f.tr){f.think-=dt;if(f.think<=0){f.think=.6;think(f)}}
    if(f.tr&&!f.rout&&f.auto&&!deploy){f.think-=dt;if(f.think<=0){f.think=.8;const L=fleets.filter(o=>o.alive&&o.side===f.side&&!o.tr&&!o.rout);
      if(L.length){const b=f.side?1:-1;let cx=0,cy=0;for(const o of L){cx+=o.x;cy+=o.y}cx=clamp(cx/L.length+b*170,40,W-40);cy/=L.length;
        let th=null;for(const o of fleets)if(o.alive&&o.side!==f.side&&!o.rout&&!o.tr&&dist(f,o)<300)th=o;
        if(th){const a=Math.atan2(f.y-th.y,f.x-th.x);cx=clamp(f.x+Math.cos(a)*160,40,W-40);cy=clamp(f.y+Math.sin(a)*160,40,H-40);if(f.cdb<=0)useOrd(f,'b')}
        f.order=Math.hypot(cx-f.x,cy-f.y)>40?{type:'move',x:cx,y:cy}:null}}}""")
r("    a.tgt=null;if(!a.alive||a.rout)continue;","    a.tgt=null;if(!a.alive||a.rout||a.tr)continue;")
r("if(o.side!==a.side&&ok(o)){const d=dist(a,o)+(o.rout?150:0);","if(o.side!==a.side&&ok(o)){const d=dist(a,o)+(o.rout?150:0)+(o.tr?140:0);")
r("      say((t.cmd?'총사령관 ':'')+t.name+' 궤멸 — '+t.adm+' '+RANK[t.rank]+' 전사',t.side?C.union:C.danger);\n      for(const o of fleets)if(o.alive)o.morale=clamp(o.morale+(o.side===t.side?(t.cmd?-20:-9):6),0,100);",
"      say(t.tr?t.name+' 궤멸 — '+(t.side?'제국':'연합')+' 함대의 물자 보급이 끊겼다':(t.cmd?'총사령관 ':'')+t.name+' 궤멸 — '+t.adm+' '+RANK[t.rank]+' 전사',t.side?C.union:C.danger);\n      for(const o of fleets)if(o.alive)o.morale=clamp(o.morale+(o.side===t.side?(t.cmd?-20:t.tr?-12:-9):6),0,100);")
r("    for(const f of fleets)if(f.alive&&!f.rout){if(f.side===dp.own){f.sup=Math.min(100,f.sup+1.5*dt);f.morale=Math.min(100,f.morale+.8*dt)}if(!f.tgt)f.sup=Math.min(100,f.sup+1.2*dt)}}",
"    const tr=[0,1].map(sd=>fleets.find(f=>f.tr&&f.side===sd&&f.alive&&!f.rout));\n    for(const f of fleets)if(f.alive&&!f.rout&&!f.tr){if(f.side===dp.own){f.sup=Math.min(100,f.sup+1.5*dt);f.morale=Math.min(100,f.morale+.8*dt)}const c=tr[f.side];f.fed=!!c&&dist(f,c)<SUPR;f.sup=Math.min(100,f.sup+(f.fed?3:f.tgt?0:.3)*dt)}}")
r("const pa=fleets.some(f=>f.side===0&&f.alive&&!f.rout),ea=fleets.some(f=>f.side===1&&f.alive&&!f.rout);","const pa=fleets.some(f=>f.side===0&&f.alive&&!f.rout&&!f.tr),ea=fleets.some(f=>f.side===1&&f.alive&&!f.rout&&!f.tr);")
r("function slot(form,u,v){","const SUPR=270;\nfunction slot(form,u,v){")
# finish
r("  const P=fleets.filter(f=>f.side===0),E=fleets.filter(f=>f.side===1);\n  const lost=","  const TR=fleets.filter(f=>f.tr);fleets=fleets.filter(f=>!f.tr);\n  const P=fleets.filter(f=>f.side===0),E=fleets.filter(f=>f.side===1);\n  const lost=")
r("    if(l.length){notes.unshift(","    if(TR.some(f=>f.side&&f.fate==='궤멸')){camp.cr+=25;l.push('적 보급부대 물자 노획, 자금 +25')}\n    if(l.length){notes.unshift(")
r("  for(const f of fleets)if(f.fate!=='궤멸'&&f.side===(win?1:0))retreat(f.src);","  if(TR.some(f=>!f.side&&f.fate==='궤멸')){const c=Math.min(camp.cr,20);camp.cr-=c;notes.push(`<tr><td>보급부대</td><td>아군 보급부대 궤멸 · 자금 −${c}</td></tr>`);log('보급부대를 잃어 자금 '+c+' 손실')}\n  for(const f of fleets)if(f.fate!=='궤멸'&&f.side===(win?1:0))retreat(f.src);")
# UI
r("<div class=\"who\">${face(f.src,34)}<div><b>${f.cmd?'★ ':''}${f.name}</b><span class=\"adm rk\">${RANK[f.rank]} ${f.adm}</span></div></div>","<div class=\"who\">${f.tr?'<span class=\"trk\">補</span>':face(f.src,34)}<div><b>${f.cmd?'★ ':''}${f.name}</b><span class=\"adm rk\">${f.tr?'비무장 · 반경 안 함대에 물자 보급':RANK[f.rank]+' '+f.adm}</span></div></div>")
r(".card.out{opacity:.4}",".card.out{opacity:.4}\n.trk{flex:0 0 34px;height:34px;display:grid;place-items:center;border:1px solid var(--line);border-radius:4px;color:#b9a4ff;font-family:\"Nanum Myeongjo\",\"AppleMyungjo\",serif;font-size:17px}")
r("(f.rout?'패주 중 · ':FORMS[f.form].n+' · ')+fmt(f.ships)+'척':f.fate;","(f.rout?'패주 중 · ':f.tr?(f.auto?'추종 · ':'수동 · '):FORMS[f.form].n+(f.fed?' · 보급 중':'')+' · ')+fmt(f.ships)+'척':f.fate;")
r("    if(f.side)es+=f.alive?f.ships:0;else ps+=f.alive?f.ships:0;","    if(!f.tr){if(f.side)es+=f.alive?f.ships:0;else ps+=f.alive?f.ships:0}")
r("  const forms=new Set([...sel].map(f=>f.form));","  {const c=fleets.find(f=>f.tr&&!f.side&&f.alive&&!f.rout),b=$('bfol');b.disabled=!c;b.setAttribute('aria-pressed',!!c&&c.auto)}\n  const forms=new Set([...sel].filter(f=>!f.tr).map(f=>f.form));")
r("function orderForm(k){for(const f of sel){if(f.form!==k){","function orderForm(k){for(const f of sel){if(!f.tr&&f.form!==k){")
r("    <button data-o=\"r\">R 사기 고무</button>","    <button data-o=\"r\">R 사기 고무</button>\n    <button id=\"bfol\" aria-pressed=\"true\">T 보급 추종</button>")
r("$('ball').onclick=selAll;","$('ball').onclick=selAll;\nfunction togFol(){const c=fleets.find(f=>f.tr&&!f.side&&f.alive&&!f.rout);if(!c||state!=='play')return;c.auto=!c.auto;if(!c.auto)c.order=null;say(c.auto?'보급부대, 주력을 따라 이동':'보급부대, 현 위치 대기',C.union);syncUI()}\n$('bfol').onclick=togFol;")
r("function selAll(){sel.clear();for(const f of fleets)if(f.side===0&&f.alive&&!f.rout)sel.add(f);","function selAll(){sel.clear();for(const f of fleets)if(f.side===0&&f.alive&&!f.rout&&!f.tr)sel.add(f);")
r("  else if(k==='a')selAll();","  else if(k==='a')selAll();\n  else if(k==='t')togFol();")
r("  if(t){for(const f of sel)f.order={type:'attack',t};","  if(t){for(const f of sel)if(!f.tr)f.order={type:'attack',t};")
r("  for(const f of sel)f.order={type:'move',x:clamp(p.x+(f.x-cx)*.8,30,W-30),y:clamp(p.y+(f.y-cy)*.8,30,H-30)};","  for(const f of sel){f.order={type:'move',x:clamp(p.x+(f.x-cx)*.8,30,W-30),y:clamp(p.y+(f.y-cy)*.8,30,H-30)};if(f.tr)f.auto=false}")
# draw
r("    if(!f.alive)continue;const F=FORMS[f.form];\n    ctx.fillStyle='rgba(114,185,255,.07)';ctx.beginPath();ctx.moveTo(f.x,f.y);ctx.arc(f.x,f.y,F.range*f.rm,f.h-F.arc,f.h+F.arc);ctx.closePath();ctx.fill();\n    ctx.strokeStyle='rgba(114,185,255,.25)';ctx.lineWidth=1/S;ctx.stroke();",
"    if(!f.alive)continue;const F=FORMS[f.form];\n    if(!f.tr){ctx.fillStyle='rgba(114,185,255,.07)';ctx.beginPath();ctx.moveTo(f.x,f.y);ctx.arc(f.x,f.y,F.range*f.rm,f.h-F.arc,f.h+F.arc);ctx.closePath();ctx.fill();\n    ctx.strokeStyle='rgba(114,185,255,.25)';ctx.lineWidth=1/S;ctx.stroke()}")
r("  for(const f of fleets){\n    if(!f.alive)continue;\n    ctx.save();ctx.translate(f.x,f.y);ctx.rotate(f.h);",
"  for(const f of fleets)if(f.tr&&f.alive&&!f.rout){ctx.strokeStyle=f.side?'rgba(240,174,69,.3)':'rgba(185,164,255,.45)';ctx.fillStyle=f.side?'rgba(240,174,69,.03)':'rgba(185,164,255,.05)';ctx.lineWidth=1/S;ctx.setLineDash([2,6]);ctx.beginPath();ctx.arc(f.x,f.y,SUPR,0,TAU);ctx.fill();ctx.stroke();ctx.setLineDash([])}\n  for(const f of fleets){\n    if(!f.alive)continue;\n    ctx.save();ctx.translate(f.x,f.y);ctx.rotate(f.h);\n    if(f.tr){ctx.globalAlpha=f.rout?.45:1;const n=Math.ceil(f.ships/f.max*f.dots.length);for(let i=0;i<n;i++){const d=f.dots[i];ctx.fillStyle=f.side?'#8a6a2c':'#4a6f9c';ctx.fillRect(d.x-6,d.y-3,12,6);ctx.fillStyle='#b9a4ff';ctx.fillRect(d.x-3,d.y-1.5,5,3);ctx.fillStyle=f.side?C.empire:C.union;ctx.fillRect(d.x+5,d.y-1.5,2.5,3)}ctx.restore();ctx.globalAlpha=1;continue}")
r("f.reform>0?'진형 변경 중':f.sup<=0?'물자 고갈':'';","f.reform>0?'진형 변경 중':f.tr?'':f.sup<=0?'물자 고갈':f.fed&&f.sup<99?'보급 중':'';")
r("<tr><td>물자</td><td>사격하면 줄고 쉬면 회복됩니다. 바닥나면 화력이 절반이 됩니다</td></tr>","<tr><td>물자</td><td>사격하면 줄고, 바닥나면 화력이 절반이 됩니다. 보급부대의 점선 반경 안에 있어야 제대로 회복됩니다</td></tr><tr><td>보급부대</td><td>양측에 하나씩 나오는 비무장 수송 선단입니다. 기본은 주력을 따라다니고(T로 추종/대기 전환), 직접 이동시킬 수도 있습니다. 궤멸하면 그 편은 보급이 끊기고 사기가 떨어집니다. 적 보급부대를 누르면 공격 대상으로 지정됩니다. 보급선이 끊긴 함대만 싸우는 쪽은 보급부대가 없습니다</td></tr>")
open(p,'w').write(s);print('ok')
