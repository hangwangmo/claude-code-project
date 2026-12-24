const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [nm,mx] of [['g1',1],['g2',19],['g3',49],['g4',79]]){const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.evaluate(()=>localStorage.clear());await p.reload();
await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));await p.waitForTimeout(200);
const info=await p.evaluate((mx)=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;C.turn=mx;const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<2)f.loc=sys;C.zt[sys]=0;g.endTurn();g.startBattle();document.querySelector('#bpause').click();return [g.state,C.turn]},mx);
for(let i=0;i<40;i++)await p.evaluate(()=>window.__sf.step(.05));
await p.waitForTimeout(600);await p.screenshot({path:nm+'.png'});console.log(nm,JSON.stringify(info),errs);await p.close()}
await b.close()})();
