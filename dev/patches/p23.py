p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
helper=r"""function scene(seed,tone){let q=(seed*2654435761>>>0)||7;const R=()=>(q=(q*1664525+1013904223)>>>0)/4294967296,T={win:['#3a2c08','#f3c860'],lose:['#3a0c0c','#ef6a5b'],emp:['#33200a','#f0ae45']}[tone]||['#0c1c3c','#72b9ff'];
  const px=R()<.5?90+R()*80:470+R()*80,pr=150+R()*90,py=150+pr*.55,lx=px<320?1:-1;let st='';
  for(let i=0;i<110;i++){const z=R();st+=`<circle cx="${(R()*640).toFixed(1)}" cy="${(R()*150).toFixed(1)}" r="${(.3+z*z*1.1).toFixed(2)}" fill="#fff" opacity="${(.25+R()*.7).toFixed(2)}"/>`}
  const ship=(x,y,k,c,d)=>`<g transform="translate(${x} ${y}) scale(${d*k} ${k})"><path d="M-22 -3h26l14 3-14 3h-26l-4-3z" fill="#0b1220" stroke="${c}" stroke-width=".7"/><path d="M-10 -3v-3h9v3" fill="#0b1220" stroke="${c}" stroke-width=".6"/><rect x="-29" y="-1.200" width="4" height="2.400" fill="${c}"/><ellipse cx="-34" cy="0" rx="7" ry="1.300" fill="${c}" opacity=".45"/></g>`;
  let sh='';const nu=tone==='emp'?0:3+(R()*3|0),ne=tone==='emp'?5:2+(R()*3|0);
  for(let i=0;i<nu;i++)sh+=ship(70+R()*170,40+R()*80,.7+R()*.9,'#72b9ff',1);for(let i=0;i<ne;i++)sh+=ship(400+R()*170,35+R()*80,.7+R()*.9,'#f0ae45',-1);
  return`<svg class="scn" viewBox="0 0 640 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="sg${seed}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#02040a"/><stop offset=".6" stop-color="${T[0]}"/><stop offset="1" stop-color="#02040a"/></linearGradient><radialGradient id="sp${seed}" cx="${lx>0?.72:.28}" cy=".12" r=".9"><stop offset="0" stop-color="${T[1]}"/><stop offset=".35" stop-color="${T[0]}"/><stop offset="1" stop-color="#010204"/></radialGradient><filter id="sb${seed}"><feGaussianBlur stdDeviation="14"/></filter></defs>`+
   `<rect width="640" height="150" fill="url(#sg${seed})"/><ellipse cx="${320+lx*90}" cy="${40+R()*50}" rx="190" ry="38" fill="${T[1]}" opacity=".18" filter="url(#sb${seed})"/><ellipse cx="${200+R()*240}" cy="${30+R()*80}" rx="110" ry="26" fill="#9a6ae0" opacity=".14" filter="url(#sb${seed})"/>${st}`+
   `<circle cx="${px}" cy="${py}" r="${pr+5}" fill="${T[1]}" opacity=".25" filter="url(#sb${seed})"/><circle cx="${px}" cy="${py}" r="${pr}" fill="url(#sp${seed})"/><circle cx="${px}" cy="${py}" r="${pr}" fill="none" stroke="${T[1]}" stroke-width=".8" opacity=".7"/>${sh}`+
   `<rect width="640" height="150" fill="url(#sg${seed})" opacity=".25"/></svg>`}
const hsh=t=>{let h=0;for(const ch of String(t))h=(h*31+ch.charCodeAt(0))>>>0;return h%9973+1};
const cine=(eye,title,w,body,btn,tone)=>`<div class="cine ${tone||''}">${scene(hsh(title),tone)}<div class="cin"><span class="eyebrow">${eye}</span><h2>${title}</h2><i class="orn" aria-hidden="true"></i>${w}<div class="cbody">${body}</div><div class="row">${btn}</div></div></div>`;
"""
r("let curStory=null,curDlg=null;const sp=",helper+"let curStory=null,curDlg=null;const sp=")
r("""show(`<span class="eyebrow">제 ${c.turn} 턴 · 전사(戰史)</span><h2>${st.t}</h2>${who(st.w)}${sp(st.x)}<div class="row"><button class="primary" data-act="story">계속</button></div>`);return}""",
"""show(cine(`제 ${c.turn} 턴 · 전사(戰史)`,st.t,who(st.w),sp(st.x),'<button class="primary" data-act="story">계속</button>'));return}""")
r("""show(`<span class="eyebrow">제 ${c.turn} 턴 · 전역 종결</span><h2>${c.over==='win'?'승전':'패전'}</h2>${who(c.over==='win'?['emp',[0,0]]:['emp'])}${sp(END[c.over])}<div class="row"><button class="primary" data-act="new!">새 전역 시작</button></div>`);""",
"""show(cine(`제 ${c.turn} 턴 · 전역 종결`,c.over==='win'?'승전':'패전',who(c.over==='win'?['emp',[0,0]]:['emp']),sp(END[c.over]),'<button class="primary" data-act="new!">새 전역 시작</button>',c.over));""")
r("""show(`<span class="eyebrow">제 ${c.turn} 턴 · ${dg.emp?'감청 기록':'함교 대화'}</span><h3>${dg.t}</h3>${dsay(L)}${dg.emp?'':'<p class="dim">대화에 참여한 제독의 경험 +5, 서로의 친밀도 +8</p>'}<div class="row"><button class="primary" data-act="story">계속</button></div>`);return}""",
"""show(`<div class="cine dlgv ${dg.emp?'emp':''}">${scene(hsh(dg.t),dg.emp?'emp':'')}<div class="cin"><div class="comh"><i class="led"></i><span>${dg.emp?'제국 통신 감청 · 암호 해독본':'함교 통신 기록'}</span><span class="sp"></span><span>제 ${c.turn} 턴</span></div><span class="eyebrow">제 ${c.turn} 턴 · ${dg.emp?'감청 기록':'함교 대화'}</span><h3>${dg.t}</h3><div class="talk">${dsay(L)}</div>${dg.emp?'':'<p class="dim gain">대화에 참여한 제독의 경험 +5, 서로의 친밀도 +8</p>'}<div class="row"><button class="primary" data-act="story">계속</button></div></div></div>`);return}""")
css=r"""
#box:has(>.cine){max-width:780px;padding:0;overflow:hidden;border:1px solid #05080f;border-radius:3px;box-shadow:0 0 0 1px #26334f,0 18px 60px rgba(0,0,0,.75);background:linear-gradient(180deg,#0e1524,#080c16)}
.cine{display:flex;flex-direction:column}
.scn{display:block;width:100%;height:auto;aspect-ratio:640/150;border-bottom:1px solid #000;box-shadow:0 1px 0 #2a3855}
.cin{display:flex;flex-direction:column;gap:14px;padding:22px 34px 28px;position:relative}
.cin::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:linear-gradient(90deg,transparent,var(--union) 30%,var(--empire) 70%,transparent)}
.cine h2{text-align:center;font-size:32px!important;text-shadow:0 2px 14px rgba(114,185,255,.35)}
.cine>.cin>.eyebrow{text-align:center}
.orn{display:block;height:9px;background:linear-gradient(90deg,transparent,#53688f 20%,transparent 46%,transparent 54%,#53688f 80%,transparent) center/100% 1px no-repeat;position:relative}
.orn::after{content:"";position:absolute;left:50%;top:0;width:7px;height:7px;margin-left:-4px;transform:rotate(45deg);border:1px solid #8fa0bd}
.cine .pfr{justify-content:center;gap:18px}
.cine .pf svg{border:0;border-radius:2px;box-shadow:0 0 0 1px #05080f,0 0 0 2px #53688f,0 4px 10px rgba(0,0,0,.6)}
.cbody{max-width:60ch;margin:0 auto}
.cbody p{font-family:var(--display);font-size:16px;line-height:2!important;margin:0 0 .9em!important;text-align:justify;word-break:keep-all}
.cbody p:first-child::first-letter{font-size:2.5em;font-weight:800;float:left;line-height:1;margin:.08em .12em 0 0;color:var(--union)}
.cine>.cin>.row{justify-content:center}
.cine.win h2{color:#f3c860;text-shadow:0 2px 18px rgba(243,200,96,.5)}.cine.win .cbody p:first-child::first-letter{color:#f3c860}
.cine.lose h2{color:#ff9c8e;text-shadow:0 2px 18px rgba(239,106,91,.5)}.cine.lose .cbody p:first-child::first-letter{color:var(--danger)}
.comh{display:flex;align-items:center;gap:8px;padding:5px 10px;font:11px ui-monospace,"SF Mono",Menlo,monospace;letter-spacing:.12em;color:#9fb0cc;background:rgba(0,0,0,.4);box-shadow:inset 0 0 0 1px #26334f}
.comh .sp{flex:1}
.comh .led{background:var(--ok);box-shadow:0 0 8px var(--ok),0 0 0 2px #05080f;animation:ledp 1.6s ease-in-out infinite}
.dlgv.emp .comh{color:#e2c48e;box-shadow:inset 0 0 0 1px #4a3a1c}.dlgv.emp .comh .led{background:var(--empire);box-shadow:0 0 8px var(--empire),0 0 0 2px #05080f}
.dlgv h3{font-size:24px!important}
.dlgv .cin::before{background:linear-gradient(90deg,var(--union),transparent 70%)}
.dlgv.emp .cin::before{background:linear-gradient(90deg,transparent 30%,var(--empire))}
.talk{display:flex;flex-direction:column;gap:12px}
.talk .dl{margin:0;gap:12px;align-items:stretch;animation:dlin .5s both}
.talk .dl:nth-child(2){animation-delay:.35s}.talk .dl:nth-child(3){animation-delay:.7s}.talk .dl:nth-child(4){animation-delay:1.05s}.talk .dl:nth-child(5){animation-delay:1.4s}.talk .dl:nth-child(n+6){animation-delay:1.75s}
@keyframes dlin{from{opacity:0;transform:translateY(8px)}}
@media (prefers-reduced-motion:reduce){.talk .dl{animation:none}.comh .led{animation:none}}
.talk .dl svg{align-self:flex-start;border:0;border-radius:2px;width:56px;height:auto;box-shadow:0 0 0 1px #05080f,0 0 0 2px var(--union),0 0 14px rgba(114,185,255,.35)}
.talk .dl.e svg{box-shadow:0 0 0 1px #05080f,0 0 0 2px var(--empire),0 0 14px rgba(240,174,69,.35)}
.talk .dl>div{flex:1;min-width:0;position:relative;padding:9px 14px 11px;background:linear-gradient(180deg,rgba(24,36,60,.9),rgba(10,15,27,.95));box-shadow:inset 0 0 0 1px #2a3d62,inset 3px 0 0 var(--union)}
.talk .dl.e>div{background:linear-gradient(180deg,rgba(52,36,14,.9),rgba(18,12,6,.95));box-shadow:inset 0 0 0 1px #4a3a1c,inset -3px 0 0 var(--empire)}
.talk .dl>div::before{content:"";position:absolute;top:18px;left:-7px;border:7px solid transparent;border-left:0;border-right-color:var(--union)}
.talk .dl.e>div::before{left:auto;right:-7px;border:7px solid transparent;border-right:0;border-left-color:var(--empire)}
.talk .dl b{font-size:12px;letter-spacing:.06em}
.talk .dl p{max-width:none;font-size:16px;line-height:1.8;margin-top:4px}
.gain{padding:7px 12px!important;background:rgba(0,0,0,.3);box-shadow:inset 3px 0 0 var(--ok);color:#b8e6c8!important}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
