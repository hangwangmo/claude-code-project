import re
p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
a=s.index("const TECH=[");e=s.index("const ITEMS={")
s=s[:a]+"""const TECH=[
 {k:'w1',b:0,g:1,n:'중성자 빔 개량',d:'전 함대 화력 +10%',c:20},
 {k:'w2',b:0,g:2,n:'집속 포격 관제',d:'모든 진형의 사거리 +10%',c:35,r:['w1']},
 {k:'w3',b:0,g:3,n:'측면 강습 교리',d:'측면·후방 공격의 추가 피해 +25%',c:55,r:['w2']},
 {k:'w4',b:0,g:4,n:'양전자 주포',d:'전 함대 화력 +10% 추가',c:80,r:['w3']},
 {k:'d1',b:1,g:1,n:'복합 장갑',d:'받는 피해 약 10% 감소',c:20},
 {k:'d2',b:1,g:2,n:'진형 통제망',d:'진형 변경 시간 3초 → 1.5초',c:35,r:['d1']},
 {k:'d3',b:1,g:3,n:'전열 유지 교범',d:'피격 시 사기 저하 25% 감소',c:55,r:['d2']},
 {k:'d4',b:1,g:4,n:'위상 방어막',d:'받는 피해 약 10% 추가 감소',c:80,r:['d3']},
 {k:'m1',b:2,g:1,n:'추진기 개량',d:'전투 중 속도·선회 +12%',c:20},
 {k:'m4',b:2,g:2,n:'고출력 반응로',d:'전투 중 속도·선회 +10% 추가',c:35,r:['m1']},
 {k:'m5',b:2,g:3,n:'기동 전술 숙달',d:'전술 명령(Q·W·E·R)의 재사용 대기 25% 단축',c:55,r:['m4']},
 {k:'m6',b:2,g:4,n:'관성 제어 기관',d:'진형 변경 중 화력 저하 50% → 15%',c:80,r:['m5']},
 {k:'l1',b:3,g:1,n:'표준 보급 규격',d:'자국 성계의 물자 보급 +5/턴',c:20},
 {k:'m2',b:3,g:2,n:'전방 공창',d:'턴당 보충 1.5배 (8→12%, 수도 20→30%)',c:35,r:['l1']},
 {k:'l3',b:3,g:3,n:'군수 자동화',d:'함대 유지비 30% 감소',c:55,r:['m2']},
 {k:'m3',b:3,g:4,n:'함대 증편',d:'모든 아군 함대의 정원 +15%',c:80,r:['l3']},
 {k:'e1',b:4,g:1,n:'전술 데이터 링크',d:'피격 시 사기 저하 10% 감소',c:20},
 {k:'e2',b:4,g:2,n:'산학 연구단',d:'연구 점수 +4/턴',c:35,r:['e1']},
 {k:'e3',b:4,g:3,n:'전자 교란 체계',d:'적 함대의 사거리 −6%',c:55,r:['e2']},
 {k:'c1',b:4,g:4,n:'통합 지휘망',d:'화력·방어 +8%',c:80,r:['w3','d3','e3']}];
const ERQ=[0,3,8,13],eraOf=n=>n>=13?4:n>=8?3:n>=3?2:1,era=sd=>eraOf((sd?etech():camp.tech).length);
"""+s[e:]
r("const ETECH=['w1','d1','m1','w2','d2','w3','d3','c1'];","const ETECH=['w1','d1','m1','l1','e1','w2','d2','m4','w3','d3','e2','w4','d4','e3','c1'];")
r("ETECH.slice(0,Math.floor((camp.turn-1)/6))","ETECH.slice(0,Math.floor((camp.turn-1)/5))")
r("+2+(camp.dip.b.on?4:0)}","+2+(camp.dip.b.on?4:0)+(camp.tech.includes('e2')?4:0)+(eraOf(camp.tech.length)-1)*2}")
r("const upkeep=()=>Math.round(camp.fl.reduce((t,f)=>t+(f.side?0:f.ships),0)/2500);","const upkeep=()=>Math.round(camp.fl.reduce((t,f)=>t+(f.side?0:f.ships),0)/2500*(camp.tech.includes('l3')?.7:1));")
r("Math.max(10,30-4*hdist(i));if(fa(i).rep)v*=1.5;","Math.max(10,30-4*hdist(i));if(has(sd,'l1'))v+=5;if(fa(i).rep)v*=1.5;")
r("*(T('w1')?1.1:1)*cm","*(T('w1')?1.1:1)*(T('w4')?1.1:1)*cm")
r("*(T('d1')?1.1:1)*cm","*(T('d1')?1.1:1)*(T('d4')?1.1:1)*cm")
r("*(T('m1')?1.12:1)*","*(T('m1')?1.12:1)*(T('m4')?1.1:1)*")
r("rm:cmix(src,'rng')*(T('w2')?1.1:1)*","rm:cmix(src,'rng')*(T('w2')?1.1:1)*(has(1-src.side,'e3')?.94:1)*")
r("*(T('d3')?.75:1)*","*(T('d3')?.75:1)*(T('e1')?.9:1)*")
r("*(a.reform>0?.5:1)*","*(a.reform>0?(has(a.side,'m6')?.85:.5):1)*")
r("f['cd'+o]=ORD[o].cd;return true;","f['cd'+o]=ORD[o].cd*(has(f.side,'m5')?.75:1);return true;")
r("if(!t||camp.tech.includes(k)||camp.rp<t.c||!(t.r||[]).every(x=>camp.tech.includes(x)))return;","if(!t||camp.tech.includes(k)||camp.rp<t.c||era(0)<t.g||!(t.r||[]).every(x=>camp.tech.includes(x)))return;const e0=era(0);")
r("camp.rp-=t.c;camp.tech.push(k);sfx('good');log('기술 연구 완료: '+t.n);","camp.rp-=t.c;camp.tech.push(k);sfx('good');log('기술 연구 완료: '+t.n);if(era(0)>e0)log('기술 세대 상승 — 제 '+era(0)+' 세대 도달, 연구 +2/턴');")
a=s.index("function renderTech(){");e=s.index("function renderAdm(){")
s=s[:a]+open('tt.jsfrag').read()+s[e:]
css=r"""
.eras{display:flex;align-items:stretch;gap:0}
.eras>i{flex:0 0 26px;align-self:center;height:2px;background:repeating-linear-gradient(90deg,#3a4a6c 0 4px,transparent 4px 8px)}
.era{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px;padding:8px 12px 8px 54px;position:relative;background:linear-gradient(180deg,#0f1726,#080c16);box-shadow:inset 0 0 0 1px #26334f;font-size:11px;color:var(--dim)}
.era b{position:absolute;left:12px;top:50%;transform:translateY(-50%);font:800 26px var(--display);color:#3a4a6c}
.era span:first-of-type{font-size:13px;color:#9fb0cc}
.era.past b{color:var(--ok)}.era.past{box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ok) 45%,#26334f)}
.era.now{box-shadow:inset 0 0 0 1px var(--union),0 0 14px rgba(114,185,255,.35)}.era.now b{color:var(--union);text-shadow:0 0 12px var(--union)}.era.now span:first-of-type{color:var(--ink)}
@media (max-width:760px){.eras{flex-direction:column}.eras>i{display:none}}
.tgrid{position:relative;display:grid;grid-template-columns:118px repeat(4,minmax(0,1fr));gap:12px 44px;min-width:1120px;padding:2px 2px 6px}
.tlk{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.tlk path{fill:none;stroke:#3a4a6c;stroke-width:2;stroke-dasharray:4 5}
.tlk path.on{stroke:var(--bc);stroke-dasharray:none;filter:drop-shadow(0 0 4px var(--bc))}
.tlk circle{fill:#3a4a6c}.tlk circle.on{fill:var(--bc)}
.tcor{grid-column:1;grid-row:1}
.thd{grid-row:1;text-align:center;padding:5px 8px;font-size:12px;letter-spacing:.12em;color:#6f80a0;background:rgba(0,0,0,.3);box-shadow:inset 0 -2px 0 #3a4a6c}
.thd b{font-family:var(--display);font-size:15px}
.thd.on{color:var(--ink);box-shadow:inset 0 -2px 0 var(--union)}
.gov .tgrid .brh{grid-column:1;margin:0;flex-direction:column;align-items:flex-start;justify-content:center;gap:4px;padding:8px 10px}
.gov .tgrid .tk{box-shadow:inset 0 0 0 1px #26334f,inset 3px 0 0 var(--bc),0 2px 5px rgba(0,0,0,.55);z-index:1}
.gov .tgrid .tk.done{box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ok) 55%,#26334f),inset 3px 0 0 var(--bc),inset 0 0 22px rgba(127,214,160,.08),0 2px 5px rgba(0,0,0,.55)}
.gov .tgrid .tk.open{box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--union) 60%,#26334f),inset 3px 0 0 var(--bc),0 0 12px rgba(114,185,255,.25)}
.ehas{align-self:flex-start;font-size:10px!important;letter-spacing:.08em;color:var(--empire)!important;border:1px solid color-mix(in srgb,var(--empire) 55%,transparent);padding:0 6px;border-radius:2px}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
