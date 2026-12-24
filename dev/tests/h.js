const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{const g=window.__sf;g.camp.fl[3].pt=2;g.camp.fl[3].merit=55});
await p.click('[data-act="adm"]');await p.click('[data-up="3:pl"]');
await p.screenshot({path:'adm2.png'});
await p.click('[data-act="back"]');
const r=await p.evaluate(()=>{const g=window.__sf;const e=g.camp.fl.find(f=>f.side&&f.idx===2);e.loc=3;g.camp.fl.find(f=>f.side&&f.idx===3).loc=3;g.endTurn();return g.state});
await p.screenshot({path:'brief2.png'});
await p.click('[data-act="fight"]');await p.keyboard.press('a');await p.keyboard.press('1');await p.mouse.click(1000,400);await p.keyboard.press('f');await p.keyboard.press('f');
await p.waitForTimeout(7000);await p.keyboard.press(' ');
await p.screenshot({path:'bat2.png'});
await p.screenshot({path:'bat2z.png',clip:{x:420,y:150,width:520,height:400}});
const o=await p.evaluate(()=>{const g=window.__sf;let t=0;const pf=g.fleets.map(f=>[f.name,f.cmd,f.rank,f.atk.toFixed(2),f.mr.toFixed(2)]);while(g.state==='play'&&t<900){g.step(.05);t+=.05}
 return {pf,res:document.querySelector('#box').innerText.replace(/\n+/g,' | ').slice(0,500),pl:g.camp.fl.filter(f=>!f.side).map(f=>[f.idx,f.rank,f.merit,f.full,f.ships])}});
console.log(r,JSON.stringify(o),errs);await b.close()})();
