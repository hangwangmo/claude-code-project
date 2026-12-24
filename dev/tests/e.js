const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
// stage a winnable battle: weak enemy fleet enters 칼리스 (22k defenders)
const r=await p.evaluate(()=>{const g=window.__sf;const e=g.camp.fl.find(f=>f.side&&f.idx===5);e.loc=3;e.ships=6000;g.camp.fl.find(f=>!f.side&&f.idx===1).ships=9000;
 g.endTurn();g.startBattle();let t=0;
 while(g.state==='play'&&t<900){if(Math.round(t*20)%40===0){const F=g.fleets;for(const f of F)if(f.side===0&&f.alive&&!f.rout){const o=F.find(o=>o.side&&o.alive);if(o)f.order={type:'attack',t:o}}}g.step(.05);t+=.05}
 return {res:document.querySelector('#box').innerText.replace(/\n+/g,' | '),items:g.camp.items,rp:g.camp.rp,pl:g.camp.fl.filter(f=>!f.side).map(f=>[f.idx,f.ships,f.lv,f.xp,f.pt])}});
console.log(JSON.stringify(r));
await p.screenshot({path:'res.png'});
await p.click('[data-act="next"]');
await p.evaluate(()=>{const g=window.__sf;g.camp.fl[1].lv=5;g.camp.fl[1].pt=2;g.camp.items.push('aim','flag')});
await p.click('[data-act="adm"]');
await p.click('[data-up="1:pa"]');await p.click('[data-eq="1:aim"]');
await p.screenshot({path:'adm.png'});
const f=await p.evaluate(()=>{const f=window.__sf.camp.fl[1];return [f.pa,f.pt,f.item,window.__sf.camp.items]});
console.log(JSON.stringify(f),errs);await b.close()})();
