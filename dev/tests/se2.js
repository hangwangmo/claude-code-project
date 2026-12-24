const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.waitForTimeout(300);
await p.click('[data-act="fac1"]');await p.click('[data-act="story"]');
const remap=()=>p.evaluate(()=>{window.__sf.renderTech();document.querySelector('[data-act="back"]').click()});
// 이야기 한 편 + 감청 대화 2편을 보게 한 뒤 전사 화면 확인
await p.evaluate(()=>{const C=window.__sf.camp;C.turn=6;C.own[13]=0;C.dlgT=C.turn});await remap();
console.log('이야기:',await p.evaluate(()=>document.querySelector('#box h3,#box h2').textContent));await p.click('#box [data-act="story"]');
const seen=[];
for(let i=0;i<6;i++){await p.evaluate(()=>{window.__sf.camp.dlgT=-1});await remap();await p.waitForTimeout(60);const r=await p.evaluate(()=>{const B=document.querySelector('#box'),x=B.querySelector('[data-act="story"]');if(document.querySelector('#ov').hidden||!x)return null;const o={t:B.querySelector('h3').textContent,sp:[...B.querySelectorAll('.dl b')].map(e=>e.textContent).join(' / ')};return o});if(!r)break;seen.push(r.t);console.log('대화:',r.t,'|',r.sp);if(r.t.includes('연합 함대 회선'))await p.screenshot({path:'se_int2.png'});await p.click('#box [data-act="story"]')}
await p.click('[data-act="lore"]');await p.waitForTimeout(200);await p.screenshot({path:'se_lore.png',fullPage:false});
console.log('전사 화면:',await p.evaluate(()=>{const B=document.querySelector('#box');return[...B.querySelectorAll('h4,h5,summary,b')].map(e=>e.textContent).filter(t=>t.length>2&&t.length<30).slice(0,14).join(' · ')}));
console.log(errs);await b.close()})();
