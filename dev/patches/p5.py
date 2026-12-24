p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
r("const ft=i=>FT[SYS[i].t]||{};","const ft=i=>FT[SYS[i].t]||{};\nconst ZN=i=>SYS[i].cap?4:3,fa=i=>camp.zp[i]>=2?{}:ft(i);\nconst zname=(i,k)=>k===0?'외곽 항로':k===ZN(i)-1?(SYS[i].cap?'수도 ':'주성 ')+SYS[i].n:k===1?(SYS[i].cap?'궤도 시설':SYS[i].tn):'수도 방위선';")
r("1+(ft(i).rp||0)","1+(fa(i).rp||0)")
r("camp.dev[i]*5+(ft(i).cr||0)","camp.dev[i]*5+(fa(i).cr||0)")
r("c.own[m]===0&&ft(m).vis","c.own[m]===0&&fa(m).vis")
r("camp.own[f.loc]===0&&ft(f.loc).xp){f.xp+=ft(f.loc).xp;","camp.own[f.loc]===0&&fa(f.loc).xp){f.xp+=fa(f.loc).xp;")
r("(ft(f.loc).rep||1)","(fa(f.loc).rep||1)")
r("function fill(c){","function fill(c){c.zp=c.zp||SYS.map(()=>0);")
r("""    if(p&&!e&&camp.own[i]===1){camp.own[i]=0;camp.base[i]=0;log('연합 함대가 '+SYS[i].n+' 성계를 점령')}
    if(e&&!p&&camp.own[i]===0){camp.own[i]=1;camp.base[i]=0;log('제국 함대가 '+SYS[i].n+' 성계를 점령')}}""",
"""    const o=camp.own[i],inv=o?p:e,def=o?e:p,nm=['연합','제국'];
    if(inv&&!def&&!(camp.dip.truce>0)){const k=camp.zp[i]++;if(camp.zp[i]>=ZN(i)){camp.own[i]=1-o;camp.base[i]=0;camp.zp[i]=0;log(nm[1-o]+' 함대가 '+SYS[i].n+' 성계를 완전히 점령')}else log(nm[1-o]+' 함대가 '+SYS[i].n+'의 '+zname(i,k)+' 장악 ('+camp.zp[i]+'/'+ZN(i)+')')}
    else if(!inv&&camp.zp[i]>0){const k=--camp.zp[i];log(nm[o]+'이 '+SYS[i].n+'의 '+zname(i,k)+' 탈환')}}""")
r("    if(sumAt(here,0)>0||camp.dip.truce>0)continue;","    if(sumAt(here,0)>0||camp.dip.truce>0)continue;\n    if(camp.own[here]===0&&!f.iso&&f.ships>=f.full*.45)continue;")
r("mission={name:SYS[s].n+' 성계 회전',","mission={name:SYS[s].n+' · '+zname(s,camp.zp[s]),")
r("  const bl=camp.base[s];if(bl)","  if(camp.zp[s]>=ZN(s)-1)for(const f of fleets)if(f.side===camp.own[s])f.mr*=.85;\n  const bl=camp.zp[s]>=1?camp.base[s]:0;if(bl)")
r("<h3>${SYS[s].n} 성계 회전</h3>","<h3>${SYS[s].n} 성계 · ${zname(s,camp.zp[s])} 전투 <span class=\"dim\">(${camp.zp[s]+1}/${ZN(s)} 지역)</span></h3>")
r("${camp.base[s]?' · 방위 기지 Lv '","${camp.base[s]&&camp.zp[s]>=1?' · 방위 기지 Lv '")
r("${c.own[i]===0&&!L[i]?'<s>고립</s>':''}</span>","${c.own[i]===0&&!L[i]?'<s>고립</s>':''}${c.zp[i]?`<b class=\"zp ${c.own[i]?'u':'e'}\">${c.zp[i]}/${ZN(i)}</b>`:''}</span>")
r(".node s{",".node b.zp{font-size:10px;font-weight:600}\n.zr{font-size:12px;gap:4px;flex-wrap:wrap}\n.node s{")
r("대기 시 매 턴 보충 ${Math.round(8+hb(ssel)*40)}%</span></div>","대기 시 매 턴 보충 ${Math.round(8+hb(ssel)*40)}%</span></div><div class=\"row zr\"><span class=\"dim\">지역</span>${Array.from({length:ZN(ssel)},(_,k)=>`<span class=\"${k<c.zp[ssel]?(c.own[ssel]?'u':'e'):'dim'}\">${k+1}. ${zname(ssel,k)}${k<c.zp[ssel]?(c.own[ssel]?' (아군 장악)':' (적 장악)'):''}</span>`).join('<span class=\"dim\">→</span>')}${c.zp[ssel]>=2?'<span class=\"dim\">· 시설 지역을 빼앗겨 성계 특징 정지</span>':''}</div>")
r("본진에 가까울수록 지키는 쪽이 유리합니다.","성계는 외곽 항로 → 시설 → 주성의 세 지역(수도는 네 지역)으로 나뉩니다. 적 성계에 들어가 수비 함대가 없거나 전투에서 이기면 한 턴에 한 지역씩 장악하고, 마지막 지역까지 차지해야 성계가 넘어옵니다. 외곽 전투에서는 방위 기지가 수비를 돕지 못하고, 시설 지역을 빼앗긴 성계는 수입·보충 같은 특징이 멈추며, 마지막 지역에서는 수비 측이 쉽게 무너지지 않습니다. 침공 함대가 물러나면 지역은 한 턴에 하나씩 원래 주인에게 돌아갑니다.<br>본진에 가까울수록 지키는 쪽이 유리합니다.")
open(p,'w').write(s);print('ok')
