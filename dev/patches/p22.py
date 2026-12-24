import re
p='starfront.html';s=open(p).read()
# ---------- briefing
a=s.index("  const li=l=>l.map(f=>`<tr><td class=\"${f.side?'e':''}\">${face(f,30)}")
e=s.index("data-act=\"fight\">교전 개시</button></div>`);",a)+len("data-act=\"fight\">교전 개시</button></div>`);")
old=s[a:e]
man=re.search(r"`(<table><tr><td>선택</td>.*?</table>)`\+",old,re.S).group(1)
tip=re.search(r"`(<p class=\"dim\">측면·후방에서.*?</p>)`\+",old,re.S).group(1)
zrow=re.search(r"\+\((def\?`<div class=\"row zr\">.*?)\+``\+",old,re.S).group(1)
cond=re.search(r"<span>(\$\{field\(s,zk\)\.label\}.*?)</span></div></div>`\+",old,re.S).group(1)
zn=re.search(r"<div><b>(\$\{zk===ZN\(s\)-1\?.*?)</b>",old,re.S).group(1)
new=r"""  const F=field(s,zk),ps=sumAt(s,0),es=sumAt(s,1);
  const li=f=>`<div class="ob ${f.side?'e':'u'}">${face(f,46)}<div><b>${fname(f)}</b><span class="rk">${RANK[rankOf(f)]} ${adm(f).n}</span><span>${fmt(f.ships)}척 · ${docOf(f).n}${f.side?'':' · 물자 '+f.st+'%'}</span><span class="sv">통솔 <b>${stat(f,'l')}</b> 공격 <b>${stat(f,'a')}</b> 방어 <b>${stat(f,'d')}</b> 기동 <b>${stat(f,'m')}</b></span>${f.side?'':bondOf(f,P).t.map(t=>'<span class="bd">'+t+'</span>').join('')}</div></div>`;
  const mk=(L,x,col,dir)=>L.map((f,i)=>{const y=450+(i-(L.length-1)/2)*150;return`<path d="M${x+dir*34} ${y}l${-dir*60} -26v52z" fill="${col}" stroke="#fff" stroke-width="3"/>`}).join('');
  const prev=`<svg class="fprev" viewBox="0 0 1600 900" role="img" aria-label="전장 약도: ${F.label}"><defs><filter id="fb"><feGaussianBlur stdDeviation="26"/></filter><pattern id="fg" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0H0V100" fill="none" stroke="rgba(114,185,255,.12)" stroke-width="2"/></pattern></defs><rect width="1600" height="900" fill="#04070e"/><rect width="1600" height="900" fill="url(#fg)"/>`+
   `<rect x="0" y="0" width="420" height="900" fill="rgba(114,185,255,.09)"/><rect x="1180" y="0" width="420" height="900" fill="rgba(240,174,69,.08)"/><path d="M420 0V900M1180 0V900" stroke="rgba(255,255,255,.25)" stroke-width="2" stroke-dasharray="10 12"/>`+
   (F.planet?`<circle cx="${F.planet.x}" cy="${F.planet.y}" r="${F.planet.r}" fill="${def?'#7a5226':'#2c5f94'}" stroke="${def?'#f0ae45':'#72b9ff'}" stroke-width="4"/>`:'')+
   F.neb.map(n=>`<circle cx="${n[0]}" cy="${n[1]}" r="${n[2]}" fill="#9a6ae0" opacity=".55" filter="url(#fb)"/>`).join('')+
   F.ast.map(n=>`<circle cx="${n[0]}" cy="${n[1]}" r="${n[2]}" fill="rgba(160,150,135,.16)" stroke="#b9ad9a" stroke-width="3" stroke-dasharray="4 12"/>${Array.from({length:9},(_,i)=>`<circle cx="${n[0]+Math.cos(i*2.4)*n[2]*.6*((i%3+1)/3)}" cy="${n[1]+Math.sin(i*2.4)*n[2]*.6*((i%3+1)/3)}" r="${7+i%4*3}" fill="#8a7d6c"/>`).join('')}`).join('')+
   F.mine.map(n=>`<circle cx="${n[0]}" cy="${n[1]}" r="${n[2]}" fill="rgba(239,106,91,.12)" stroke="#ef6a5b" stroke-width="3" stroke-dasharray="6 10"/>${Array.from({length:10},(_,i)=>`<path d="M${n[0]+Math.cos(i*2.4)*n[2]*.7*((i%3+1)/3)-8} ${n[1]+Math.sin(i*2.4)*n[2]*.7*((i%3+1)/3)}h16m-8 -8v16" stroke="#ef6a5b" stroke-width="3"/>`).join('')}`).join('')+
   (F.depot?`<circle cx="${F.depot.x}" cy="${F.depot.y}" r="${F.depot.r}" fill="none" stroke="${F.depot.own<0?'#cfd8e8':F.depot.own?'#f0ae45':'#72b9ff'}" stroke-width="3" stroke-dasharray="8 10"/><rect x="${F.depot.x-16}" y="${F.depot.y-16}" width="32" height="32" fill="${F.depot.own<0?'#cfd8e8':F.depot.own?'#f0ae45':'#72b9ff'}"/><path d="M${F.depot.x-9} ${F.depot.y}h18m-9 -9v18" stroke="#04070e" stroke-width="5"/>`:'')+
   mk(P,230,'#72b9ff',1)+mk(E,1370,'#f0ae45',-1)+
   `<text x="24" y="52" fill="#72b9ff" font-size="34" font-weight="600">연합 배치 구역</text><text x="1576" y="52" fill="#f0ae45" font-size="34" font-weight="600" text-anchor="end">제국 배치 구역</text><path d="M40 860v-16h200v16M140 844v8" stroke="#cfd8e8" stroke-width="3" fill="none"/><text x="250" y="862" fill="#cfd8e8" font-size="26">0.2 광초</text></svg>`;
  show(`<div class="gov ops"><div class="govh">${crest('u',44)}<div><span class="eyebrow">제 ${camp.turn} 턴 · ${def?'제국령 침공':'연합령 방어'}</span><h3>${SYS[s].n} 성계 · ${zname(s,zk)} 전투</h3></div><span class="sp"></span><em class="chip ${def?'bad':'on'}">${def?'침공 작전':'방어 작전'}</em><button class="primary" data-act="fight">교전 개시</button></div>`+
   `<div class="opsg"><div class="opsl">`+(__ZROW__)+`${prev}<div class="tl"><span><b>__ZN__</b>: __COND__</span></div></div>`+
   `<div class="opsr"><div class="vs"><div><b class="u">${fmt(ps)}</b><span>아군 ${P.length}개 함대</span></div><span class="bar duo"><i style="width:${ps/Math.max(1,ps+es)*100}%"></i></span><div><b class="e">${fmt(es)}</b><span>적 ${E.length}개 함대</span></div></div>`+
   `<div class="oob"><div><span class="eyebrow">연합 전투 서열</span>${P.map(li).join('')}</div><div><span class="eyebrow e">제국 전투 서열</span>${E.map(li).join('')}</div></div></div></div>`+
   `<details class="man" ${camp.wins?'':'open'}><summary>교전 교범 — 조작과 규칙</summary>__MAN____TIP__</details>`+
   `<div class="row"><button class="primary" data-act="fight">교전 개시</button></div></div>`,true);"""
new=new.replace("__ZROW__",zrow).replace("__ZN__",zn).replace("__COND__",cond).replace("__MAN__",man).replace("__TIP__",tip)
s=s[:a]+new+s[e:]
# ---------- result
a=s.index("  show(`<span class=\"eyebrow\">제 ${camp.turn} 턴 · ${sn} 성계 회전</span><h2>${grade}</h2>`+")
e=s.index("'성계 지도로'}</button></div>`);",a)+len("'성계 지도로'}</button></div>`);")
old=s[a:e]
txt=re.search(r"`(<p>\$\{win\?'적 함대가 '.*?</p>)`\+",old,re.S).group(1)
new=r"""  const em=E.reduce((t,f)=>t+f.max,0),fr=f=>`<div class="ob ${f.side?'e':'u'} ${f.fate==='궤멸'?'dead':''}">${face(f.src,40)}<div><b>${f.name}${f.cmd?' ★':''}</b><span class="rk">${RANK[f.rank]} ${f.adm}</span><div class="ln"><span class="bar ${f.side?'e':'s'}"><i style="width:${Math.max(0,f.ships)/f.max*100}%"></i></span><span class="v">${f.fate==='궤멸'?'궤멸':fmt(f.ships)+' / '+fmt(f.max)+'척'+(f.rout?' · 패주':'')}</span></div></div></div>`;
  show(`<div class="gov aar"><div class="govh">${crest('u',44)}<div><span class="eyebrow">제 ${camp.turn} 턴 · ${sn} 성계 회전</span><h3>전투 상보(戰鬪詳報)</h3></div><span class="sp"></span><span class="stamp ${win?(r<.25?'s1':'s2'):'s0'}" role="img" aria-label="${grade}">${grade}</span></div><h2 class="vh">${grade}</h2>`+
   `__TXT__`+
   `<div class="ledger"><div><span>격침한 적함</span><b class="u">${fmt(kill)}</b></div><div><span>잃은 아군함</span><b class="e">${fmt(lost)}</b></div><div><span>교환비</span><b>${lost>0?(kill/lost).toFixed(2):'—'}<small> : 1</small></b></div><div><span>교전 시간</span><b>${Math.floor(time/60)}분 ${Math.floor(time%60)}초</b></div></div>`+
   `<div class="lossb"><div class="ln"><span>아군 손실</span><span class="bar d"><i style="width:${Math.min(100,lost/Math.max(1,pm)*100)}%"></i></span><span class="v">${Math.round(lost/Math.max(1,pm)*100)}%</span></div><div class="ln"><span>적 손실</span><span class="bar s"><i style="width:${Math.min(100,kill/Math.max(1,em)*100)}%"></i></span><span class="v">${Math.round(kill/Math.max(1,em)*100)}%</span></div></div>`+
   `<div class="oob"><div><span class="eyebrow">연합 함대</span>${P.map(fr).join('')}</div><div><span class="eyebrow e">제국 함대</span>${E.map(fr).join('')}</div></div>`+(notes.length?`<span class="eyebrow">전공과 전리품</span><table class="nt">${notes.join('')}</table>`:'')+
   `<div class="row"><button class="primary" data-act="next">${queue.length?'다음 전투로':'성계 지도로'}</button></div></div>`,true);"""
s=s[:a]+new.replace("__TXT__",txt)+s[e:]
css=r"""
.gov.ops,.gov.aar{max-width:1240px;width:100%;margin-inline:auto;box-sizing:border-box}
.gov.aar{max-width:920px}
.opsg{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:14px;align-items:start}
@media (max-width:900px){.opsg{grid-template-columns:1fr}}
.opsl,.opsr{display:flex;flex-direction:column;gap:10px;min-width:0}
.fprev{display:block;width:100%;height:auto;box-shadow:0 0 0 1px #26334f,0 0 0 3px #05080f,0 4px 14px rgba(0,0,0,.6)}
.fprev text{font-family:var(--body)}
.gov .tl{font-size:12px;color:var(--dim)}
.zr{padding:6px 10px;background:rgba(0,0,0,.28);box-shadow:inset 3px 0 0 var(--empire)}
.vs{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;padding:10px 14px;background:linear-gradient(180deg,#0f1726,#080c16);box-shadow:0 0 0 1px #26334f}
.vs>div{display:flex;flex-direction:column;gap:2px}.vs>div:last-child{text-align:right}
.vs b{font:600 24px ui-monospace,"SF Mono",Menlo,monospace}.vs span{font-size:11px;color:var(--dim)}
.vs .bar{height:14px}
.oob{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media (max-width:560px){.oob{grid-template-columns:1fr}}
.oob>div{display:flex;flex-direction:column;gap:7px;min-width:0}
.gov .eyebrow.e{color:var(--empire)!important}.oob>div:first-child .eyebrow{color:var(--union)!important}
.ob{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;background:linear-gradient(180deg,rgba(22,31,52,.96),rgba(9,13,24,.98));box-shadow:inset 0 0 0 1px #26334f,inset 3px 0 0 var(--union)}
.ob.e{box-shadow:inset 0 0 0 1px #3a2f1c,inset 3px 0 0 var(--empire)}
.ob>div{display:flex;flex-direction:column;gap:2px;min-width:0;flex:1;font-size:12px;color:var(--dim)}
.ob b{color:var(--ink);font-size:13px}.ob .rk{color:var(--empire)}
.ob .sv{font:11px ui-monospace,"SF Mono",Menlo,monospace}.ob .sv b{font-size:11px}
.ob .bd{color:var(--union)}
.ob.dead{opacity:.6;filter:grayscale(.7)}
.gov .ob .ln{grid-template-columns:1fr auto;margin-top:3px}
.gov .bar.e i{background:linear-gradient(180deg,#ffc76a,#c07a1c)}
.man{background:rgba(0,0,0,.28);box-shadow:inset 0 0 0 1px #26334f;padding:8px 12px}
.man summary{cursor:pointer;font-size:13px;letter-spacing:.08em;color:#b8c7e0}
.man summary:focus-visible{outline:2px solid var(--union);outline-offset:2px}
.man table{margin:8px 0}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.stamp{font:800 26px var(--display);letter-spacing:.18em;padding:4px 14px 4px 18px;border:3px double currentColor;border-radius:3px;transform:rotate(-6deg);text-shadow:0 0 10px currentColor;margin-right:6px}
.stamp.s1{color:#7fd6a0}.stamp.s2{color:var(--union)}.stamp.s0{color:var(--danger)}
.lossb{display:flex;flex-direction:column;gap:6px;padding:10px 12px;background:rgba(0,0,0,.28);box-shadow:inset 0 0 0 1px #26334f}
.gov .lossb .ln{grid-template-columns:70px 1fr 44px}
.nt td{padding:6px 10px 6px 0}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
