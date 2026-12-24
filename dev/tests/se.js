const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message+' '+(e.stack||'').split('\n')[1]));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.waitForTimeout(300);
await p.click('[data-act="fac1"]');await p.waitForTimeout(200);
const rd=()=>p.evaluate(()=>{const B=document.querySelector('#box'),ov=document.querySelector('#ov');if(!B||ov.hidden)return null;const h=B.querySelector('h3,h2');return{t:h?h.textContent:'',who:[...B.querySelectorAll('figcaption')].map(e=>e.innerText.replace(/\n/g,' ')).join(', '),sp:[...B.querySelectorAll('.dl b')].map(e=>e.textContent).join(' / '),p:B.querySelectorAll('p.st,.dl p').length,first:(B.querySelector('p.st,.dl p')||{}).textContent?.slice(0,46),head:(B.querySelector('.comh span')||{}).textContent||'',hasBtn:!!B.querySelector('[data-act="story"]')}});
const remap=()=>p.evaluate(()=>{window.__sf.renderTech();document.querySelector('[data-act="back"]').click()});
const cont=()=>p.evaluate(()=>{const x=document.querySelector('#box [data-act="story"]');if(x)x.click()});
// 이야기
const steps=[['pro','0'],['first','C.wins=1'],['kern','C.own[11]=0'],['trion','C.own[10]=1'],['helga','C.own[13]=0'],['ceres','C.zp[0]=1'],['truce','C.dip.truce=3'],['inner','C.own[21]=0'],['crumble','C.turn=5;C.fl=C.fl.filter(f=>!f.side||f.idx<2)']];
for(const[id,code]of steps){await p.evaluate(code=>{const C=window.__sf.camp;C.dlgT=C.turn;eval(code);C.dlgT=C.turn},code);if(id!=='pro')await remap();await p.waitForTimeout(80);const r=await rd();
  if(id==='pro'||id==='helga'||id==='inner')await p.screenshot({path:'se_'+id+'.png'});
  console.log('이야기',id,'→',r?`「${r.t}」 인물[${r.who}] 문단 ${r.p} | ${r.first}…`:'안 뜸');await cont();await p.waitForTimeout(60);
  const seen=await p.evaluate(id=>window.__sf.camp.seen.includes(id),id);if(!seen)console.log('   !! seen 미기록',id)}
// 대화
await p.evaluate(()=>{const C=window.__sf.camp;C.dip.truce=0;C.own[13]=1;C.turn=6;const P=C.fl.filter(f=>!f.side);P[0].loc=10;P[0].rank=3;P[1].iso=true;C.dead=['바스 켈른'];P[2].loc=21});
const got=[];
for(let i=0;i<14;i++){await p.evaluate(()=>{window.__sf.camp.dlgT=-1});await remap();await p.waitForTimeout(80);const r=await rd();if(!r||!r.hasBtn){
    const st=await p.evaluate(()=>{const C=window.__sf.camp;if(C.own[13]===1){C.own[13]=0;return 'flip13'}const f=C.fl.find(f=>!f.side&&f.idx===4);if(f&&f.a<5){f.a=5;return 'reserve'}return 'done'});if(st==='done')break;continue}
  got.push(r.t);if(['작전 회의','감청 기록 — 세레스 통신','세레스의 문턱'].includes(r.t))await p.screenshot({path:'se_d'+got.length+'.png'});
  console.log('대화',got.length,`「${r.t}」 [${r.head}] 화자: ${r.sp} | ${r.first}…`);await cont();await p.waitForTimeout(60)}
console.log('뜬 대화 수',got.length);
// 결말
for(const k of['win','lose']){await p.evaluate(k=>{window.__sf.camp.over=k},k);await remap();await p.waitForTimeout(80);const r=await rd();await p.screenshot({path:'se_end_'+k+'.png'});console.log('결말',k,'→',r?`「${r.t}」 인물[${r.who}] 문단 ${r.p} | ${r.first}…`:'안 뜸')}
// 전사 화면
await p.evaluate(()=>{window.__sf.camp.over=null});await p.evaluate(()=>{document.querySelector('[data-act="lore"]')?.click()});await p.waitForTimeout(150);
console.log('전사:',await p.evaluate(()=>{const B=document.querySelector('#box');return B.querySelectorAll('h4,.ch,details,section').length+' 항목 / '+B.innerText.length+'자 / '+B.innerText.slice(0,80).replace(/\n+/g,' / ')}));await p.screenshot({path:'se_lore.png'});
console.log(errs);await b.close()})();
