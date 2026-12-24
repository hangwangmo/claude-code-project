const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const h=()=>p.$eval('#box',e=>(e.querySelector('h2,h3')||{}).textContent);
const o=[];o.push(await h());await p.screenshot({path:'story.png'});
await p.click('[data-act="story"]');o.push('map:'+(await p.$$('.node')).length);
await p.evaluate(()=>{const C=window.__sf.camp;C.own[11]=0;C.own[13]=0;C.dip.truce=2});
await p.click('[data-act="end"]');
for(let i=0;i<5;i++){const t=await h();if(!await p.$('[data-act="story"]'))break;o.push(t);await p.click('[data-act="story"]')}
await p.click('[data-act="lore"]');o.push('lore:'+(await p.$$('.tc')).length);await p.click('[data-act="back"]');
await p.reload();o.push('reload story?'+!!(await p.$('[data-act="story"]')));
await p.evaluate(()=>{const C=window.__sf.camp;C.own[23]=0;window.__sf.endTurn()});o.push(await h(),(await p.$$eval('.st',e=>e.length)));
await p.click('[data-act="new!"]');o.push(await h());
console.log(o,errs);await b.close()})();
