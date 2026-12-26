# 자원 행성(금속·결정) · 채굴 기지 · 자원 소비 체계
import io
P='src/starfront.html'
s=io.open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70])
    s=s.replace(a,b)

# --- 데이터 ---
r("const SYS0=SYS.map(s=>({...s}))",
  "for(const[i,k,q]of[[3,'m',2],[6,'m',2],[12,'m',3],[4,'c',2],[9,'c',2],[10,'c',3]]){SYS[i].res={k,r:q};SYS[SYS.length-1-i].res={k,r:q}}\nconst SYS0=SYS.map(s=>({...s}))")
r("const POW={a:",
  """const RSN={m:'금속',c:'결정'},RSD={m:'티타늄 광석 행성',c:'에테르 결정 행성'},MNC=[40,70,110],TCY=[10,18,28,40],RFM=[10,18,28],r1=v=>Math.round(v*10)/10;
const mineOn=i=>camp.own[i]===0&&!!SYS[i].res&&camp.mine[i]>0&&!(camp.zp[i]&2);
const resInc=k=>{const L=linked(0);return SYS.reduce((t,s,i)=>t+(s.res&&s.res.k===k&&L[i]&&mineOn(i)?s.res.r*camp.mine[i]:0),0)+(camp.own[PCAP]===0?(k==='m'?3:2):0)};
const eDep=()=>SYS.reduce((t,s,i)=>t+(s.res&&s.res.k==='m'&&camp.own[i]===1?1:0),0),eRep=()=>clamp(.7+.1*eDep(),.7,1.2);
const tcy=t=>TCY[t.g-1],canRes=t=>camp.rp>=t.c&&camp.cy>=tcy(t);
const POW={a:""")
r("if(c.cr==null)c.cr=60;","if(c.cr==null)c.cr=60;if(c.mt==null){c.mt=40;c.cy=20}c.mine=c.mine||SYS.map((s,i)=>s.res?(s.o===1||i===3||i===4?1:0):0);")

# --- 턴 처리 ---
r("camp.own[i]=1-o;camp.base[i]=0;camp.dep[i]=0;","camp.own[i]=1-o;camp.base[i]=0;camp.dep[i]=0;camp.mine[i]=Math.min(1,camp.mine[i]);")
r("  for(const sd of[0,1]){const L=linked(sd);for(const f of camp.fl.filter(x=>x.side===sd)){","  const RQ=[];\n  for(const sd of[0,1]){const L=linked(sd);for(const f of camp.fl.filter(x=>x.side===sd)){")
r("else if(!f.moved&&!f.fought&&own)f.ships=Math.min(f.full,Math.round(f.ships+f.full*(f.st<30?.5:1)*(.08+hb(f.loc)*.4)*(fa(f.loc).rep||1)*(has(sd,'m2')?1.5:1)*(!sd&&f.a===4&&f.lv>=5?1.5:1)))}}",
  """else if(!f.moved&&!f.fought&&own){const g=Math.min(f.full,Math.round(f.ships+f.full*(f.st<30?.5:1)*(.08+hb(f.loc)*.4)*(fa(f.loc).rep||1)*(has(sd,'m2')?1.5:1)*(!sd&&f.a===4&&f.lv>=5?1.5:1)*(sd?eRep():1)))-f.ships;if(sd)f.ships+=g;else if(g>0)RQ.push([f,g])}}}
  if(RQ.length){const tot=RQ.reduce((t,x)=>t+x[1],0),nd=tot/400,k=nd<=camp.mt?1:.3+.7*camp.mt/nd,use=Math.min(camp.mt,nd);camp.mt=r1(camp.mt-use);let got=0;for(const[f,g]of RQ){const x=Math.round(g*k);f.ships+=x;got+=x}
    log(k<1?'금속 부족 — 함대 보충이 '+Math.round(k*100)+'%로 줄었다 ('+fmt(got)+'척 보충)':'금속 '+r1(use)+'을(를) 써서 '+fmt(got)+'척 보충')}""")
r("camp.rp+=income();camp.cr+=crInc();","camp.rp+=income();camp.cr+=crInc();camp.mt=r1(camp.mt+resInc('m'));camp.cy+=resInc('c');")
r("const cr=Math.floor(kill/300);camp.cr+=cr;","const cr=Math.floor(kill/300);camp.cr+=cr;const sal=Math.floor(kill/1000);camp.mt=r1(camp.mt+sal);")
r("if(cr)l.push('자금 +'+cr);","if(cr)l.push('자금 +'+cr);if(sal)l.push('잔해 회수 금속 +'+sal);")

# --- 행동 ---
r("pay=n=>c.cr>=n&&(c.cr-=n,true);","pay=(n,m=0,y=0)=>c.cr>=n&&c.mt>=m&&c.cy>=y&&(c.cr-=n,c.mt=r1(c.mt-m),c.cy-=y,true);")
r("era(0)>=lv+1&&pay(RFC[lv])","era(0)>=lv+1&&pay(RFC[lv],RFM[lv])")
r("era(0)>=3&&pay(100)","era(0)>=3&&pay(100,15,20)")
r("c.base[i]<3&&pay(60*(c.base[i]+1))","c.base[i]<3&&pay(60*(c.base[i]+1),15*(c.base[i]+1))")
r("!SYS[i].cap&&pay(50)","!SYS[i].cap&&pay(50,10)")
r("f.ships<f.full&&pay(25))","f.ships<f.full&&pay(25,8))")
r("c.own[PCAP]===0&&pay(160)","c.own[PCAP]===0&&pay(160,60)")
r("  else if(k==='depot')","""  else if(k==='mine'){const i=+v;if(c.own[i]===0&&SYS[i].res&&c.mine[i]<3&&pay(MNC[c.mine[i]])){c.mine[i]++;log(SYS[i].n+' 채굴 기지 → Lv '+c.mine[i]+' ('+RSN[SYS[i].res.k]+' +'+SYS[i].res.r*c.mine[i]+'/턴)')}}
  else if(k==='mkt'){const b=c.dip.a.on?1:0;
    if(v==='bm'&&pay(MKT.bm[b])){c.mt=r1(c.mt+10);log('상업동맹에서 금속 10 구매')}
    else if(v==='bc'&&pay(MKT.bc[b])){c.cy+=10;log('상업동맹에서 결정 10 구매')}
    else if(v==='sm'&&c.mt>=10){c.mt=r1(c.mt-10);c.cr+=MKT.sm;log('금속 10 매각, 자금 +'+MKT.sm)}
    else if(v==='sc'&&c.cy>=10){c.cy-=10;c.cr+=MKT.sc;log('결정 10 매각, 자금 +'+MKT.sc)}}
  else if(k==='depot')""")
r("const RSN={m:","const MKT={bm:[30,24],bc:[40,32],sm:12,sc:16};\nconst RSN={m:")
r("'세레스에서 제'","SYS[PCAP].n+'에서 제'")
r("수도 세레스에 8,000척","수도 ${SYS[PCAP].n}에 8,000척")

# --- 기술 ---
r("camp.tech.includes(k)||camp.rp<t.c||era(0)<t.g","camp.tech.includes(k)||!canRes(t)||era(0)<t.g")
r("camp.rp-=t.c;camp.tech.push(k);","camp.rp-=t.c;camp.cy-=tcy(t);camp.tech.push(k);")
r("open=eok&&pre,can=open&&c.rp>=t.c;","open=eok&&pre,can=open&&canRes(t);")
r("pre?(can?'연구':'점수 부족'):'선행 기술 필요'} · ${t.c}점</button>","pre?(can?'연구':c.rp<t.c?'점수 부족':'결정 부족'):'선행 기술 필요'} · ${t.c}점 · 결정 ${tcy(t)}</button>")
r("<div><span>턴당 연구</span><b>+${income()}</b></div><div><span>기술 세대</span>","<div><span>턴당 연구</span><b>+${income()}</b></div><div><span>결정</span><b class=\"u\">${c.cy}<small> +${resInc('c')}/턴</small></b></div><div><span>기술 세대</span>")
r("연구 성계는 +3.</span>","연구 성계는 +3. 기술마다 연구 점수와 함께 결정이 듭니다(세대별 10 / 18 / 28 / 40). 결정은 결정 행성의 채굴 기지에서 나옵니다.</span>")
r("!c.tech.includes(t.k)&&c.rp>=t.c&&(t.r||[])","!c.tech.includes(t.k)&&canRes(t)&&era(0)>=t.g&&(t.r||[])")

# --- 지도 ---
r("<button data-act=\"home\">내정 · 자금 ${c.cr}</button>","<button data-act=\"home\">내정 · 자금 ${c.cr} · 금속 ${Math.floor(c.mt)} · 결정 ${c.cy}</button>")
r("data-sys=\"${i}\"><i></i><span class=\"nm\"><u>${FT[s.t].b}</u>","data-sys=\"${i}\"><i>${s.res?`<var class=\"pln ${s.res.k}\"></var>`:''}</i><span class=\"nm\"><u>${FT[s.t].b}</u>${s.res?`<u class=\"rs ${s.res.k}\">${RSN[s.res.k][0]}${c.own[i]===0?c.mine[i]:''}</u>`:''}")
r("<span class=\"u\">${s.tn} — ${FT[s.t].d}</span>","<span class=\"u\">${s.tn} — ${FT[s.t].d}</span>${s.res?`<span class=\"rsl ${s.res.k}\">${RSD[s.res.k]} · 매장 ${s.res.r>2?'풍부':'보통'}${c.own[ssel]?' · 점령하면 채굴 기지 Lv 1을 접수':c.mine[ssel]?` · 채굴 기지 Lv ${c.mine[ssel]} · ${mineOn(ssel)&&L[ssel]?RSN[s.res.k]+' +'+s.res.r*c.mine[ssel]+'/턴':'채굴 중단'}`:' · 미개발 (내정에서 채굴 기지 건설)'}</span>`:''}")
r("<b>보급</b> 굵은 실선이 수도와 이어진 보급","<b>자원</b> 이름 옆에 <u class=\"rs m\">금</u>·<u class=\"rs c\">결</u> 표시가 붙은 성계에는 자원 행성이 있습니다(숫자는 채굴 기지 단계). 내정에서 채굴 기지를 지으면 매 턴 금속과 결정이 들어옵니다. 금속은 함선 보충·건조·개조·기지 건설에, 결정은 기술 연구와 특수 개장에 씁니다. 풍부한 광상은 전선 한가운데에 있고, 적의 자원 성계를 점령하면 채굴 기지 Lv 1을 그대로 넘겨받습니다. 보급선이 끊기거나 시설 지역을 빼앗긴 성계는 채굴이 멈춥니다.<br><b>보급</b> 굵은 실선이 수도와 이어진 보급")
r("승리하면 적 손실의 8%를 나포하고 자금·연구 점수를 얻으며","승리하면 적 손실의 8%를 나포하고 자금·연구 점수와 잔해에서 회수한 금속(적 손실 1,000척당 1)을 얻으며")

# --- 내정 ---
r("bt=(act,lab,cost,ok)=>`<button data-do=\"${act}\" ${ok&&c.cr>=cost?'':'disabled'}>${lab} · ${cost}</button>`;",
  "bt=(act,lab,cost,ok,m=0,y=0)=>`<button data-do=\"${act}\" ${ok&&c.cr>=cost&&c.mt>=m&&c.cy>=y?'':'disabled'}>${lab} · ${cost}${m?' · 금속 '+m:''}${y?' · 결정 '+y:''}</button>`,mi=resInc('m'),ci=resInc('c'),mb=c.dip.a.on?1:0;")
r("<div><span>보유 성계</span><b>${c.own.filter(o=>!o).length}","<div><span>금속</span><b class=\"rm\">${Math.floor(c.mt)}<small> +${mi}/턴</small></b></div><div><span>결정</span><b class=\"rc\">${c.cy}<small> +${ci}/턴</small></b></div><div><span>보유 성계</span><b>${c.own.filter(o=>!o).length}")
r("bt('base:'+i,'기지 증축',60*(c.base[i]+1),1)","bt('base:'+i,'기지 증축',60*(c.base[i]+1),1,15*(c.base[i]+1))")
r("bt('depot:'+i,'보급 기지',50,1)","bt('depot:'+i,'보급 기지',50,1,10)")
r("bt('sup:'+f.idx,'긴급 보충 +10%',25,c.own[f.loc]===0&&f.ships<f.full)","bt('sup:'+f.idx,'긴급 보충 +10%',25,c.own[f.loc]===0&&f.ships<f.full,8)")
r("bt('newfl','편성',160,c.own[PCAP]===0)","bt('newfl','편성',160,c.own[PCAP]===0,60)")
r("bt('ref:'+i+':'+j,'개조',RFC[lv],1)","bt('ref:'+i+':'+j,'개조',RFC[lv],1,RFM[lv])")
r("bt('rsp:'+i,'개장',100,1)","bt('rsp:'+i,'개장',100,1,15,20)")
r("  h+=`</div><span class=\"eyebrow\">함대 보급</span><div class=\"tree\">`;",
  """  h+=`</div><span class="eyebrow">자원 채굴 · 자원 행성</span><div class="tree">`;
  {const L=linked(0);SYS.forEach((s,i)=>{if(!s.res)return;const k=s.res.k,own=c.own[i]===0,lv=c.mine[i],on=own&&L[i]&&mineOn(i);
    h+=`<div class="tc sysc resc ${k} ${own?'':'foe'}"><div class="sh"><span class="pl rp ${k}"></span><div><b>${s.n}</b><span>${RSD[k]} · 매장 ${s.res.r>2?'풍부':'보통'}</span></div><em class="chip ${on?'on':''}">${own?(lv?(on?'채굴 중':'채굴 중단'):'미개발'):eN()+' 점령'}</em></div>`+
     (own?`<div class="ln"><span>채굴 기지</span>${pips(lv,3)}<span class="v">${RSN[k]} +${on?s.res.r*lv:0}/턴</span></div>${lv&&!on?`<span class="e">${c.zp[i]&2?'시설 지역을 빼앗겨':'보급선이 끊겨'} 채굴이 멈췄습니다</span>`:''}<div class="row">${lv<3?bt('mine:'+i,lv?'기지 확장':'채굴 기지 건설',MNC[lv],1)+`<span class="dim">→ ${RSN[k]} +${s.res.r*(lv+1)}/턴</span>`:'<em>기지 최고</em>'}</div>`
         :`<span class="dim">점령하면 채굴 기지 Lv 1을 접수해 ${RSN[k]} +${s.res.r}/턴${k==='m'?' · 적의 함대 보충이 10% 느려집니다':''}</span>`)+`</div>`})}
  h+=`<div class="tc resc mkt"><div class="sh"><div><b>자원 거래소</b><span>${POW.a.n}${mb?' · 통상 협정 할인':''}</span></div></div><span>모자란 자원을 자금으로 사거나 남는 자원을 팝니다. 수도 비축분으로 매 턴 금속 +3, 결정 +2가 따로 들어옵니다.</span><div class="row">${bt('mkt:bm','금속 10 구매',MKT.bm[mb],1)}${bt('mkt:bc','결정 10 구매',MKT.bc[mb],1)}</div><div class="row"><button data-do="mkt:sm" ${c.mt>=10?'':'disabled'}>금속 10 매각 · +${MKT.sm}</button><button data-do="mkt:sc" ${c.cy>=10?'':'disabled'}>결정 10 매각 · +${MKT.sc}</button></div></div>`;
  h+=`</div><span class="eyebrow">함대 보급</span><div class="tree">`;""")
r("긴급 보충은 자국령에 있는 함대만 받을 수 있고, 함대는 최대 5개까지 유지할 수 있습니다.</p>",
  "긴급 보충은 자국령에 있는 함대만 받을 수 있고, 함대는 최대 5개까지 유지할 수 있습니다.<br><b>자원</b> 금속과 결정은 자원 행성이 있는 성계에 채굴 기지(자금 40 / 70 / 110)를 지어 얻습니다. 채굴량은 매장량(보통 2, 풍부 3) × 기지 단계이고, 수도 비축분으로 금속 3과 결정 2가 매 턴 따로 들어옵니다. 금속은 함대 보충에 400척당 1이 들고(모자라면 보충이 30%까지 줄어듭니다), 긴급 보충 8 · 신규 함대 60 · 함선 개조 10 / 18 / 28 · 특수 개장 15 · 기지 증축 단계 × 15 · 보급 기지 10이 듭니다. 결정은 기술 연구(세대별 10 / 18 / 28 / 40)와 특수 개장(20)에 듭니다. 전투에서 이기면 잔해에서 금속을 회수합니다. 적국은 금속 성계를 셋 가지고 있을 때 정상 속도로 함대를 보충하며, 하나를 잃을 때마다 10% 느려지고 하나를 더 얻을 때마다 10% 빨라집니다(70%~120%).</p>")

# --- CSS ---
r(".node s{text-decoration:none;color:var(--danger);font-size:10px}",
  """.node s{text-decoration:none;color:var(--danger);font-size:10px}
.node u.rs,#panel u.rs{font-weight:700;text-decoration:none;border:1px solid currentColor;border-radius:2px;font-size:9px;padding:0 2px;line-height:1.3}
u.rs.m,.rsl.m,.ledger b.rm{color:#ffb36b} u.rs.c,.rsl.c,.ledger b.rc{color:#7ff0e0}
u.rs.m{background:rgba(255,179,107,.16)} u.rs.c{background:rgba(127,240,224,.14)}
.node i var.pln{position:absolute;right:-12px;bottom:-4px;width:8px;height:8px;border-radius:50%}
.node.cap i var.pln{right:-16px}
var.pln.m,.pl.rp.m{background:radial-gradient(circle at 35% 30%,#ffe0b8,#c0702c 55%,#3a1c08)!important;box-shadow:0 0 6px #ffb36b}
var.pln.c,.pl.rp.c{background:radial-gradient(circle at 35% 30%,#e6fffb,#2fb8a6 55%,#06332e)!important;box-shadow:0 0 6px #7ff0e0}
.resc.foe{opacity:.72} .resc.m{border-left:2px solid #ffb36b} .resc.c{border-left:2px solid #7ff0e0}
.ledger b small{font-size:12px;color:var(--dim);font-weight:400}""")
io.open(P,'w',encoding='utf-8').write(s)
print('ok')
