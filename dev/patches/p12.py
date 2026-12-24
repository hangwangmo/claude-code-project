p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# 1 blockade in linked
r("if(!ok[n]&&camp.own[n]===side){ok[n]=true;q.push(n)}}return ok}","if(!ok[n]&&camp.own[n]===side&&!blk(n,side)){ok[n]=true;q.push(n)}}return ok}\nconst blk=(n,side)=>sumAt(n,1-side)>0&&!sumAt(n,side);\nfunction srate(i,sd){let v=SYS[i].cap?50:!sd&&camp.dep[i]?40:Math.max(10,30-4*hdist(i));if(fa(i).rep)v*=1.5;if(!sd&&camp.unpaid)v/=2;return Math.round(v)}\nconst upkeep=()=>Math.round(camp.fl.reduce((t,f)=>t+(f.side?0:f.ships),0)/2500);")
r("function fill(c){","function fill(c){c.dep=c.dep||SYS.map(()=>0);for(const f of c.fl)if(f.st==null)f.st=100;")
# end-of-turn supply
r("""    f.iso=!(L[f.loc]||ADJ[f.loc].some(n=>L[n]));
    if(f.iso){const l=Math.round(f.ships*.06);f.ships-=l;if(!sd)log(fname(f)+', 보급선이 끊겨 '+fmt(l)+'척 이탈')}
    else if(!f.moved&&!f.fought&&camp.own[f.loc]===sd&&L[f.loc])f.ships=Math.min(f.full,Math.round(f.ships+f.full*""",
"""    const own=camp.own[f.loc]===sd&&L[f.loc],near=ADJ[f.loc].some(n=>L[n]),fwd=!sd&&ADJ[f.loc].some(n=>L[n]&&camp.dep[n]);
    f.iso=!(own||near);if(f.st==null)f.st=100;
    let d=own?srate(f.loc,sd):fwd?0:near?-6:-20;if(f.moved)d=own?Math.round(d/2):d-6;if(!sd&&f.a===4&&f.lv>=5&&d<0)d=Math.round(d*.7);
    f.st=clamp(f.st+d,0,100);
    if(f.st<=0){const l=Math.round(f.ships*.06);f.ships-=l;if(!sd)log(fname(f)+', 물자가 바닥나 '+fmt(l)+'척 이탈')}
    else if(!f.moved&&!f.fought&&own)f.ships=Math.min(f.full,Math.round(f.ships+f.full*(f.st<30?.5:1)*""")
r("  camp.rp+=income();camp.cr+=crInc();","  camp.rp+=income();camp.cr+=crInc();\n  {const u=upkeep();camp.unpaid=camp.cr<u;camp.cr=Math.max(0,camp.cr-u);if(camp.unpaid)log('함대 유지비 '+u+'을(를) 대지 못했다 — 다음 턴 물자 보급이 절반으로 준다')}")
# AI
r("    if(camp.own[here]===0&&!f.iso&&f.ships>=f.full*.45)continue;\n    if(f.iso){","    if(camp.own[here]===0&&!f.iso&&f.st>=30&&f.ships>=f.full*.45)continue;\n    if(f.iso||f.st<30){")
# capture: depot destroyed + foraging
r("camp.own[i]=1-o;camp.base[i]=0;camp.zp[i]=0;camp.zt[i]=null;","camp.own[i]=1-o;camp.base[i]=0;camp.dep[i]=0;camp.zp[i]=0;camp.zt[i]=null;")
r("else log(nm[1-o]+' 함대가 '+SYS[i].n+'의 '+zname(i,k)+' 장악 ('+zcnt(i)+'/'+ZN(i)+')')}","else{log(nm[1-o]+' 함대가 '+SYS[i].n+'의 '+zname(i,k)+' 장악 ('+zcnt(i)+'/'+ZN(i)+')');if(k===1){for(const f of at(i,1-o))f.st=Math.min(100,f.st+20);log(nm[1-o]+' 함대, 시설의 비축 물자를 접수 (물자 +20)')}}}")
# battle
r("sup:src.iso?50:100,","sup:Math.max(10,src.st==null?100:src.st),smax:clamp((src.st==null?100:src.st)+20,40,100),")
r("if(L.every(f=>f.src.iso)||","if(L.every(f=>f.src.st<20)||")
r("  {const L=P;for(const f of fleets)if(!f.side&&!f.tr){","  for(const f of fleets)if(!f.tr&&f.src.st<30)f.morale=85;\n  {const L=P;for(const f of fleets)if(!f.side&&!f.tr){")
r("f.sup=Math.min(100,f.sup+(f.fed?3:f.tgt?0:.3)*dt)}}","f.sup=Math.max(f.sup,Math.min(f.smax||100,f.sup+(f.fed?3:f.tgt?0:.3)*dt))}}")
r("    else f.src.ships=Math.max(1,Math.round(f.ships));","    else{f.src.ships=Math.max(1,Math.round(f.ships));const lostTr=TR.some(t=>t.side===f.side&&t.fate==='궤멸'),gotTr=win===!f.side&&TR.some(t=>t.side!==f.side&&t.fate==='궤멸');f.src.st=clamp(Math.round(f.src.st-15-(lostTr?15:0)+(gotTr?15:0)),0,100)}")
r("l.push('적 보급부대 물자 노획, 자금 +25')","l.push('적 보급부대 물자 노획, 자금 +25 · 참전 함대 물자 +15')")
# domestic
r("  else if(k==='sup'){","  else if(k==='depot'){const i=+v;if(c.own[i]===0&&!c.dep[i]&&!SYS[i].cap&&pay(50)){c.dep[i]=1;log(SYS[i].n+'에 보급 기지 건설')}}\n  else if(k==='lift'){const f=c.fl.find(x=>!x.side&&x.idx===+v);if(f&&f.st<100&&pay(30)){f.st=Math.min(100,f.st+35);log(fname(f)+'에 물자 수송선단 도착 (물자 +35)')}}\n  else if(k==='sup'){")
r("<span>방위 기지 Lv ${c.base[i]} — 수비 시 방어 +${c.base[i]*10}%</span>","<span>방위 기지 Lv ${c.base[i]} — 수비 시 방어 +${c.base[i]*10}%</span><span>물자 보급 +${srate(i,0)}/턴${c.dep[i]?' · 보급 기지':''}</span>")
r("'<em>기지 최고</em>'}</div></div>`});","'<em>기지 최고</em>'}${s.cap?'':c.dep[i]?'<em>보급 기지 있음</em>':bt('depot:'+i,'보급 기지',50,1)}</div></div>`});")
r("${fmt(f.ships)} / ${fmt(f.full)}척</span><div class=\"row\">${bt('sup:'+f.idx,'긴급 보충 +10%',25,c.own[f.loc]===0&&f.ships<f.full)}</div>","${fmt(f.ships)} / ${fmt(f.full)}척 · 물자 <b class=\"${f.st<30?'e':'u'}\">${f.st}%</b></span><div class=\"row\">${bt('sup:'+f.idx,'긴급 보충 +10%',25,c.own[f.loc]===0&&f.ships<f.full)}${bt('lift:'+f.idx,'물자 수송 +35',30,f.st<100)}</div>")
r("<span>자금 <b class=\"u\">${c.cr}</b> · 매 턴 +${crInc()}</span>","<span>자금 <b class=\"u\">${c.cr}</b> · 매 턴 +${crInc()} · 함대 유지비 −${upkeep()}</span>")
r("긴급 보충은 자국령에 있는 함대만 받을 수 있고,","함대는 2,500척마다 매 턴 자금 1의 유지비가 들고, 못 내면 다음 턴 물자 보급이 절반으로 줍니다. 보급 기지(자금 50)를 지은 성계는 물자 보급이 +40으로 오르고, 그 이웃의 적지에 있는 함대는 물자가 줄지 않습니다. 물자 수송(자금 30)은 어디에 있는 함대에든 물자 35를 보냅니다. 긴급 보충은 자국령에 있는 함대만 받을 수 있고,")
# map
r("${f.iso?' · 보급 두절':''}","${` · 물자 <b class=\"${f.st<30?'e':''}\">${f.st}%</b>`}${f.iso?' · 보급 두절':''}")
r("const oa=c.own[a],ob=c.own[b],col=oa===ob?(oa?C.empire:C.union):C.dim;","const oa=c.own[a],ob=c.own[b],col=oa===ob?(oa?C.empire:C.union):C.dim,LL=oa?LE:L,live=oa===ob&&LL[a]&&LL[b];")
r("stroke-width=\"1\" ${oa===ob?'':'stroke-dasharray=\"4 5\"'} opacity=\".45\"","stroke-width=\"${live?1.6:1}\" ${oa!==ob?'stroke-dasharray=\"4 5\"':live?'':'stroke-dasharray=\"1 4\"'} opacity=\"${live?.75:.4}\"")
r("  const sl=(document.querySelector('.mapwrap')","  const LE=linked(1);\n  const sl=(document.querySelector('.mapwrap')")
r("${c.own[i]===0&&!L[i]?'<s>고립</s>':''}","${c.dep[i]&&c.own[i]===0?'<u>補</u>':''}${c.own[i]===0&&blk(i,0)?'<s>봉쇄</s>':c.own[i]===0&&!L[i]?'<s>고립</s>':''}")
r("<em class=\"u\">${pu.length}함대 ${kf(sumAt(i,0))}</em>","<em class=\"u\">${pu.length}함대 ${kf(sumAt(i,0))}${pu.some(f=>f.st<30)?' · 물자!':''}</em>")
a=s.index("수도와 이어지지 않은 성계는 수입이 끊기고,");b=s.index("적 함대는 아군 성계나 함대에 인접한 곳에서만 보이고",a)
s=s[:a]+"<b>보급</b> 굵은 실선이 수도와 이어진 보급선이고, 가는 점선은 끊긴 항로입니다. 수도와 이어지지 않은 성계는 수입이 끊깁니다. 적 함대만 있는 성계는 봉쇄되어 보급선이 그곳을 지나지 못하므로, 후방 한 곳을 습격당하면 그 너머 전체가 끊길 수 있습니다. 제국령도 똑같습니다. 함대마다 물자(0–100%)가 있습니다. 보급선이 닿는 자국령에서는 매 턴 차오르고(수도 +50, 보급 기지 +40, 그 밖은 수도에서 멀수록 +30에서 +10까지 줄고, 조선소는 1.5배, 이동한 턴은 절반), 보급선 옆 적지에서는 −6, 보급선에서 떨어지면 −20, 적지로 이동하면 −6이 더 줄고, 전투를 치르면 −15입니다. 물자는 전투 시작 물자와 회복 한도가 되고, 30% 아래면 사기 85로 시작하고 보충이 절반, 20% 아래면 보급부대가 나오지 못하며, 0%면 매 턴 병력의 6%를 잃습니다. 적 시설 지역을 장악하면 물자 +20, 적 보급부대를 궤멸시키고 이기면 +15입니다. "+s[b:]
r("<tr><td>물자</td><td>사격하면 줄고, 바닥나면 화력이 절반이 됩니다.","<tr><td>물자</td><td>전투 시작 물자는 함대가 전략 지도에서 지닌 물자 그대로이고, 보급부대 곁에서도 그 한도(+20)까지만 회복됩니다. 사격하면 줄고, 바닥나면 화력이 절반이 됩니다.")
# dialogue text
r("제독, 함대 하나가 보급선 밖에 있습니다. 매일 함정이 떨어져 나가고 있어요.","제독, 함대 하나가 보급선 밖에 있습니다. 물자가 바닥나면 매일 함정이 떨어져 나갑니다.")
open(p,'w').write(s);print('ok')
