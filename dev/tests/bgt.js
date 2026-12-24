const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:820},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const go=(sys,z)=>p.evaluate(([sys,z])=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<2)f.loc=sys;C.zt[sys]=z;g.endTurn();g.startBattle();document.querySelector('#bpause').click();const t0=performance.now();for(let i=0;i<40;i++)g.step(.05);return performance.now()-t0},[sys,z]);
await go(13,2);await p.waitForTimeout(500);await p.screenshot({path:'bg1.png'});
await go(18,0);await p.waitForTimeout(500);await p.screenshot({path:'bg2.png'});
const fps=await p.evaluate(()=>new Promise(r=>{let n=0;const t=performance.now();const f=()=>{n++;if(performance.now()-t>1500)r(Math.round(n/1.5));else requestAnimationFrame(f)};requestAnimationFrame(f)}));
console.log('fps',fps,errs);await b.close()})();
