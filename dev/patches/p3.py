import re
p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
# assign features
T={0:('home','연합 수도'),1:('acad','아리엘 사관학교'),2:('yard','노바 린 대건선거'),3:('mine','칼리스 소행성 광산'),4:('obs','벨타 심우주 관측소'),5:('farm','사리온 곡창 행성'),6:('ind','테오 중공업 지대'),7:('ion','미르 이온 폭풍'),8:('lab','리겔 문 연구 단지'),9:('port','오르페 자유 무역항'),10:('fort','트리온 요새'),11:('grav','케른 쌍성 중력권'),12:('ind','하데나 정제 단지'),13:('fort','헬가 회랑 요새'),14:('wind','발트 항성풍 지대'),15:('obs','이스카 감청 기지'),16:('ind','소렌 병기창'),17:('port','팔미라 교역 중심'),18:('ion','도른 암흑 성운'),19:('drill','라헨 근위 훈련장'),20:('lab','카시르 제국 학술원'),21:('yard','벤 타라 조선소'),22:('guns','오딘 포 궤도 포대'),23:('home','제국 수도')}
a=s.index("const SYS=[");b=s.index("];",a)
blk=s[a:b];items=re.findall(r"\{n:'[^}]*\}",blk);assert len(items)==24
for i,it in enumerate(items):
    n=re.sub(r",t:'\w+'","",it)[:-1]+",t:'%s',tn:'%s'}"%T[i]
    blk=blk.replace(it,n)
s=s[:a]+blk+s[b:]
a=s.index("const TT={");b=s.index("\n",a)
s=s[:a]+"""const FT={home:{b:'도',d:'전투 시 소유 측 사기 저하 −25%',mr:.75},ind:{b:'공',d:'자금 +10/턴',cr:10},lab:{b:'연',d:'연구 +3/턴',rp:3},yard:{b:'조',d:'함대 보충 2배',rep:2},fort:{b:'요',d:'처음부터 방위 기지가 있음'},
 acad:{b:'학',d:'연합령일 때 주둔 함대 제독이 매 턴 경험 +4',xp:4},mine:{b:'광',d:'자금 +6/턴',cr:6},port:{b:'항',d:'자금 +8/턴',cr:8},obs:{b:'관',d:'소유 측이 두 칸 거리까지 적 함대를 탐지',vis:1},
 farm:{b:'곡',d:'전투 시 소유 측 물자 소모 −30%',sdr:.7},ion:{b:'폭',d:'전투 시 모든 함대 사거리 −15%',rng:.85},grav:{b:'중',d:'전투 시 모든 함대 속도 −20%',spd:.8},wind:{b:'풍',d:'전투 시 모든 함대 속도 +20%',spd:1.2},
 drill:{b:'훈',d:'전투 시 소유 측 공격 +10%',atk:1.1},guns:{b:'포',d:'전투 시 소유 측 방어 +15%',def:1.15}};
const ft=i=>FT[SYS[i].t]||{};"""+s[b:]
r("(SYS[i].t==='lab'?3:0)","(ft(i).rp||0)")
r("(SYS[i].t==='ind'?10:0)","(ft(i).cr||0)")
r("(SYS[f.loc].t==='yard'?2:1)","(ft(f.loc).rep||1)")
r("${s.t?`<u>${TT[s.t][0]}</u>`:''}","<u>${FT[s.t].b}</u>")
r("${s.t?`<span class=\"u\">${TT[s.t][1]}</span>`:''}","<span class=\"u\">${s.tn} — ${FT[s.t].d}</span>")
r("vis=SYS.map((_,i)=>c.own[i]===0||at(i,0).length>0||ADJ[i].some(n=>c.own[n]===0||at(n,0).length>0));","vis=SYS.map((_,i)=>c.own[i]===0||at(i,0).length>0||ADJ[i].some(n=>c.own[n]===0||at(n,0).length>0||ADJ[n].some(m=>c.own[m]===0&&ft(m).vis)));")
# academy xp at end of turn
r("  for(const sd of[0,1]){const L=linked(sd);for(const f of camp.fl.filter(x=>x.side===sd)){","  for(const f of camp.fl)if(!f.side&&camp.own[f.loc]===0&&ft(f.loc).xp){f.xp+=ft(f.loc).xp;while(f.lv<10&&f.xp>=need(f)){f.xp-=need(f);f.lv++;f.pt++;log(adm(f).n+', 사관학교 연성으로 Lv '+f.lv+' 승급')}}\n  for(const sd of[0,1]){const L=linked(sd);for(const f of camp.fl.filter(x=>x.side===sd)){")
# battle
r("  const bl=camp.base[s];if(bl)","  {const X=ft(s),o=camp.own[s];for(const f of fleets){f.rm*=X.rng||1;f.mob*=X.spd||1;if(f.side===o&&!f.tr){f.atk*=X.atk||1;f.def*=X.def||1;f.mr*=X.mr||1;f.sdr=X.sdr||1}}}\n  const bl=camp.base[s];if(bl)")
r("a.sup=Math.max(0,a.sup-dt*(a.fxv>0?2:1));","a.sup=Math.max(0,a.sup-dt*(a.fxv>0?2:1)*(a.sdr||1));")
r("<span>전장${camp.base[s]?","<span>전장 · ${SYS[s].tn}(${FT[SYS[s].t].d})${camp.base[s]?")
r("공 = 공업(자금 +10) · 연 = 연구(+3) · 조 = 조선소(보충 2배) · 요 = 요새 · ◌ 소행성대 · ≋ 성운","성계마다 고유한 특징이 있습니다. 이름 앞 글자가 그 표시이고, 성계를 누르면 효과가 나옵니다: 도 수도 · 공 공업 · 광 광산 · 항 무역항 · 연 연구 · 조 조선소 · 학 사관학교 · 관 관측소 · 곡 곡창 · 요 요새 · 포 궤도 포대 · 훈 훈련장 · 폭 이온 폭풍 · 중 중력권 · 풍 항성풍 · ◌ 소행성대 · ≋ 성운")
open(p,'w').write(s);print('ok')
