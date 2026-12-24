p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
r("fa=i=>camp.zp[i]>=2?{}:ft(i);","fa=i=>camp.zp[i]&2?{}:ft(i);\nlet zfight={};const zh=(i,k)=>camp.zp[i]>>k&1,zcnt=i=>{let n=0;for(let k=0;k<ZN(i);k++)n+=zh(i,k);return n},skipped=(i,k)=>{let n=0;for(let j=0;j<k;j++)if(!zh(i,j))n++;return n};\nfunction lowz(i){for(let k=0;k<ZN(i);k++)if(!zh(i,k))return k;return ZN(i)-1}\nfunction ztOf(i){if(camp.own[i]===1){const t=camp.zt[i];return t!=null&&t<ZN(i)&&!zh(i,t)?t:lowz(i)}const k=lowz(i);return k===0&&sumAt(i,0)>0&&sumAt(i,1)>=sumAt(i,0)*1.5?1:k}")
r("function fill(c){c.zp=c.zp||SYS.map(()=>0);","function fill(c){c.zp=c.zp||SYS.map(()=>0);if(!c.zv){c.zp=c.zp.map(n=>(1<<n)-1);c.zv=2}c.zt=c.zt||SYS.map(()=>null);")
r("""    if(inv&&!def&&!(camp.dip.truce>0)){const k=camp.zp[i]++;if(camp.zp[i]>=ZN(i)){camp.own[i]=1-o;camp.base[i]=0;camp.zp[i]=0;log(nm[1-o]+' 함대가 '+SYS[i].n+' 성계를 완전히 점령')}else log(nm[1-o]+' 함대가 '+SYS[i].n+'의 '+zname(i,k)+' 장악 ('+camp.zp[i]+'/'+ZN(i)+')')}
    else if(!inv&&camp.zp[i]>0){const k=--camp.zp[i];log(nm[o]+'이 '+SYS[i].n+'의 '+zname(i,k)+' 탈환')}}""",
"""    if(inv&&!def&&!(camp.dip.truce>0)){const k=zfight[i]!==undefined?zfight[i]:ztOf(i),sk=skipped(i,k);
      if(sk&&zfight[i]===undefined){const rate=Math.min(.6,.04*sk*(1+camp.base[i]));let l=0;for(const f of at(i,1-o)){const x=Math.round(f.ships*rate);f.ships-=x;l+=x}log(nm[1-o]+' 함대, '+SYS[i].n+'의 '+zname(i,k)+' 강습 중 '+fmt(l)+'척 손실')}
      camp.zp[i]|=1<<k;
      if(k===ZN(i)-1){camp.own[i]=1-o;camp.base[i]=0;camp.zp[i]=0;camp.zt[i]=null;log(nm[1-o]+' 함대가 '+zname(i,k)+'을(를) 함락, '+SYS[i].n+' 성계 점령')}else log(nm[1-o]+' 함대가 '+SYS[i].n+'의 '+zname(i,k)+' 장악 ('+zcnt(i)+'/'+ZN(i)+')')}
    else if(!inv&&camp.zp[i]>0){const k=31-Math.clz32(camp.zp[i]);camp.zp[i]&=~(1<<k);log(nm[o]+'이 '+SYS[i].n+'의 '+zname(i,k)+' 탈환')}}""")
r("function endTurn(){\n  armNew=false;","function endTurn(){\n  armNew=false;zfight={};")
# battle
r("mission={name:SYS[s].n+' · '+zname(s,camp.zp[s]),","const zk=zfight[s]=ztOf(s),sk=skipped(s,zk);\n  mission={name:SYS[s].n+' · '+zname(s,zk),")
r("if(L.every(f=>f.src.iso))continue;","if(L.every(f=>f.src.iso)||(sd!==camp.own[s]&&zk>0&&!zh(s,0)))continue;")
r("  if(camp.zp[s]>=ZN(s)-1)for(const f of fleets)if(f.side===camp.own[s])f.mr*=.85;\n  const bl=camp.zp[s]>=1?camp.base[s]:0;if(bl)",
  "  if(zk===ZN(s)-1)for(const f of fleets)if(f.side===camp.own[s])f.mr*=.85;\n  if(sk)for(const f of fleets)if(!f.tr){if(f.side===camp.own[s])f.def*=1+.1*sk;else f.sup=Math.min(f.sup,70)}\n  const bl=zk>=1?camp.base[s]:0;if(bl)")
r("<h3>${SYS[s].n} 성계 · ${zname(s,camp.zp[s])} 전투 <span class=\"dim\">(${camp.zp[s]+1}/${ZN(s)} 지역)</span></h3>",
  "<h3>${SYS[s].n} 성계 · ${zname(s,zk)} 전투</h3>`+(def?`<div class=\"row zr\"><span class=\"dim\">공격 지역</span>${zbtn(s)}</div>`:`<p class=\"dim\">제국 함대가 ${zname(s,zk)}을(를) 노립니다.</p>`)+(sk?`<p class=\"dim\">앞 지역 ${sk}곳을 건너뛴 강습입니다. 수비 측 방어 +${sk*10}%, 침공 측은 물자 70%로 시작${zk>0&&!zh(s,0)?'하고 외곽 항로를 확보하지 못해 보급부대가 따라오지 못합니다':'합니다'}.</p>`:'')+`")
r("  state='brief';curSys=s;const P=at(s,0),E=at(s,1),def=camp.own[s];","  state='brief';curSys=s;const P=at(s,0),E=at(s,1),def=camp.own[s],zk=ztOf(s),sk=skipped(s,zk);")
r("${camp.base[s]&&camp.zp[s]>=1?' · 방위 기지 Lv '","${camp.base[s]&&zk>=1?' · 방위 기지 Lv '")
r("function briefBattle(s){","function zbtn(i){return Array.from({length:ZN(i)},(_,k)=>zh(i,k)?`<span class=\"u\">${zname(i,k)} (장악)</span>`:`<button data-zt=\"${i}:${k}\" aria-pressed=\"${ztOf(i)===k}\">${zname(i,k)}${skipped(i,k)?' · 강습':''}</button>`).join('')}\nfunction briefBattle(s){")
# panel
a=s.index("<div class=\\\"row zr\\\"><span class=\\\"dim\\\">지역</span>") if False else s.index('<div class="row zr"><span class="dim">지역</span>')
b=s.index("성계 특징 정지</span>':''}</div>",a)+len("성계 특징 정지</span>':''}</div>")
s=s[:a]+"""<div class="row zr"><span class="dim">${c.own[ssel]?'공격 지역':'지역'}</span>${c.own[ssel]?zbtn(ssel):Array.from({length:ZN(ssel)},(_,k)=>`<span class="${zh(ssel,k)?'e':'dim'}">${zname(ssel,k)}${zh(ssel,k)?' (적 장악)':''}</span>`).join('<span class="dim">·</span>')}${c.zp[ssel]&2?'<span class="dim">· 시설 지역을 빼앗겨 성계 특징 정지</span>':''}</div>"""+s[b:]
r("<b class=\\\"zp ${c.own[i]?'u':'e'}\\\">${c.zp[i]}/${ZN(i)}</b>" if False else "<b class=\"zp ${c.own[i]?'u':'e'}\">${c.zp[i]}/${ZN(i)}</b>","<b class=\"zp ${c.own[i]?'u':'e'}\">${zcnt(i)}/${ZN(i)}</b>")
r("  if(d.sys!==undefined){armNew=false;clickSys(+d.sys)}","  if(d.zt){const[i,k]=d.zt.split(':');camp.zt[+i]=+k;save();if(state==='brief')briefBattle(curSys);else renderMap()}\n  else if(d.sys!==undefined){armNew=false;clickSys(+d.sys)}")
r(".zr{font-size:12px;gap:4px;flex-wrap:wrap}",".zr{font-size:12px;gap:6px;flex-wrap:wrap;align-items:center}\n.zr button{padding:3px 8px;font-size:12px}")
a=s.index("성계는 외곽 항로 → 시설 → 주성의 세 지역");b=s.index("<br>본진에 가까울수록",a)
s=s[:a]+"성계는 외곽 항로 · 시설 · 주성의 세 지역(수도는 네 지역)으로 나뉘고, 제국 성계를 누르면 어느 지역을 칠지 고를 수 있습니다. 수비 함대가 없거나 전투에서 이기면 한 턴에 한 지역을 장악하며, 주성(수도)을 차지하면 성계가 넘어옵니다. 앞 지역을 건너뛰는 강습은 빠르지만 대가가 있습니다: 전투에서는 건너뛴 지역마다 수비 측 방어 +10%, 침공 측은 물자 70%로 시작하고 외곽 항로가 없으면 보급부대도 없습니다. 수비 함대가 없는 곳을 강습해도 건너뛴 지역마다 병력의 4%(방위 기지 레벨마다 배로)를 잃습니다. 외곽 전투에서는 방위 기지가 수비를 돕지 못하고, 시설 지역을 빼앗긴 성계는 수입·보충 같은 특징이 멈춥니다. 침공 함대가 물러나면 지역은 한 턴에 하나씩 원래 주인에게 돌아갑니다."+s[b:]
open(p,'w').write(s);print('ok')
