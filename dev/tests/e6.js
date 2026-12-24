const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));
console.log(await p.evaluate(()=>{const g=window.__sf,C=g.camp,o=[];for(const t of[1,6,7,12,13,84,85,91]){C.turn=t;g.renderTech();o.push(t+'턴:'+document.querySelector('.ledger div:nth-child(5) b').textContent.trim().split(' ')[0])}return o.join('  ')}),errs);await b.close()})();
