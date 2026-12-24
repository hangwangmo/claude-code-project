const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:820},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const info=await p.evaluate(()=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<2)f.loc=sys;C.zt[sys]=0;g.endTurn();g.startBattle();document.querySelector('#bpause').click();
  const F=g.fleets,u=F.filter(f=>!f.side&&!f.tr),e=F.filter(f=>f.side&&!f.tr);
  // 붙여 놓고 교전
  u.forEach((f,i)=>{f.x=650;f.y=330+i*170;f.h=0});e.forEach((f,i)=>{f.x=930;f.y=400+i*170;f.h=Math.PI});
  for(let i=0;i<60;i++)g.step(.03);
  return {state:g.state,n:F.length,tg:F.map(f=>!!f.tgt)}});
console.log(JSON.stringify(info));
await p.waitForTimeout(1200);await p.mouse.click(540,300);await p.waitForTimeout(200);await p.screenshot({path:'fx1.png'});
// 궤멸 폭발
await p.evaluate(()=>{const g=window.__sf,e=g.fleets.find(f=>f.side&&!f.tr&&f.alive);e.ships=200;for(let i=0;i<8;i++)g.step(.03)});
await p.waitForTimeout(350);await p.screenshot({path:'fx2.png'});
const fps=await p.evaluate(()=>new Promise(r=>{let n=0;const t=performance.now();const f=()=>{n++;if(performance.now()-t>1500)r(Math.round(n/1.5));else requestAnimationFrame(f)};requestAnimationFrame(f)}));
console.log('fps',fps,await p.evaluate(()=>window.__sf.state),errs);await b.close()})();
