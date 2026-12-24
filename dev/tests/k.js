const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
// battle at 미르(7, nebula): bring 2 enemy fleets
await p.evaluate(()=>{const g=window.__sf;g.camp.fl.find(f=>f.side&&f.idx===2).loc=7;g.camp.fl.find(f=>f.side&&f.idx===3).loc=7;g.camp.fl.find(f=>!f.side&&f.idx===1).loc=7;g.endTurn()});
await p.click('[data-act="fight"]');
await p.keyboard.press('a');await p.keyboard.press('1');await p.mouse.click(420,250);
await p.screenshot({path:'dep.png'});
const d0=await p.evaluate(()=>window.__sf.fleets.filter(f=>!f.side).map(f=>[Math.round(f.x),Math.round(f.y),f.form,f.reform]));
await p.keyboard.press(' ');await p.keyboard.press('a');await p.mouse.click(640,360);await p.keyboard.press('q');await p.keyboard.press('w');await p.keyboard.press('r');
await p.keyboard.press('f');await p.keyboard.press('f');await p.waitForTimeout(7000);
await p.screenshot({path:'ord.png'});
const o=await p.evaluate(()=>{const g=window.__sf;const a=g.fleets.map(f=>[f.name,Math.round(f.sup),Math.round(f.cdv),Math.round(f.cdb),Math.round(f.cdr),f.dep||0]);const dp=JSON.stringify(g.mission.depot);let t=0;while(g.state==='play'&&t<900){g.step(.05);t+=.05}
 return {a,dp,dp2:JSON.stringify(g.mission.depot),end:g.state,res:document.querySelector('#box h2').textContent,sup:g.fleets.map(f=>Math.round(f.sup))}});
console.log(JSON.stringify(d0),JSON.stringify(o),errs);await b.close()})();
