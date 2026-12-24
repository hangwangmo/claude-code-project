import re
p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
a=s.index("// 성계: 이름");b=s.index("const PCAP=0,ECAP=15;")+len("const PCAP=0,ECAP=15;")
s=s[:a]+"""// 성계: 이름, x%, y%, 초기 소유(0 연합 / 1 제국), 수도, 지형, 특수 유형(t), 초기 기지(b)
const SYS=[
 {n:'세레스',x:5,y:50,o:0,cap:1},{n:'아리엘',x:13,y:28,o:0},{n:'노바 린',x:13,y:72,o:0,t:'yard'},{n:'칼리스',x:22,y:50,o:0,ast:A1,b:1},
 {n:'벨타',x:24,y:13,o:0,neb:N1},{n:'사리온',x:24,y:86,o:0},{n:'테오',x:32,y:32,o:0,t:'ind'},{n:'미르',x:33,y:67,o:0,neb:N1},
 {n:'리겔 문',x:40,y:9,o:0,t:'lab'},{n:'오르페',x:41,y:88,o:0,ast:A2},{n:'트리온',x:44,y:48,o:0,t:'fort',b:2},{n:'케른',x:50,y:22,o:1,ast:A3},
 {n:'하데나',x:52,y:72,o:0,t:'ind'},{n:'헬가',x:57,y:46,o:1,ast:A1,t:'fort',b:3},{n:'발트',x:60,y:9,o:1},{n:'이스카',x:62,y:88,o:1,neb:N1},
 {n:'소렌',x:67,y:30,o:1,t:'ind'},{n:'팔미라',x:68,y:65,o:1},{n:'도른',x:76,y:15,o:1,neb:N1},{n:'라헨',x:77,y:48,o:1},
 {n:'카시르',x:78,y:83,o:1,t:'lab'},{n:'벤 타라',x:86,y:31,o:1,t:'yard'},{n:'오딘 포',x:87,y:67,o:1},{n:'아르겐',x:95,y:50,o:1,cap:1}];
const EDGES=[[0,1],[0,2],[0,3],[1,3],[1,4],[2,3],[2,5],[3,6],[3,7],[4,6],[4,8],[5,7],[5,9],[6,8],[6,10],[7,10],[7,12],[8,11],[9,12],
 [10,11],[10,12],[10,13],[11,13],[11,14],[12,13],[12,15],[12,17],[13,16],[13,17],[13,19],[14,16],[14,18],[15,17],[15,20],
 [16,18],[16,19],[17,19],[17,20],[18,21],[19,21],[19,22],[20,22],[21,22],[21,23],[22,23]];
const ADJ=SYS.map(()=>[]);for(const[a,b]of EDGES){ADJ[a].push(b);ADJ[b].push(a)}
const PCAP=0,ECAP=23;
const TT={ind:['공','공업 성계 — 자금 +10/턴'],lab:['연','연구 성계 — 연구 +3/턴'],yard:['조','조선소 — 함대 보충 2배'],fort:['요','요새 성계 — 처음부터 방위 기지가 있음']};
function linked(side){const cap=side?ECAP:PCAP,ok=SYS.map(()=>false);if(camp.own[cap]!==side)return ok;const q=[cap];ok[cap]=true;while(q.length){const c=q.shift();for(const n of ADJ[c])if(!ok[n]&&camp.own[n]===side){ok[n]=true;q.push(n)}}return ok}
function reach(s){const R=new Set(ADJ[s]);for(const m of ADJ[s])if(camp.own[m]===0&&!sumAt(m,1))for(const n of ADJ[m])if(n!==s&&camp.own[n]===0&&!sumAt(n,1))R.add(n);return[...R]}"""+s[b:]
r("[[0,14000,0],[1,12000,3],[2,13000,7],[3,10000,3],[4,11000,5]]","[[0,14000,0],[1,12000,10],[2,13000,12],[3,10000,6],[4,11000,7]]")
r("[[0,15000,15,'guard'],[1,12000,10,'guard'],[2,11000,6,'strike'],[3,10000,6,'strike'],[4,9000,12,'strike'],[5,9000,11,'strike']]","[[0,15000,23,'guard'],[1,12000,13,'guard'],[2,11000,11,'strike'],[3,10000,17,'strike'],[4,9000,14,'strike'],[5,9000,15,'strike']]")
r("c.base=c.base||SYS.map((s,i)=>s.cap?2:(i===3||i===10)?1:0)","c.base=c.base||SYS.map(s=>s.cap?2:s.b||0)")
r("const crInc=()=>camp.own.reduce((t,o,i)=>t+(o===0?camp.dev[i]*5:0),0)+(camp.dip.a.on?15:0);","const crInc=()=>{const L=linked(0);return camp.own.reduce((t,o,i)=>t+(o===0&&L[i]?camp.dev[i]*5+(SYS[i].t==='ind'?10:0):0),0)+(camp.dip.a.on?15:0)};")
r("const income=()=>camp.own.filter(o=>o===0).length+2+(camp.dip.b.on?4:0);","const income=()=>{const L=linked(0);return camp.own.reduce((t,o,i)=>t+(o===0&&L[i]?1+(SYS[i].t==='lab'?3:0):0),0)+2+(camp.dip.b.on?4:0)};")
r("(보유 성계 수 + 2)","(보급선이 이어진 성계 수 + 2, 연구 성계는 +3)")
r("자금은 보유 성계의 산업 등급 합계 × 5만큼 매 턴 들어옵니다.","자금은 수도와 보급선이 이어진 성계의 산업 등급 합계 × 5만큼 매 턴 들어오고, 공업 성계는 10을 더 냅니다.")
s,n=re.subn(r"  for\(const f of camp\.fl\)if\(!f\.moved&&!f\.fought&&.*\n","""  for(const sd of[0,1]){const L=linked(sd);for(const f of camp.fl.filter(x=>x.side===sd)){
    f.iso=!(L[f.loc]||ADJ[f.loc].some(n=>L[n]));
    if(f.iso){const l=Math.round(f.ships*.06);f.ships-=l;if(!sd)log(fname(f)+', 보급선이 끊겨 '+fmt(l)+'척 이탈')}
    else if(!f.moved&&!f.fought&&camp.own[f.loc]===sd&&L[f.loc])f.ships=Math.min(f.full,Math.round(f.ships+f.full*(SYS[f.loc].cap?.2:.08)*(SYS[f.loc].t==='yard'?2:1)*(has(sd,'m2')?1.5:1)*(!sd&&f.a===4&&f.lv>=5?1.5:1)))}}
""",s);assert n==1,n
r("cmd:false,sup:100,","cmd:false,sup:src.iso?50:100,")
r("#box.wide{max-width:1100px;padding:16px;gap:10px}","#box.wide{max-width:1500px;padding:16px;gap:10px}\n.mapwrap{overflow-x:auto}")
r("#map{position:relative;aspect-ratio:100/47;","#map{position:relative;aspect-ratio:100/46;min-width:900px;")
r("#map{aspect-ratio:100/95}","")
r(".node .ch{display:flex;gap:3px}",".node .ch{display:flex;gap:3px}\n.node .nm{display:flex;align-items:center;gap:3px}\n.node u{text-decoration:none;border:1px solid currentColor;border-radius:2px;font-size:9px;padding:0 2px;line-height:1.3}\n.node s{text-decoration:none;color:var(--danger);font-size:10px}\n.node em.q{background:var(--line);color:var(--dim)}")
r("  const mine=ssel!==null?at(ssel,0):[];","  const mine=ssel!==null?at(ssel,0):[],L=linked(0),vis=SYS.map((_,i)=>c.own[i]===0||at(i,0).length>0||ADJ[i].some(n=>c.own[n]===0||at(n,0).length>0));\n  const sl=(document.querySelector('.mapwrap')||{}).scrollLeft||0,stp=$('ov').scrollTop;")
r("const tgt=fsel.size?ADJ[ssel]:[];","const tgt=fsel.size?reach(ssel):[];")
r("<i></i>${s.n}${s.ast?' ◌':''}${s.neb?' ≋':''}<span class=\"ch\">","<i></i><span class=\"nm\">${s.t?`<u>${TT[s.t][0]}</u>`:''}${s.n}${s.ast?' ◌':''}${s.neb?' ≋':''}${c.own[i]===0&&!L[i]?'<s>고립</s>':''}</span><span class=\"ch\">")
r("${pe.length?`<em class=\"e\">${pe.length}함대 ${kf(sumAt(i,1))}</em>`:''}","${pe.length&&vis[i]?`<em class=\"e\">${pe.length}함대 ${kf(sumAt(i,1))}</em>`:''}${vis[i]?'':'<em class=\"q\">?</em>'}")
r("<div id=\"map\"><svg","<div class=\"mapwrap\"><div id=\"map\"><svg")
r("h+=`</div><div id=\"panel\">`;","h+=`</div></div><div id=\"panel\">`;")
r("const s=SYS[ssel],en=at(ssel,1);","const s=SYS[ssel],en=vis[ssel]?at(ssel,1):[];")
r("${c.own[ssel]?'제국령':'연합령'}${s.cap?' · 수도':''}</span>","${c.own[ssel]?'제국령':'연합령'}${s.cap?' · 수도':''}${c.own[ssel]===0&&!L[ssel]?' · 고립(수입 없음)':''}</span>${s.t?`<span class=\"u\">${TT[s.t][1]}</span>`:''}")
r("if(!mine.length&&!en.length)h+=`<span class=\"dim\">주둔 함대 없음</span>`;","if(!vis[ssel])h+=`<span class=\"dim\">정찰 범위 밖 — 적 병력을 알 수 없습니다</span>`;else if(!mine.length&&!en.length)h+=`<span class=\"dim\">주둔 함대 없음</span>`;")
r("${f.dest!==null?' → '+SYS[f.dest].n:''}</button>","${f.iso?' · 보급 두절':''}${f.dest!==null?' → '+SYS[f.dest].n:''}</button>")
r("◌ 표시는 소행성대, ≋ 표시는 성운이 있는 성계입니다.","자국령 안에서는 한 턴에 두 칸까지 갈 수 있습니다.<br>수도와 이어지지 않은 성계는 수입이 끊기고, 보급선에서 떨어진 함대는 보충을 못 받고 매 턴 병력의 6%를 잃습니다. 적의 뒤를 끊으면 제국 함대도 똑같이 말라 갑니다. 적 함대는 아군 성계나 함대에 인접한 곳에서만 보이고, 그 밖은 ?로 표시됩니다.<br>공 = 공업(자금 +10) · 연 = 연구(+3) · 조 = 조선소(보충 2배) · 요 = 요새 · ◌ 소행성대 · ≋ 성운")
r("이웃 성계를 누르면 선택한 함대가 이동합니다.","성계를 누르면 선택한 함대가 이동합니다.")
r("if(fsel.size&&ssel!==null&&ADJ[ssel].includes(i))","if(fsel.size&&ssel!==null&&reach(ssel).includes(i))")
a=s.index("function renderMap(){");b=s.index("function renderTech(){")
seg=s[a:b];assert seg.count("  show(h,true);\n}")==1,seg.count("  show(h,true);\n}")
seg=seg.replace("  show(h,true);\n}","  show(h,true);$('ov').scrollTop=stp;const mw=document.querySelector('.mapwrap');if(mw)mw.scrollLeft=sl;\n}")
s=s[:a]+seg+s[b:]
open(p,'w').write(s);print('ok')
