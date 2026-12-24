p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
def ins_before(a,txt):
    global s
    assert s.count(a)==1,(a[:90],s.count(a)); s=s.replace(a,txt+a)
# --- colours / art
r("const C={union:'#72b9ff',empire:'#f0ae45',","const COL=['#72b9ff','#f0ae45'];\nconst C={union:'#72b9ff',empire:'#f0ae45',")
r(":['#dcebff','#7f9fc6','#2c466b'],ac=side?C.empire:C.union,gl=",":[['#dcebff','#7f9fc6','#2c466b'],['#c6dcf5','#6688b4','#22395c'],['#a9c4e6','#4a6d9e','#182c4c'],['#8fb0dc','#34558a','#0f2140']][o.gen||0],ac=COL[side],gl=")
r("x.fillStyle='#e23a44';x.fillRect(bx,y0,w*.05,y1-y0)","x.fillStyle=side?'#e23a44':'#f2f8ff';x.fillRect(bx,y0,w*.05,y1-y0)")
r("  if(side)o.gen=Math.min(3,Math.min(...L));o.armor=","  o.gen=Math.min(3,Math.min(...L));o.armor=")
r("function spr(side,ci){const R=refOf(side,ci),k=R.l.join('')+(R.s?1:0);if(CSK[side][ci]!==k){CSK[side][ci]=k;CSPR[side][ci]=mkCls(side,ci,R)}","function spr(side,ci){const R=refOf(side,ci),k=FAC+R.l.join('')+(R.s?1:0);if(CSK[side][ci]!==k){CSK[side][ci]=k;CSPR[side][ci]=mkCls(fo(side),ci,R)}")
r("ctx.drawImage(SPR[f.side+2],","ctx.drawImage(SPR[fo(f.side)+2],")
n=s.count("p.s?");assert n>=4,n;s=s.replace("p.s?","fo(p.s)?")
# portrait
r("const un=L?(L.k==='emp'?'#5a1826':'#2b303c'):side?'#3d362d':'#254878',bg=side?'#2a2014':'#12213a';","const fs=L?(L.k==='emp'?1:0):A.f!=null?A.f:fo(side),qa=A.q!=null?A.q:a,un=L?(L.k==='emp'?'#5a1826':'#2b303c'):fs?'#3d362d':'#254878',bg=fs?'#2a2014':'#12213a';")
r("eye=EYE[(a+(side?3:0)+(L?5:0))%8],wide=(a+side)%2,","eye=EYE[(qa+(fs?3:0)+(L?5:0))%8],wide=(qa+fs)%2,")
r("${CREST[k]}</svg>`;","${CREST[FAC&&(k==='u'||k==='e')?(k==='u'?'e':'u'):k]}</svg>`;")
# --- tech
r("const TECH=[\n {k:'w1'","const TECHA=[\n {k:'w1'")
r("r:['w3','d3','e3']}];","""r:['w3','d3','e3']},
 {k:'u1',b:5,g:1,f:0,n:'위상 정렬 렌즈',d:'사거리 +4%',c:20},
 {k:'u2',b:5,g:2,f:0,n:'자유 통상 항로',d:'자금 +8/턴',c:35,r:['u1']},
 {k:'u3',b:5,g:3,f:0,n:'시민 함대 헌장',d:'피격 시 사기 저하 10% 감소',c:55,r:['u2']},
 {k:'u4',b:5,g:4,f:0,n:'광자 집속진',d:'화력 +5%, 사거리 +4% 추가',c:80,r:['u3']},
 {k:'i1',b:5,g:1,f:1,n:'관통 탄두',d:'화력 +5%',c:20},
 {k:'i2',b:5,g:2,f:1,n:'황실 징발령',d:'함대 유지비 20% 감소',c:35,r:['i1']},
 {k:'i3',b:5,g:3,f:1,n:'근위 돌격 교리',d:'측면 공격 피해 약 +6%, 후방 공격 피해 약 +9% (원진인 적에게는 효과 없음)',c:55,r:['i2']},
 {k:'i4',b:5,g:4,f:1,n:'다층 반응 장갑',d:'받는 피해 약 7% 감소',c:80,r:['i3']}];
const TECH=TECHA.filter(t=>t.f==null||t.f===0);""")
r("era=sd=>eraOf((sd?etech():camp.tech).length);","era=sd=>eraOf((sd?ebase():camp.tech).length);")
r("const etech=()=>ETECH.slice(0,Math.floor((camp.turn-1)/6));","const ebase=()=>ETECH.slice(0,Math.floor((camp.turn-1)/6)),EUQ=[['u1','u2','u3','u4'],['i1','i2','i3','i4']],etech=()=>ebase().concat(EUQ[1-FAC].slice(0,Math.min(4,Math.floor((camp.turn+8)/18))));")
r("+(camp.dip.a.on?15:0)};","+(camp.dip.a.on?15:0)+(camp.tech.includes('u2')?8:0)};")
r("(camp.tech.includes('l3')?.7:1));","(camp.tech.includes('l3')?.7:1)*(camp.tech.includes('i2')?.8:1));")
r("*(R.s&&RSP[i].m[k]||1)};","*(R.s&&RSP[i].m[k]||1)*(FTR[fo(side)].cm[i][k]||1)};")
r("const BRN=['화력','방어','기관','병참','전자·지휘'],BRC=['#ff9c8e','#72b9ff','#7fd6a0','#f3c860','#b9a4ff'],","const BRN=['화력','방어','기관','병참','전자·지휘','공화 교리'],BRC=['#ff9c8e','#72b9ff','#7fd6a0','#f3c860','#b9a4ff','#72b9ff'],")
# --- mkFleet
r("lv5=!src.side&&src.lv>=5;\n  for(let i=0,n=clamp","lv5=!src.side&&src.lv>=5,FM=FTR[fo(src.side)].m;\n  for(let i=0,n=clamp")
r("*(SK(src,'a1')?1.05:1)*cm*(it==='aim'?1.08:1),def:","*(SK(src,'a1')?1.05:1)*cm*(it==='aim'?1.08:1)*(T('u4')?1.05:1)*(T('i1')?1.05:1)*(FM.atk||1),def:")
r("*(SK(src,'d1')?1.05:1)*cm*(it==='hull'?1.08:1),mob:","*(SK(src,'d1')?1.05:1)*cm*(it==='hull'?1.08:1)*(T('i4')?1.08:1)*(FM.def||1),mob:")
r("*(lv5&&src.a===3?1.15:1),rm:","*(lv5&&src.a===3?1.15:1)*(FM.spd||1),rm:")
r("*(it==='gun'?1.06:1),rt:","*(it==='gun'?1.06:1)*(T('u1')?1.04:1)*(T('u4')?1.04:1)*(FM.rng||1),rt:")
r("fb:(T('w3')?1.25:1)*(SK(src,'a3')?1.15:1)","fb:(T('w3')?1.25:1)*(T('i3')?1.2:1)*(SK(src,'a3')?1.15:1)")
r("*(T('e1')?.9:1)*(SK(src,'d3')?.85:1)","*(T('e1')?.9:1)*(T('u3')?.9:1)*(SK(src,'d3')?.85:1)")
# --- battle
r("a.sup=Math.max(0,a.sup-dt*(a.fxv>0?2:1)*(a.sdr||1));","a.sup=Math.max(0,a.sup-dt*(a.fxv>0?2:1)*(a.sdr||1)*(FTR[fo(a.side)].sd||1));")
r("*(1-.3*d/(F.range*a.rm)*(1-a.wv))","*(1-FTR[fo(a.side)].fall*d/(F.range*a.rm)*(1-a.wv))")
r("t.morale=Math.max(0,t.morale-dmg/t.max*100*(fl>1?1.5:.9)*t.mr);","t.morale=Math.max(0,t.morale-dmg/t.max*100*(fl>1?1.5:.9)*t.mr*(FTR[fo(a.side)].ms||1));")
r("ms=Math.random()<.22,","ms=Math.random()<(fo(a.side)?.38:.22),")
r("      else{parts.push({t:'bm',x:o[0],y:o[1],x2:ex,y2:ey","      else if(fo(a.side)){parts.push({t:'kn',x:o[0],y:o[1],x2:ex,y2:ey,vx:0,vy:0,life:.26,max:.26,s:a.side})}\n      else{parts.push({t:'bm',x:o[0],y:o[1],x2:ex,y2:ey")
r("sfx('beam',hb.x)}","sfx(fo(hb.side)?'gun':'beam',hb.x)}")
r("if(p.t==='ms'&&p.life-dt<=0)hitFx(p.x2,p.y2);","if((p.t==='ms'||p.t==='kn')&&p.life-dt<=0)hitFx(p.x2,p.y2);")
ins_before("    else if(p.t==='sh'){ctx.globalAlpha=k*.85;","    else if(p.t==='kn'){const e=1-k,x=p.x+(p.x2-p.x)*e,y=p.y+(p.y2-p.y)*e,e0=Math.max(0,e-.14),x0=p.x+(p.x2-p.x)*e0,y0=p.y+(p.y2-p.y)*e0;\n      ctx.globalAlpha=.95;ctx.lineCap='round';ctx.strokeStyle='#ffd9a0';ctx.lineWidth=2.2;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x,y);ctx.stroke();ctx.strokeStyle='#ffffff';ctx.lineWidth=.9;ctx.beginPath();ctx.moveTo((x0+x)/2,(y0+y)/2);ctx.lineTo(x,y);ctx.stroke();if(k>.7){ctx.globalAlpha=(k-.7)*3;ctx.drawImage(GLW[2],p.x-7,p.y-7,14,14)}}\n")
ins_before("  else if(n==='msl'){if(gate(n,.16,t))return;","  else if(n==='gun'){if(gate(n,.06,t))return;const d=sdest(x==null?400+R()*800:x);noise(t,.1,.2,d,'lowpass',1100+R()*500);tone('square',105+R()*40,t,.08,.1,d,.002,55);noise(t+.02,.22,.06,d,'bandpass',300,120)}\n")
# --- stories
r("const STORY=[\n {id:'pro'","const STORY_U=[\n {id:'pro'")
r("const END={win:['아르겐 상공","const END_U={win:['아르겐 상공")
r("const DLG=[\n {id:'d_eve'","const DLG_U=[\n {id:'d_eve'")
ins_before("const dlines=x=>typeof x.d==='function'",open('story_e.jsfrag').read())
ins_before("const cv=document.getElementById('stage'),ctx=",open('fac.jsfrag').read())
r("who(c.over==='win'?['emp',[0,0]]:['emp'])","who(c.over==='win'?[FAC?'chair':'emp',[0,0]]:[FAC?'chair':'emp'])")
# --- camp
r("function newCamp(){\n  const fl=[];","function newCamp(f){\n  setFac(f==null?FAC:f);const fl=[];")
r("camp={turn:1,own:SYS.map(s=>s.o),fl,log:['케른 등대 점거로 전쟁이 시작되었다. 제국 수도 아르겐을 점령하라.'],","camp={turn:1,fac:FAC,own:SYS.map(s=>s.o),fl,log:[FAC?'연합이 케른 등대를 내놓으라며 함대를 모았다. 연합 수도 세레스를 점령하라.':'케른 등대 점거로 전쟁이 시작되었다. 제국 수도 아르겐을 점령하라.'],")
r("c.own.length===SYS.length){c.rp=c.rp||0;","c.own.length===SYS.length){setFac(c.fac||0);c.rp=c.rp||0;")
r("loadFrom(t);if(!camp)newCamp()}","loadFrom(t);if(!camp){newCamp(0);pickFirst=true}}")
r("load();renderMap();resize();","load();renderMap();if(pickFirst)renderPick();resize();")
r("  else if(d.act==='new'){if(armNew){armNew=false;newCamp()}else armNew=true;renderMap()}\n  else if(d.act==='new!'){newCamp();renderMap()}","  else if(d.act==='fac0'||d.act==='fac1'){pickFirst=false;newCamp(d.act==='fac1'?1:0);sfx('good');renderMap()}\n  else if(d.act==='new'){if(armNew){armNew=false;renderPick()}else{armNew=true;renderMap()}}\n  else if(d.act==='new!'){renderPick()}")
# --- texts
r("d:'연합령일 때 주둔","d:'아군령일 때 주둔")
r("$('fp').textContent='연합 '+n0","$('fp').textContent=pN()+' '+n0")
r("$('fe').textContent='제국 '+(","$('fe').textContent=eN()+' '+(")
r("'제국 통신 감청 · 암호 해독본'","'적 통신 감청 · 암호 해독본'")
r('style="left:10px">세레스 공화연합</span>','style="left:10px">${FFULL[FAC]}</span>')
r('style="right:10px">아르겐 제국</span>','style="right:10px">${FFULL[1-FAC]}</span>')
r("제국 성계를 누르면 어느 지역을","적 성계를 누르면 어느 지역을")
r("제국령도 똑같습니다.","적국령도 똑같습니다.")
r("${c.own[ssel]?'제국령':'연합령'}","${(c.own[ssel]?eN():pN())+'령'}")
r("제국 보유</span>","적 보유</span>")
r("<span>제국의 기술</span>","<span>적의 기술</span>")
r("제국도 6턴마다 기술을 하나씩 얻으며, 제국이 가진 기술에는 「제국 보유」 표시가 붙습니다. 현재 제국의 기술: ${et.length?et.map(k=>TECH.find(","맨 아래 줄은 이 나라만 연구할 수 있는 고유 기술입니다. 적국도 6턴마다 기술을 하나씩 얻고 고유 기술은 따로 18턴마다 하나씩 얻으며, 적국이 가진 기술에는 「적 보유」 표시가 붙습니다. 현재 적국의 기술: ${et.length?et.map(k=>TECHA.find(")
for k,t in [('tech','과학기술원 연구 본부'),('adm','우주군 인사국'),('home','재무·군수 본부'),('dip','평의회 외무위원회'),('save','통합사령부 기록 보관소'),('lore','전사 편찬실')]:
    r('<span class="eyebrow">세레스 공화연합 · '+t+'</span>','<span class="eyebrow">${hq(\''+k+'\')}</span>')
r("제국 제독에게는 기량이 없습니다.","적 제독에게는 기량이 없습니다.")
r("제국 함선은 세대가 오를수록 선체가 금색에서 청동, 구리, 검붉은색으로 짙어지고 붉은 세대 띠가 한 줄씩 늘어납니다. 제국도 기술 세대가","세 계통을 모두 한 단계씩 올릴 때마다 선체 도색도 바뀝니다. 제국 함선은 금색에서 청동, 구리, 검붉은색으로 짙어지며 붉은 띠가 한 줄씩 늘고, 연합 함선은 푸른 선체가 짙어지며 흰 띠가 한 줄씩 늘어납니다. 적국도 기술 세대가")
r('<p class="dim"><b>함선 개조</b>',"""<p class="dim"><b>진영 특성</b> 아군 ${FFULL[FAC]}의 주력 병기는 ${FTR[FAC].w}입니다(${FTR[FAC].L.join(', ')}). 적 ${FFULL[1-FAC]}의 주력 병기는 ${FTR[1-FAC].w}입니다(${FTR[1-FAC].L.join(', ')}).<br><b>함선 개조</b>""")
r("<b>아르겐 제국</b><span>${LEAD.emp.t} ${LEAD.emp.n}</span>","<b>${FFULL[1-FAC]}</b><span>${eL().t} ${eL().n}</span>")
r("portrait(1,0,0,60,LEAD.emp)","portrait(1,0,0,60,eL())")
r("그동안 제국 함대는 움직이지","그동안 적 함대는 움직이지")
r("4턴 동안 제국 함대가 움직이지 않습니다. 아군 병력이 제국보다","4턴 동안 적 함대가 움직이지 않습니다. 아군 병력이 적보다")
r("휴전 중 제국령이나 제국 함대가","휴전 중 적국령이나 적 함대가")
r("D.msg='제국이 휴전을 받아들였다.","D.msg=eN()+'이 휴전을 받아들였다.")
r("D.msg='제국이 휴전 제의를","D.msg=eN()+'이 휴전 제의를")
r('<span class="v">연합 ${u}성계</span>','<span class="v">${FNM[c.fac||0]} ${u}성계</span>')
r("턴 · 연합 ${c.own.filter","턴 · ${FNM[c.fac||0]} ${c.own.filter")
r("log('경보: 제국 함대가 수도 세레스에 인접한 '","log('경보: '+eN()+' 함대가 수도 '+SYS[PCAP].n+'에 인접한 '")
r("log('연합이 휴전을 깼다.","log(pN()+'이 휴전을 깼다.")
r("nm=['연합','제국'];","nm=[pN(),eN()];")
r('fill="#72b9ff" font-size="34" font-weight="600">연합 배치 구역','fill="${C.union}" font-size="34" font-weight="600">${pN()} 배치 구역')
r('fill="#f0ae45" font-size="34" font-weight="600" text-anchor="end">제국 배치 구역','fill="${C.empire}" font-size="34" font-weight="600" text-anchor="end">${eN()} 배치 구역')
r("${def?'제국령 침공':'연합령 방어'}","${def?eN()+'령 침공':pN()+'령 방어'}")
r('<p class="dim">제국 함대가 ${zname','<p class="dim">${eN()} 함대가 ${zname')
r('<span class="eyebrow">연합 전투 서열</span>','<span class="eyebrow">${pN()} 전투 서열</span>')
r('<span class="eyebrow e">제국 전투 서열</span>','<span class="eyebrow e">${eN()} 전투 서열</span>')
r("(t.side?'제국':'연합')","(t.side?eN():pN())")
r("(o?'제국':'연합')","(o?eN():pN())")
r("연합 함대가 전장을 장악했다.","아군 함대가 전장을 장악했다.")
r("'연합 함대는 전열을 잃고 '","'아군 함대는 전열을 잃고 '")
r('<span class="eyebrow">연합 함대</span>','<span class="eyebrow">${pN()} 함대</span>')
r('<span class="eyebrow e">제국 함대</span>','<span class="eyebrow e">${eN()} 함대</span>')
# mini
a=s.index("const mini=c=>");e=s.index("\nconst srec=")
s=s[:a]+"""const mini=c=>{const cf=c.fac?1:0,m=cf!==FAC,N=SYS.length-1,P=i=>m?{x:100-SYS[N-i].x,y:SYS[N-i].y,cap:SYS[N-i].cap}:SYS[i],ED=m?EDGES.map(([a,b])=>[N-b,N-a]):EDGES,pc=COL[cf],ec=COL[1-cf];
  return`<svg class="mini" viewBox="0 0 100 46" role="img" aria-label="세력 지도">${ED.map(([a,b])=>`<line x1="${P(a).x}" y1="${P(a).y*.46}" x2="${P(b).x}" y2="${P(b).y*.46}" stroke="${c.own[a]===c.own[b]?(c.own[a]?ec:pc):'#8593ab'}" stroke-width=".35" opacity=".45"/>`).join('')}${c.own.map((o,i)=>`<circle cx="${P(i).x}" cy="${P(i).y*.46}" r="${P(i).cap?2.2:1.5}" fill="${o?ec:pc}"/>`).join('')}${c.fl.map(f=>`<rect x="${P(f.loc).x-1+(f.side?1.6:-1.6)}" y="${P(f.loc).y*.46-3.6}" width="2" height="2" fill="#fff" stroke="${f.side?ec:pc}" stroke-width=".5"/>`).join('')}</svg>`};"""+s[e:]
# BRI icon
assert s.count("const BRI=[")==1
# css
ins_before("</style>",".fpick{border-top:3px solid var(--fc)}.fpick .sh b{color:var(--fc);font-size:17px}.fpick ul.trait{margin:2px 0 8px;padding-left:18px;display:grid;gap:3px;font-size:13.5px}.fpick .who{display:flex;gap:12px;align-items:center;margin:4px 0 8px}.fpick .eyebrow{color:var(--fc)!important}.gov .tree.fpk{grid-template-columns:repeat(auto-fit,minmax(340px,1fr))}\n")
open(p,'w').write(s);print('patched')
