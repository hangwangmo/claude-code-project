const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{const g=window.__sf;g.camp.rp=200;g.camp.turn=14});
await p.click('[data-act="tech"]');
for(const k of ['w1','w2','d1','m1','m2','m3'])await p.click(`[data-buy="${k}"]`);
await p.screenshot({path:'tech.png'});
const r=await p.evaluate(()=>{const g=window.__sf;g.camp.turn=1;const full=g.camp.fl.filter(f=>!f.side).map(f=>f.full);g.renderTech();
 // force a battle: move enemy onto 칼리스
 g.camp.fl.find(f=>f.side&&f.idx===2).loc=3;g.camp.turn=14;g.endTurn();const st=g.state;g.startBattle();
 const pf=g.fleets[0],ef=g.fleets.find(f=>f.side);let t=0;while(g.state==='play'&&t<600){g.step(.05);t+=.05}
 return {full,st,p:[pf.atk,pf.def,pf.mob,pf.rm,pf.rt,pf.fb,pf.mr],e:[ef.atk,ef.def,ef.rm,ef.rt],end:g.state,rp:g.camp.rp,tech:g.camp.tech}});
console.log(JSON.stringify(r),errs);await b.close()})();
