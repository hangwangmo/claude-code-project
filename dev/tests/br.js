const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));await p.waitForTimeout(200);
await p.evaluate(()=>{const g=window.__sf,C=g.camp;C.dlgT=1e9;const sys=13;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<2)f.loc=sys;C.zt[sys]=0;g.endTurn()});
await p.waitForTimeout(300);await p.screenshot({path:'br1.png'});
const z=await p.$$('[data-zt]');console.log('zbtn',z.length);if(z.length>1){await z[z.length-1].click();await p.waitForTimeout(100);await p.screenshot({path:'br3.png'})}
await p.click('[data-act="fight"]');
await p.evaluate(()=>{const g=window.__sf;document.querySelector('#bpause').click();const F=g.fleets;for(const e of F.filter(f=>f.side))e.ships=160;const u=F.filter(f=>!f.side&&!f.tr),e=F.filter(f=>f.side&&!f.tr);u.forEach((f,i)=>{f.x=700;f.y=380+i*150});e.forEach((f,i)=>{f.x=900;f.y=420+i*150});for(let i=0;i<300&&g.state==='play';i++)g.step(.05)});
await p.waitForTimeout(400);await p.screenshot({path:'br2.png'});
console.log(await p.evaluate(()=>window.__sf.state),errs);await b.close()})();
