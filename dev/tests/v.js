const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:820},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{window.__sf.newCamp()});await p.reload();
const el=await p.$('#box');await el.screenshot({path:'pf.png'});
await p.click('[data-act="story"]');
await p.evaluate(()=>{const C=window.__sf.camp;C.own[13]=0;C.own[21]=0;C.dip.truce=2;C.wins=1});await p.click('[data-act="end"]');
let n=0;while(await p.$('[data-act="story"]')){n+=(await p.$$('.pf')).length;await p.click('[data-act="story"]')}
await p.click('[data-act="lore"]');console.log(n,(await p.$$('.pf')).length,errs);await b.close()})();
