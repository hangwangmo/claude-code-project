const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.waitForTimeout(300);
await p.screenshot({path:'st1.png'});
await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));await p.waitForTimeout(200);
let shots=0;
for(let i=0;i<8&&shots<2;i++){await p.evaluate(()=>window.__sf.endTurn());await p.waitForTimeout(150);
  for(let k=0;k<3;k++){const d=await p.$('.dlgv');if(d&&shots<2){await p.waitForTimeout(2300);shots++;await p.screenshot({path:'st'+(shots+1)+'.png'});console.log('dlg',await p.evaluate(()=>document.querySelector('.dlgv').className))}
    const s=await p.$('[data-act="story"]');if(s){await s.click();await p.waitForTimeout(120)}else break}
  const f=await p.$('[data-act="fight"]');if(f)break}
await p.evaluate(()=>{const g=window.__sf;g.newCamp();g.camp.seen=['pro'];g.camp.dlgT=1e9;g.camp.over='win';g.act&&0;});
await p.reload();await p.waitForTimeout(300);await p.screenshot({path:'st4.png'});
console.log(errs);await b.close()})();
