const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:1100}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.waitForTimeout(300);
await p.click('[data-act="fac1"]');await p.click('[data-act="story"]');
const remap=()=>p.evaluate(()=>{window.__sf.renderTech();document.querySelector('[data-act="back"]').click()});
await p.evaluate(()=>{const C=window.__sf.camp;C.dlgT=C.turn;C.cr=400});
await p.click('[data-act="dip"]');await p.waitForTimeout(250);await p.screenshot({path:'dl_dip1.png'});
// 외교 행동: 버튼 목록과 휴전 제의
const btns=await p.evaluate(()=>[...document.querySelectorAll('#box [data-do]')].map(e=>e.dataset.do+'='+e.textContent.trim()+(e.disabled?'(잠김)':'')));console.log('외교 버튼:',btns.join(' | '));
const tr=btns.find(x=>/휴전/.test(x));if(tr){await p.evaluate(k=>{const C=window.__sf.camp;C.dip.cd=0;const o=Math.random;Math.random=()=>0;document.querySelector('#box [data-do="'+k+'"]').click();Math.random=o},tr.split('=')[0]);await p.waitForTimeout(200);
  console.log('휴전 결과:',await p.evaluate(()=>JSON.stringify({truce:window.__sf.camp.dip.truce,msg:window.__sf.camp.dip.msg})));await p.screenshot({path:'dl_dip2.png'})}
await p.click('#box [data-act="back"]');await p.waitForTimeout(150);
// 휴전 이야기, 대화 몇 편을 본 뒤 전사
for(let i=0;i<2;i++){const x=await p.$('#box [data-act="story"]');if(x&&!(await p.evaluate(()=>document.querySelector('#ov').hidden))){console.log('뜬 것:',await p.evaluate(()=>document.querySelector('#box h3,#box h2').textContent));await x.click();await p.waitForTimeout(80)}}
await p.evaluate(()=>{const C=window.__sf.camp;C.turn=6});
for(let i=0;i<4;i++){await p.evaluate(()=>{window.__sf.camp.dlgT=-1});await remap();await p.waitForTimeout(80);const x=await p.$('#box [data-act="story"]');if(!x||await p.evaluate(()=>document.querySelector('#ov').hidden))break;console.log('뜬 것:',await p.evaluate(()=>document.querySelector('#box h3,#box h2').textContent));await x.click()}
await p.evaluate(()=>{window.__sf.camp.dlgT=window.__sf.camp.turn});await remap();
await p.click('[data-act="lore"]');await p.waitForTimeout(250);await p.screenshot({path:'dl_lore1.png'});
await p.evaluate(()=>{const B=document.querySelector('#box');B.scrollTop=B.scrollHeight;window.scrollTo(0,document.body.scrollHeight);(document.querySelector('#ov')||{}).scrollTop=1e5});await p.waitForTimeout(150);await p.screenshot({path:'dl_lore2.png'});
console.log(errs);await b.close()})();
