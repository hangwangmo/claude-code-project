p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
r("const cmix=(f,k)=>docOf(f).w.reduce((t,w,i)=>t+w*CLS[i][k],0);",
"""const RFN=['무장','장갑','기관'],RFK=['atk','def','spd'],RFS=['화력','방어','속도'],RFC=[30,50,80],RMK=['Ⅰ','Ⅱ','Ⅲ','Ⅳ'];
const RSP=[{n:'장포신 주포',d:'사거리 +8%',m:{rng:1.08}},{n:'다목적 선체',d:'화력·방어 +3%',m:{atk:1.03,def:1.03}},{n:'고속 추진 날개',d:'속도 +8%',m:{spd:1.08}},{n:'확장 격납고',d:'화력 +4%, 사거리 +6%',m:{atk:1.04,rng:1.06}}];
const refOf=(side,i)=>side?{l:[era(1)-1,era(1)-1,era(1)-1],s:0}:{l:(camp.ref&&camp.ref[i])||[0,0,0],s:camp.rsp?camp.rsp[i]:0};
const cst=(side,i,k)=>{const R=refOf(side,i),j=RFK.indexOf(k);return CLS[i][k]*(j>=0?1+.04*R.l[j]:1)*(R.s&&RSP[i].m[k]||1)};
const cmix=(f,k)=>docOf(f).w.reduce((t,w,i)=>t+w*cst(f.side,i,k),0);""")
r("  if(k==='dev'){const i=+v;","  if(k==='ref'||k==='rsp'){c.ref=c.ref||CLS.map(()=>[0,0,0]);c.rsp=c.rsp||CLS.map(()=>0);const i=+v;\n    if(k==='ref'){const j=+x,lv=c.ref[i][j];if(lv<3&&era(0)>=lv+1&&pay(RFC[lv])){c.ref[i][j]++;log(CLS[i].n+' '+RFN[j]+' 개조 → '+(lv+1)+'단계')}}\n    else if(!c.rsp[i]&&era(0)>=3&&pay(100)){c.rsp[i]=1;log(CLS[i].n+' 특수 개장 「'+RSP[i].n+'」 완료')}}\n  else if(k==='dev'){const i=+v;")
a=s.index("<span class=\"eyebrow\">함선 종류</span><div class=\"tree\">${CLS.map((K,i)=>`<div class=\"tc bp\">")
e=s.index("`).join('')}</div>",a)+len("`).join('')}</div>")
new=r"""<span class="eyebrow">함선 개조 · 조병창</span><div class="tree">${CLS.map((K,i)=>{const R=refOf(0,i),tot=R.l[0]+R.l[1]+R.l[2]+(R.s?1:0),er=era(0);return`<div class="tc bp"><div class="sh"><div><b><i class="dot" style="background:${CLC[i]}"></i>${K.n}</b></div><em class="chip ${tot?'on':''}">${tot?'개조 '+RMK[Math.min(3,Math.ceil(tot/3))]+'형':'기본형'}</em></div><div class="bpv"><img src="${CSPR[0][i].toDataURL()}" width="${K.w*8}" height="${K.h*8}" alt="${K.n} 그림"></div><span>${K.d}</span><div class="spec">${[['화력','atk'],['방어','def'],['속도','spd'],['사거리','rng']].map(([n,k])=>{const v=cst(0,i,k);return`<span>${n}</span><span class="bar s"><i style="width:${Math.min(100,v/1.7*100)}%"></i></span><span class="v ${v>K[k]+1e-9?'up':''}">×${+v.toFixed(2)}</span>`}).join('')}</div>`+
    `<div class="rfs">${RFN.map((n,j)=>{const lv=R.l[j];return`<div class="ln rf"><span>${n}</span>${pips(lv,3)}<span class="v">${RFS[j]} +${lv*4}%</span>${lv>=3?'<em>최고 단계</em>':er<lv+1?`<em class="no">제 ${lv+1} 세대 필요</em>`:bt('ref:'+i+':'+j,'개조',RFC[lv],1)}</div>`}).join('')}`+
    `<div class="tl"><span><b>특수 개장 · ${RSP[i].n}</b>: ${RSP[i].d}</span>${R.s?'<em class="chip on">완료</em>':er<3?'<em class="chip">제 3 세대 필요</em>':bt('rsp:'+i,'개장',100,1)}</div></div></div>`}).join('')}</div>"""
s=s[:a]+new+s[e:]
r("<p class=\"dim\">함대의 능력은 편제에 든 함종 비율대로 섞여 정해집니다.","<p class=\"dim\"><b>함선 개조</b> 함종마다 무장·장갑·기관을 세 단계까지 개조할 수 있고, 한 단계에 그 함종의 화력·방어·속도가 4%씩 오릅니다(비용 30 / 50 / 80). 1단계는 처음부터, 2단계는 기술 제 2 세대, 3단계는 제 3 세대에 도달해야 합니다. 특수 개장(자금 100)은 제 3 세대부터 함종마다 하나씩 할 수 있습니다. 개조는 그 함종을 쓰는 모든 아군 함대에 편제 비율만큼 반영됩니다. 제국도 기술 세대가 오를 때마다 모든 함종의 무장·장갑·기관이 한 단계씩 오릅니다.<br>함대의 능력은 편제에 든 함종 비율대로 섞여 정해집니다.")
css=r"""
.rfs{display:flex;flex-direction:column;gap:6px;padding-top:6px;border-top:1px solid #26334f}
.gov .ln.rf{grid-template-columns:34px 64px 1fr auto;gap:8px}
.rf em{font-size:11px!important}.rf em.no{color:#8fa0bd}
.spec .v.up{color:var(--ok)!important;font-weight:600}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
