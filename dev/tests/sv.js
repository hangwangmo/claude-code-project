const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));await p.waitForTimeout(200);
await p.evaluate(()=>{const g=window.__sf,C=g.camp;C.dlgT=1e9;C.own[12]=0;C.own[13]=0});
await p.click('[data-act="save"]');await p.click('[data-sv="save:1"]');await p.waitForTimeout(100);
const again=await p.$('[data-sv="save:1"]');console.log(await again.textContent());
await p.screenshot({path:'sv1.png'});
console.log('slot1',await p.evaluate(()=>!!localStorage.getItem('sf_slot1')));
await p.click('[data-act="back"]');
await p.evaluate(()=>{const g=window.__sf,C=g.camp;C.dlgT=-99;for(let i=0;i<3;i++){g.endTurn();document.querySelectorAll('[data-act="story"]').forEach(b=>b.click())}});
await p.waitForTimeout(200);for(let i=0;i<4;i++){const s=await p.$('[data-act="story"]');if(s)await s.click()}
const l=await p.$('[data-act="lore"]');if(l)await l.click();else console.log('no lore btn',await p.evaluate(()=>[...document.querySelectorAll('[data-act]')].map(b=>b.dataset.act).join()));
await p.screenshot({path:'sv2.png'});
console.log(errs);await b.close()})();
