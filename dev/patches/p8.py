p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
story = r'''
// ---------- 이야기 ----------
const STORY=[
 {id:'pro',t:'긴 침묵 이후',when:()=>true,x:['백이십 년 전, 성계와 성계를 잇던 등대망이 한꺼번에 꺼졌다. 사람들은 그 시절을 「긴 침묵」이라 부른다. 항로를 잃은 식민 세계들은 저마다 혼자 살아남아야 했다.','서쪽의 세계들은 세레스에 모여 대표를 뽑고 공화연합을 세웠다. 굶주림이 더 깊었던 동쪽에서는 배급과 함대를 쥔 아르겐 가문이 질서를 세웠고, 그 질서는 삼대 만에 제국이 되었다.','등대가 하나둘 다시 켜지자 두 나라는 서로를 발견했다. 그리고 석 달 전, 제국 함대가 연합 항로 한가운데의 케른 등대를 점거했다. 황제 마그누스는 선언했다. “등대는 다시는 꺼져서는 안 된다. 하나의 손이 지켜야 한다.”','연합 평의회는 한서진 제독에게 전 함대의 지휘를 맡겼다.']},
 {id:'first',t:'첫 승전보',when:c=>c.wins>=1,x:['세레스 광장에 승전보가 걸렸다. 평의회 의장 다린 오슬로는 연설했다. “우리는 등대를 독점하려는 것이 아닙니다. 함께 쓰려는 것입니다.”','그러나 전선의 제독들은 알고 있었다. 제국의 본대는 아직 움직이지 않았다.']},
 {id:'kern',t:'케른 등대 탈환',when:c=>c.own[11]===0,x:['등대 관제실에는 제국 기술단이 남긴 기록이 있었다. 제국은 등대를 고치고 있던 것이 아니었다. 황실의 암호 없이는 켜지지 않도록 다시 짜고 있었다. 항로를 여닫는 열쇠를 한 사람이 쥐는 세계. 그것이 마그누스가 말한 「하나의 손」이었다.','기록을 읽던 미라 솔베가 말했다. “굶주려 본 사람들이 내놓은 답이군요. 틀렸지만, 이해는 갑니다.”']},
 {id:'trion',t:'트리온 함락',when:c=>c.own[10]===1,x:['연합의 방패라 불리던 트리온 요새에 제국기가 올랐다. 세레스 평의회에서는 강화를 청하자는 목소리가 처음으로 나왔다.','오슬로 의장은 표결을 하루 미뤘다. “함대가 아직 싸우고 있습니다. 우리가 먼저 무너질 수는 없습니다.”']},
 {id:'helga',t:'헬가 회랑 돌파',when:c=>c.own[13]===0,x:['제국이 삼십 년 동안 쌓은 회랑 요새가 떨어졌다. 수비 사령관 이레네 호르트는 물러나며 암호도 걸지 않은 전문을 남겼다.','“귀관들은 문을 열었다. 그 너머에 무엇이 있는지 보라. 우리는 침묵 속에서 사천만을 굶겨 잃었다. 다시는 그러지 않겠다고 맹세한 사람들이 제국을 만들었다.”','회랑 너머의 제국령은 적국이기 이전에, 같은 재난을 다르게 견딘 사람들의 땅이었다.']},
 {id:'ceres',t:'세레스의 밤',when:c=>c.zp[0]>0||c.fl.some(f=>f.side&&f.loc===0),x:['제국 함대가 수도 성계에 들어왔다. 피난선이 궤도를 메웠지만 평의회는 세레스를 떠나지 않았다.','오슬로 의장은 전 함대에 한 줄을 보냈다. “여러분이 돌아올 곳은 여기 있습니다.”']},
 {id:'truce',t:'오르도바의 밀사',when:c=>c.dip.truce>0,x:['중립 오르도바 상업동맹의 중재로 포성이 멎었다. 양쪽 모두 이것이 평화가 아니라 숨 고르기임을 알았다.','그래도 휴전선의 병사들은 백이십 년 만에 처음으로 서로의 방송을 들었다. 같은 옛 노래를, 다른 억양으로 부르고 있었다.']},
 {id:'inner',t:'황제의 방송',when:c=>c.own[21]===0||c.own[22]===0||c.zp[23]>0,x:['연합 함대가 아르겐의 문턱에 닿자, 황제 마그누스가 처음으로 연합을 향해 직접 방송했다. “나는 침묵의 마지막 겨울에 태어났다. 너희가 선거를 치르는 동안 우리는 배급표를 셌다. 등대를 여럿이 나눠 쥐면, 누군가는 다시 끄게 된다.”','한서진은 답신을 보냈다. “한 사람이 쥔 열쇠는 그 한 사람과 함께 꺼집니다. 옛 등대도 그렇게 꺼졌습니다.”','답은 오지 않았다. 드라코 베일의 수도 함대가 아르겐 궤도에 전개했다.']},
 {id:'crumble',t:'무너지는 전열',when:c=>c.turn>1&&c.fl.filter(f=>f.side).length<=2,x:['제국 함대의 절반 넘게가 돌아오지 못했다. 아르겐에서는 등대 암호를 원로들과 나누자는 상소가 올라왔다는 소문이 돌았다.','황제는 아직 답하지 않았다.']}];
const END={win:['아르겐 상공에 연합 함대가 들어섰다. 황제 마그누스는 항전을 명하지 않았다. 그는 등대 암호가 담긴 인장을 직접 들고 나와 한서진에게 건넸다. “끄지 마라. 그것만 약속해라.”','이듬해 트리온에서 맺은 협정으로 등대망은 어느 한 나라의 것도 아니게 되었다. 열쇠는 스물네 성계가 나눠 쥐었고, 하나가 꺼져도 나머지가 길을 밝혔다. 긴 침묵은 그렇게, 백이십 년 만에 끝났다.'],
 lose:['세레스에 제국기가 올랐다. 평의회는 해산되었고 등대망은 황실의 암호 아래 하나로 묶였다. 항로는 다시 밝아졌고, 배급은 공평했으며, 누구도 굶지 않았다.','다만 등대가 켜지고 꺼지는 시각을 정하는 것은 이제 한 사람이었다. 사람들은 밤마다 등대를 올려다보며, 그 한 사람이 오래 살기를 빌었다.']};
let curStory=null;const sp=x=>x.map(t=>`<p class="st">${t}</p>`).join('');
function renderLore(){state='tech';show(`<div class="row"><h3>전사(戰史)</h3><span class="sp"></span><button data-act="back">성계 지도로</button></div>`+STORY.filter(x=>camp.seen.includes(x.id)).map(x=>`<div class="tc"><b>${x.t}</b>${sp(x.x)}</div>`).join(''),true)}
'''
r("function renderMap(){","%s\nfunction renderMap(){"%story)
r("<p>${c.over==='win'?'연합 함대가 아르겐 상공에 진입했다. 제국은 휴전을 청했고 긴 전쟁이 끝났다.':'연합은 더 싸울 힘을 잃었다. 세레스의 깃발이 내려졌다.'}</p>","${sp(END[c.over])}")
r("    return;\n  }\n  const mine=ssel!==null?at(ssel,0):[],L=linked(0)","    return;\n  }\n  {const st=STORY.find(x=>!c.seen.includes(x.id)&&x.when(c));if(st){curStory=st.id;show(`<span class=\"eyebrow\">제 ${c.turn} 턴 · 전사(戰史)</span><h2>${st.t}</h2>${sp(st.x)}<div class=\"row\"><button class=\"primary\" data-act=\"story\">계속</button></div>`);return}}\n  const mine=ssel!==null?at(ssel,0):[],L=linked(0)")
r("function fill(c){","function fill(c){c.seen=c.seen||[];")
r("</button><span class=\"sp\"></span><button data-act=\"save\">","</button><button data-act=\"lore\">전사</button><span class=\"sp\"></span><button data-act=\"save\">")
r("  else if(d.act==='adm')renderAdm();","  else if(d.act==='story'){if(curStory)camp.seen.push(curStory);curStory=null;save();renderMap()}\n  else if(d.act==='lore')renderLore();\n  else if(d.act==='adm')renderAdm();")
r("  state='end';paused=true;deploy=false;sfx(win?'win':'lose');","  state='end';paused=true;deploy=false;sfx(win?'win':'lose');if(win)camp.wins=(camp.wins||0)+1;")
r(".zr{",".st{font-family:\"Nanum Myeongjo\",\"AppleMyungjo\",serif;line-height:1.85;font-size:15px;margin:.5em 0;max-width:62ch}\n.zr{")
r("log:['전쟁이 시작되었다. 제국 수도 아르겐을 점령하라.']","log:['케른 등대 점거로 전쟁이 시작되었다. 제국 수도 아르겐을 점령하라.']")
open(p,'w').write(s);print('ok')
