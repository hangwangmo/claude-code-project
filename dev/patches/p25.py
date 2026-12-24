p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
defs=r"""const SKB=['공세','수비','지휘'],SKC=['#ff9c8e','#72b9ff','#f3c860'],SKLV=[1,3,6];
const SKL=[{k:'a1',b:0,t:0,c:1,n:'집중 포화',d:'화력 +5%'},{k:'a2',b:0,t:1,c:1,n:'일제 사격 숙련',d:'일제 사격(Q) 화력 +50% → +70%'},{k:'a3',b:0,t:2,c:2,n:'돌파 지휘',d:'측면·후방 추가 피해 +15%'},
 {k:'d1',b:1,t:0,c:1,n:'견고한 전열',d:'방어 +5%'},{k:'d2',b:1,t:1,c:1,n:'방어 태세 숙련',d:'방어 태세(E) 피해 −40% → −50%'},{k:'d3',b:1,t:2,c:2,n:'불퇴전',d:'사기 저하 15% 감소'},
 {k:'c1',b:2,t:0,c:1,n:'신속 기동',d:'속도·선회 +6%'},{k:'c2',b:2,t:1,c:1,n:'병참 관리',d:'전투 시작 물자 +10, 회복 한도 +20'},{k:'c3',b:2,t:2,c:2,n:'전술 통달',d:'전술 명령 재사용 대기 20% 단축'}];
const skOf=f=>f.sk||[],skPt=f=>Math.max(0,f.lv-1-skOf(f).reduce((t,k)=>t+SKL.find(x=>x.k===k).c,0)),SK=(f,k)=>!!f.sk&&f.sk.includes(k);
const skCan=(f,x)=>!skOf(f).includes(x.k)&&f.lv>=SKLV[x.t]&&skPt(f)>=x.c&&(x.t===0||skOf(f).includes(x.k[0]+x.t));
function learn(i,k){const f=camp.fl.find(x=>!x.side&&x.idx===+i),x=SKL.find(y=>y.k===k);if(!f||!x||!skCan(f,x))return;f.sk=[...skOf(f),k];sfx('good');log(adm(f).n+', 기량 「'+x.n+'」 습득');save()}
"""
r("function renderAdm(){",defs+"function renderAdm(){")
# UI
r("""     `<span>화력 ×${mul(stat(f,'a')).toFixed(2)}""",
"""     `<div class="skt"><div class="skh"><span class="eyebrow">기량 계통도</span><span class="v">기량 점수 <b class="${skPt(f)?'u':''}">${skPt(f)}</b></span></div><div class="skg">${SKB.map((b,i)=>`<span class="skb" style="grid-column:${i+1};--bc:${SKC[i]}">${b}</span>`).join('')}${SKL.map(x=>{const got=skOf(f).includes(x.k),can=skCan(f,x),why=got?'습득함':f.lv<SKLV[x.t]?'Lv '+SKLV[x.t]+' 필요':x.t&&!skOf(f).includes(x.k[0]+x.t)?'앞 단계 필요':skPt(f)<x.c?'점수 부족':'습득 가능';return`<button class="skn ${got?'got':can?'can':'lock'} ${x.t?'lk':''}" style="grid-column:${x.b+1};grid-row:${x.t+2};--bc:${SKC[x.b]}" data-sk="${f.idx}:${x.k}" ${can?'':'disabled'} title="${x.d}"><b>${x.n}</b><span>${x.d}</span><em>${got?'습득':why+' · '+x.c+'점'}</em></button>`}).join('')}</div></div>`+
     `<span>화력 ×${(mul(stat(f,'a'))*(SK(f,'a1')?1.05:1)).toFixed(2)}""")
r("· 방어 ×${mul(stat(f,'d')).toFixed(2)} · 속도 ×${mul(stat(f,'m')).toFixed(2)} · 사기 저하 ×${(1.3-stat(f,'l')/200).toFixed(2)}</span>`+",
  "· 방어 ×${(mul(stat(f,'d'))*(SK(f,'d1')?1.05:1)).toFixed(2)} · 속도 ×${(mul(stat(f,'m'))*(SK(f,'c1')?1.06:1)).toFixed(2)} · 사기 저하 ×${((1.3-stat(f,'l')/200)*(SK(f,'d3')?.85:1)).toFixed(2)}</span>`+")
r("<p class=\"dim\"><b>능력치</b> 공격·방어·기동은","<p class=\"dim\"><b>기량</b> 제독은 등급(Lv)이 하나 오를 때마다 기량 점수 1점을 얻어(Lv 10에 모두 9점) 공세·수비·지휘 세 계통의 기량을 익힙니다. 각 계통은 세 단계로, 2단계는 Lv 3, 3단계는 Lv 6부터 열리고 앞 단계를 먼저 익혀야 합니다. 1·2단계는 1점, 3단계는 2점이 들어 전부 익히려면 12점이 필요하므로, 한 제독이 모든 기량을 가질 수는 없습니다. 익힌 기량은 되돌릴 수 없고, 제국 제독에게는 기량이 없습니다.<br><b>능력치</b> 공격·방어·기동은")
r("  else if(d.up){","  else if(d.sk){const[i,k]=d.sk.split(':');learn(i,k);renderAdm()}\n  else if(d.up){")
r(".gov.per .tree{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}",".gov.per .tree{grid-template-columns:repeat(auto-fit,minmax(340px,1fr))}")
# battle effects
r("*(T('w1')?1.1:1)*(T('w4')?1.1:1)*cm","*(T('w1')?1.1:1)*(T('w4')?1.1:1)*(SK(src,'a1')?1.05:1)*cm")
r("*(T('d1')?1.1:1)*(T('d4')?1.1:1)*cm","*(T('d1')?1.1:1)*(T('d4')?1.1:1)*(SK(src,'d1')?1.05:1)*cm")
r("*(T('m1')?1.12:1)*(T('m4')?1.1:1)*","*(T('m1')?1.12:1)*(T('m4')?1.1:1)*(SK(src,'c1')?1.06:1)*")
r("fb:(T('w3')?1.25:1)*","fb:(T('w3')?1.25:1)*(SK(src,'a3')?1.15:1)*")
r("*(T('d3')?.75:1)*(T('e1')?.9:1)*","*(T('d3')?.75:1)*(T('e1')?.9:1)*(SK(src,'d3')?.85:1)*")
r("sup:Math.max(10,src.st==null?100:src.st),","sup:Math.min(100,Math.max(10,src.st==null?100:src.st)+(SK(src,'c2')?10:0)),sk:src.side?[]:skOf(src),")
r("smax:clamp((src.st==null?100:src.st)+20,40,100),","smax:clamp((src.st==null?100:src.st)+20+(SK(src,'c2')?20:0),40,100),")
r("*(a.fxv>0?1.5:1)*","*(a.fxv>0?(SK(a,'a2')?1.7:1.5):1)*")
r("*(t.fxg>0?1.67:1)*","*(t.fxg>0?(SK(t,'d2')?2:1.67):1)*")
r("f['cd'+o]=ORD[o].cd*(has(f.side,'m5')?.75:1);","f['cd'+o]=ORD[o].cd*(has(f.side,'m5')?.75:1)*(SK(f,'c3')?.8:1);")
css=r"""
.skt{display:flex;flex-direction:column;gap:6px;padding:8px;background:rgba(0,0,0,.28);box-shadow:inset 0 0 0 1px #26334f}
.skh{display:flex;justify-content:space-between;align-items:center}
.skg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 6px}
.skb{grid-row:1;text-align:center;font-size:11px!important;letter-spacing:.15em;color:var(--bc)!important;box-shadow:inset 0 -2px 0 var(--bc);padding-bottom:3px}
.gov .tc button.skn{position:relative;display:flex;flex-direction:column;gap:2px;align-items:stretch;text-align:left;padding:6px 7px;min-width:0;border-radius:2px;background:linear-gradient(180deg,#141c2e,#0a0f1b);box-shadow:inset 0 0 0 1px #2a3855;border:0;opacity:1}
.skn b{font-size:12px;color:var(--ink)}
.skn span{font-size:10.5px!important;line-height:1.35;color:#9fb0cc!important}
.skn em{font-size:10px!important;color:#8fa0bd!important;font-style:normal}
.skn.lk::before{content:"";position:absolute;left:50%;top:-12px;height:12px;width:2px;margin-left:-1px;background:repeating-linear-gradient(180deg,#3a4a6c 0 3px,transparent 3px 6px)}
.gov .tc button.skn.got{background:linear-gradient(180deg,color-mix(in srgb,var(--bc) 26%,#141c2e),#0a0f1b);box-shadow:inset 0 0 0 1px var(--bc),0 0 10px color-mix(in srgb,var(--bc) 40%,transparent)}
.skn.got em{color:var(--bc)!important;font-weight:600}
.skn.got.lk::before,.skn.can.lk::before{background:var(--bc);box-shadow:0 0 6px var(--bc)}
.gov .tc button.skn.can{box-shadow:inset 0 0 0 1px var(--union),0 0 10px rgba(114,185,255,.4);cursor:pointer}
.skn.can em{color:var(--union)!important;font-weight:600}
.gov .tc button.skn.can:hover{background:linear-gradient(180deg,#22345a,#101a30)}
.skn.lock b{color:#8593ab}.skn.lock{filter:saturate(.6)}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
