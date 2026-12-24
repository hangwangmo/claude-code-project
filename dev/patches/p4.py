p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
r("[0,3],","")
r("const ft=i=>FT[SYS[i].t]||{};","const ft=i=>FT[SYS[i].t]||{};\nconst HD=[];function hdist(i){const o=camp.own[i];return(HD[o]||(HD[o]=bfs(o?ECAP:PCAP).d))[i]}\nfunction hb(i){const d=hdist(i);return d<=0?.3:d===1?.2:d===2?.1:0}")
r("SYS.map(s=>s.cap?2:s.b||0)","SYS.map((s,i)=>s.cap?3:Math.max(s.b||0,[1,2,21,22].includes(i)?1:0))")
r("  const bl=camp.base[s];if(bl)","  {const h=hb(s),o=camp.own[s];if(h)for(const f of fleets)if(!f.tr){if(f.side===o)f.def*=1+h;else f.sdr=(f.sdr||1)*(1+h)}}\n  const bl=camp.base[s];if(bl)")
r("(SYS[f.loc].cap?.2:.08)","(.08+hb(f.loc)*.4)")
r("const ok=h=>grp+sumAt(h,1)>=sumAt(h,0)*1.15;","const ok=h=>grp+sumAt(h,1)>=sumAt(h,0)*1.15*(camp.own[h]===0?1+hb(h):1);")
r("자국령에서 대기하면 매 턴 보충(수도 20%, 그 외 8%)","본진 거리 ${hdist(ssel)}칸${hb(ssel)?` · 본진 방어권: 수비 측 방어 +${hb(ssel)*100|0}%, 침공 측 물자 소모 +${hb(ssel)*100|0}%`:''} · 대기 시 매 턴 보충 ${Math.round(8+hb(ssel)*40)}%")
r("수비 측 방어 +'+camp.base[s]*10+'%)':''}","수비 측 방어 +'+camp.base[s]*10+'%)':''}${hb(s)?' · 본진 방어권(수비 측 방어 +'+(hb(s)*100|0)+'%, 침공 측 물자 소모 +'+(hb(s)*100|0)+'%)':''}")
r("자국령 안에서는 한 턴에 두 칸까지 갈 수 있습니다.<br>","자국령 안에서는 한 턴에 두 칸까지 갈 수 있습니다.<br>본진에 가까울수록 지키는 쪽이 유리합니다. 수도는 수비 측 방어 +30%, 수도에서 한 칸은 +20%, 두 칸은 +10%이고, 침공한 쪽은 같은 비율로 물자를 더 빨리 씁니다. 수도와 그 이웃 성계에는 처음부터 방위 기지가 있고, 보충도 수도 20% · 한 칸 16% · 두 칸 12% · 그 밖 8%로 본진 쪽이 빠릅니다. 수도로 들어가는 항로는 양쪽 모두 두 갈래뿐입니다.<br>")
open(p,'w').write(s);print('ok')
