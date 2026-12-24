p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
dlg = r'''
// ---------- 제독 대화 ----------
const S0=[0,0],RIO=[0,1],MIRA=[0,2],KAI=[0,3],YUNA=[0,4],DRA=[1,0],IRE=[1,1],TUL=[1,2],SER=[1,4];
const alive=w=>camp.fl.some(f=>f.side===w[0]&&f.a===w[1]);
const DLG=[
 {id:'d_eve',t:'작전 회의',need:[S0,RIO],when:c=>c.turn>=2,d:[[RIO,'제독, 케른은 코앞입니다. 제 함대만으로도 사흘이면 등대를 되찾습니다.'],[S0,'되찾는 건 사흘이면 되겠지. 지키는 건? 케른은 사방이 제국 항로와 닿아 있네. 보급선이 끊기면 함대는 싸우기도 전에 말라 가.'],[RIO,'…그래서 늘 지도부터 보시는 거군요.'],[S0,'자네가 적만 보니까, 누군가는 길을 봐야지.']]},
 {id:'d_duo',t:'망치와 모루',need:[MIRA,KAI],when:c=>c.turn>=4,d:[[KAI,'솔베 제독님, 원진만 고집하시면 적이 지루해서 돌아가겠습니다.'],[MIRA,'돌아가 주면 고맙지. 오르도 준장, 자네 함대는 빠르지만 얇아. 옆구리를 내주면 한 번에 무너져.'],[KAI,'그러니까 옆구리를 내주기 전에 제가 먼저 적 옆구리로 가는 겁니다.'],[MIRA,'그럼 내가 정면을 붙들고 있겠네. 망치는 모루가 있어야 쓸모가 있는 법이야.']]},
 {id:'d_sup',t:'끊긴 보급선',need:[S0,YUNA],when:c=>c.fl.some(f=>!f.side&&f.iso),d:[[YUNA,'제독, 함대 하나가 보급선 밖에 있습니다. 매일 함정이 떨어져 나가고 있어요.'],[S0,'수도와 이어진 성계 곁으로 물리거나, 길을 다시 이어야겠군.'],[YUNA,'전투에서도 마찬가지입니다. 보급부대 반경 밖에서는 물자가 돌아오지 않습니다. 화력은 숫자가 아니라 탄약에서 나옵니다.'],[S0,'페렐 제독이 함대 뒤를 봐 주니 내가 앞을 볼 수 있는 걸세.']]},
 {id:'d_lost',t:'돌아오지 못한 함대',need:[S0],when:c=>c.dead&&c.dead.length&&[MIRA,RIO,KAI,YUNA].some(alive),d:c=>{const o=[MIRA,RIO,KAI,YUNA].find(alive);return[[o,c.dead[0]+' 제독의 함대가 돌아오지 못했습니다.'],[S0,'…명단을 가져오게. 한 사람씩 읽겠네.'],[o,'제독, 밤을 새우셔도 다 못 읽으십니다.'],[S0,'그래도 읽어야지. 숫자로만 기억하기 시작하면, 우리도 등대를 한 손에 쥐려는 사람들과 다를 게 없어져.']]}},
 {id:'d_helga',t:'회랑 앞에서',need:[S0,MIRA],when:c=>c.own[13]===1&&c.fl.some(f=>!f.side&&ADJ[13].includes(f.loc)),d:[[MIRA,'헬가 회랑 요새. 삼십 년을 쌓은 벽입니다. 곧장 주성을 치면 방위 기지의 포화를 다 맞습니다.'],[S0,'외곽 항로부터 잡으면 보급부대가 따라올 수 있지. 시설을 빼앗으면 저쪽 살림도 흔들리고.'],[MIRA,'느리지만 확실한 길이군요. 강습은요?'],[S0,'빠르지만 비싸. 어느 쪽이든 고르는 건 우리야. 그게 공격하는 쪽이 가진 유일한 이점이지.']]},
 {id:'d_emp1',t:'감청 기록 — 아르겐 통신',emp:1,need:[DRA,IRE],when:c=>c.turn>=5,d:[[IRE,'원수, 연합 제독들은 전사자 명단을 밤새 읽는다더군요.'],[DRA,'감상적이군. 하지만 그런 지휘관 밑의 병사는 쉽게 무너지지 않아.'],[IRE,'폐하께서는 이 전쟁이 한 해 안에 끝난다고 하셨습니다.'],[DRA,'폐하는 겨울을 기억하시지. 나는 그 뒤의 봄을 기억하네. 배급이 풀리던 날 말이야. 그날을 지키려는 걸세, 호르트. 영토가 아니라.']]},
 {id:'d_emp2',t:'감청 기록 — 제국 함대 회선',emp:1,need:[TUL,SER],when:c=>c.own[13]===0,d:[[TUL,'헬가가 떨어졌다. 호르트가 물러난 탓이다.'],[SER,'가라드 제독, 회랑이 열린 건 우리가 연합 후방을 친다고 함대를 흩었기 때문입니다.'],[TUL,'…말조심해라, 노르.'],[SER,'조심은 연합 기동 함대나 하라고 하십시오. 다음엔 제가 저쪽 보급선을 끊으러 갑니다.']]},
 {id:'d_promo',t:'무거운 견장',need:[S0,KAI],when:c=>c.fl.some(f=>!f.side&&f.a===0&&f.rank>=3),d:[[KAI,'대장 진급 축하드립니다, 제독. 이제 견장이 무거워서 어깨가 기울겠습니다.'],[S0,'무거운 건 견장이 아니라 함대 정원일세. 따르는 배가 늘면 돌아오지 못하는 배도 늘어.'],[KAI,'그럼 제가 더 빨리 날아서 덜 잃게 하겠습니다.'],[S0,'…자네는 농담을 하다가 꼭 한 번씩 옳은 말을 하더군.']]},
 {id:'d_new',t:'예비역의 복귀',need:[S0],when:c=>c.fl.some(f=>!f.side&&f.a>=5),d:c=>{const f=c.fl.find(f=>!f.side&&f.a>=5),n=[0,f.a];return[[n,'예비역 '+PA[f.a].n+', 함대 지휘를 명 받았습니다. 솔직히 말씀드리면 십 년 만에 함교에 섭니다.'],[S0,'십 년 전의 함교를 아는 사람이 필요했네. 등대가 드문드문하던 시절의 항법을 아는 사람 말이야.'],[n,'별을 보고 가는 법이라면 잊지 않았습니다.'],[S0,'그럼 됐네. 나머지는 싸우면서 떠올리게.']]}},
 {id:'d_final',t:'아르겐의 문턱',need:[RIO,KAI],when:c=>c.fl.some(f=>!f.side&&(f.loc===21||f.loc===22)),d:[[RIO,'저게 아르겐인가. 생각보다 작군.'],[KAI,'수도 방위선에 기뢰원, 그 뒤에 베일 원수의 함대입니다. 작아 보이는 건 멀어서 그렇습니다.'],[RIO,'오르도, 겁나나?'],[KAI,'겁납니다. 그래서 제일 빨리 날 겁니다. 마르텐 제독님은요?'],[RIO,'…나도 겁난다. 그러니 같이 가자.']]}];
const dlines=x=>typeof x.d==='function'?x.d(camp):x.d;
const dsay=L=>L.map(([w,t])=>{const f=camp.fl.find(f=>f.side===w[0]&&f.a===w[1]),A=(w[0]?EA:PA)[w[1]],rk=f?rankOf(f):A.r;return`<div class="dl ${w[0]?'e':'u'}">${portrait(w[0],w[1],rk,44)}<div><b>${RANK[rk]} ${A.n}</b><p>${t}</p></div></div>`}).join('');
'''
r("let curStory=null;const sp=x=>","%s\nlet curStory=null,curDlg=null;const sp=x=>"%dlg)
r("return}}\n  const mine=ssel!==null?at(ssel,0):[],L=linked(0)","return}\n   const dg=c.dlgT!==c.turn&&DLG.find(x=>!c.seen.includes(x.id)&&x.need.every(alive)&&x.when(c));if(dg){curDlg=dg;const L=dlines(dg);c.dlgL=c.dlgL||{};c.dlgL[dg.id]=L;show(`<span class=\"eyebrow\">제 ${c.turn} 턴 · ${dg.emp?'감청 기록':'함교 대화'}</span><h3>${dg.t}</h3>${dsay(L)}${dg.emp?'':'<p class=\"dim\">대화에 참여한 제독의 경험 +5</p>'}<div class=\"row\"><button class=\"primary\" data-act=\"story\">계속</button></div>`);return}}\n  const mine=ssel!==null?at(ssel,0):[],L=linked(0)")
r("  else if(d.act==='story'){if(curStory)camp.seen.push(curStory);curStory=null;save();renderMap()}",
  "  else if(d.act==='story'){if(curStory)camp.seen.push(curStory);else if(curDlg){camp.seen.push(curDlg.id);camp.dlgT=camp.turn;if(!curDlg.emp)for(const w of new Set(camp.dlgL[curDlg.id].map(l=>l[0][1]))){const f=camp.fl.find(f=>!f.side&&f.a===w);if(f)f.xp+=5}}curStory=curDlg=null;save();renderMap()}")
r("join(''),true)}\n","join('')+DLG.filter(x=>camp.seen.includes(x.id)&&camp.dlgL&&camp.dlgL[x.id]).map(x=>`<div class=\"tc\"><b>${x.emp?'감청 기록':'함교 대화'} · ${x.t}</b>${dsay(camp.dlgL[x.id])}</div>`).join(''),true)}\n",1)
r("    if(f.fate==='궤멸'){camp.fl.splice(camp.fl.indexOf(f.src),1);","    if(f.fate==='궤멸'){if(!f.side)(camp.dead=camp.dead||[]).push(f.adm);camp.fl.splice(camp.fl.indexOf(f.src),1);")
r(".pfr{",".dl{display:flex;gap:10px;align-items:flex-start;margin:10px 0}\n.dl svg{flex:0 0 auto;border:1px solid var(--line);border-radius:4px}\n.dl b{font-size:12px}\n.dl.e b{color:var(--empire)}.dl.u b{color:var(--union)}\n.dl p{margin:2px 0 0;font-family:\"Nanum Myeongjo\",\"AppleMyungjo\",serif;font-size:15px;line-height:1.7;color:var(--ink);max-width:56ch}\n.dl.e{flex-direction:row-reverse;text-align:right}\n.pfr{")
open(p,'w').write(s);print('ok')
