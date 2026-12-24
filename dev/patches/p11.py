p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
r("// ---------- 제독 대화 ----------","""// ---------- 제독 관계 ----------
const RKEY=(a,b)=>a<b?a+'-'+b:b+'-'+a,REL0={'0-2':60,'0-4':55,'0-1':45,'0-3':45,'1-3':50,'1-2':20,'2-4':50,'3-4':35},RLN=['불화','동료','신뢰','전우'],relLv=v=>v<25?0:v<50?1:v<75?2:3;
const relOf=(a,b)=>{const k=RKEY(a,b);return camp.rel[k]!=null?camp.rel[k]:REL0[k]!=null?REL0[k]:40};
function relAdd(a,b,n){if(a===b)return;const o=relOf(a,b),v=clamp(o+n,0,100);camp.rel[RKEY(a,b)]=v;const l0=relLv(o),l1=relLv(v);if(l1!==l0)log(PA[a].n+'·'+PA[b].n+', 관계가 「'+RLN[l1]+'」(으)로 '+(l1>l0?'깊어졌다':'나빠졌다'))}
function relAll(L,n){for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)relAdd(L[i],L[j],typeof n==='function'?n(L[i],L[j]):n)}
function bondOf(f,L){const lv=L.filter(o=>o!==f).map(o=>relLv(relOf(f.a,o.a))),hi=Math.max(-1,...lv),bad=lv.includes(0);
  const b={mr:(hi===3?.88:hi===2?.93:1)*(bad?1.08:1),atk:hi===3?1.04:1,t:[]};if(hi===3)b.t.push('전우와 함께(사기 저하 −12%, 화력 +4%)');else if(hi===2)b.t.push('신뢰하는 동료와 함께(사기 저하 −7%)');if(bad)b.t.push('불화(사기 저하 +8%)');return b}
// ---------- 제독 대화 ----------""")
r("function fill(c){","function fill(c){c.rel=c.rel||{};")
# gains
r("  for(const f of camp.fl)if(!f.side&&camp.own[f.loc]===0&&fa(f.loc).xp){","  for(let i=0;i<SYS.length;i++){const L=at(i,0).map(f=>f.a);if(L.length>1)relAll(L,1)}\n  for(const f of camp.fl)if(!f.side&&camp.own[f.loc]===0&&fa(f.loc).xp){")
r("  const notes=[];\n","  const notes=[];relAll(P.filter(f=>f.fate!=='궤멸').map(f=>f.src.a),(a,b)=>win?4:relOf(a,b)<25?-2:2);\n")
r("if(!curDlg.emp)for(const w of new Set(camp.dlgL[curDlg.id].map(l=>l[0][1]))){const f=camp.fl.find(f=>!f.side&&f.a===w);if(f)f.xp+=5}}","if(!curDlg.emp){const W=[...new Set(camp.dlgL[curDlg.id].map(l=>l[0][1]))];for(const w of W){const f=camp.fl.find(f=>!f.side&&f.a===w);if(f)f.xp+=5}relAll(W,8)}}")
r("<p class=\\\"dim\\\">대화에 참여한 제독의 경험 +5</p>" if False else "<p class=\"dim\">대화에 참여한 제독의 경험 +5</p>","<p class=\"dim\">대화에 참여한 제독의 경험 +5, 서로의 친밀도 +8</p>")
# battle effects
r("  {const X=ft(s),o=camp.own[s];for(const f of fleets){","  {const L=P;for(const f of fleets)if(!f.side&&!f.tr){const b=bondOf(f.src,L);f.mr*=b.mr;f.atk*=b.atk}}\n  {const X=ft(s),o=camp.own[s];for(const f of fleets){")
r("for(const o of fleets)if(o.alive)o.morale=clamp(o.morale+(o.side===t.side?(t.cmd?-20:t.tr?-12:-9):6),0,100);","for(const o of fleets)if(o.alive)o.morale=clamp(o.morale+(o.side===t.side?(t.cmd?-20:t.tr?-12:-9):6),0,100);\n      if(!t.side&&!t.tr)for(const o of fleets)if(o.alive&&!o.side&&!o.tr&&relOf(o.src.a,t.src.a)>=50){o.morale=Math.max(0,o.morale-8);say(o.adm+', 전우를 잃고 동요',C.danger)}")
# brief
r("통솔 ${stat(f,'l')} · 공격 ${stat(f,'a')} · 방어 ${stat(f,'d')} · 기동 ${stat(f,'m')}</span></td></tr>`","통솔 ${stat(f,'l')} · 공격 ${stat(f,'a')} · 방어 ${stat(f,'d')} · 기동 ${stat(f,'m')}${f.side?'':bondOf(f,P).t.map(t=>'<br>'+t).join('')}</span></td></tr>`")
# admiral screen
r("`<span>장비: ${f.item?","`<span>관계: ${P.filter(o=>o!==f).map(o=>{const v=relOf(f.a,o.a),l=relLv(v);return`<span class=\"${l>=2?'u':l?'dim':'e'}\">${PA[o.a].n} ${RLN[l]} ${v}</span>`}).join(' · ')||'없음'}</span>`+\n     `<span>장비: ${f.item?")
r("<button data-act=\"back\">성계 지도로</button></div><div class=\"tree\">`;\n  for(const f of P){const A=PA[f.a],nx=","<button data-act=\"back\">성계 지도로</button></div>`;\n  {const T=SYS.map((_,i)=>i).filter(i=>at(i,0).length>1);if(T.length)h+=`<div class=\"row\"><span class=\"dim\">합동 훈련(턴당 한 번, 자금 15, 참가 제독끼리 친밀도 +6)</span>${T.map(i=>`<button data-tr=\"${i}\" ${c.trn===c.turn||c.cr<15?'disabled':''}>${SYS[i].n} · ${at(i,0).map(f=>PA[f.a].n).join('·')}</button>`).join('')}</div>`}\n  h+=`<div class=\"tree\">`;\n  for(const f of P){const A=PA[f.a],nx=")
r("  else if(d.act==='adm')renderAdm();","  else if(d.tr!==undefined){const c=camp;if(c.trn!==c.turn&&c.cr>=15){c.cr-=15;c.trn=c.turn;relAll(at(+d.tr,0).map(f=>f.a),6);log(SYS[+d.tr].n+'에서 합동 훈련');save()}renderAdm()}\n  else if(d.act==='adm')renderAdm();")
r("<br><b>전리품</b> 승리하면","<br><b>관계</b> 제독 사이의 친밀도(0–100)는 불화(25 미만) · 동료 · 신뢰(50 이상) · 전우(75 이상)로 나뉩니다. 같은 성계에 주둔하면 매 턴 +1, 함께 싸워 이기면 +4(지면 +2, 불화 사이는 −2), 대화 이벤트 +8, 합동 훈련 +6입니다. 같은 전투에 신뢰하는 제독이 있으면 사기 저하 −7%, 전우가 있으면 사기 저하 −12%에 화력 +4%, 불화인 제독이 있으면 사기 저하 +8%입니다. 신뢰 이상인 제독의 함대가 궤멸하면 사기가 8 더 떨어집니다.<br><b>전리품</b> 승리하면")
open(p,'w').write(s);print('ok')
