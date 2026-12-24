const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.click('[data-sys="0"]');
const adj=await p.$$eval('.node.adj',e=>e.map(x=>x.dataset.sys).join());
await p.click('[data-sys="6"]'); // 2-hop 0->3->6
await p.click('[data-sys="10"]');
await p.screenshot({path:'big.png'});
const r=await p.evaluate(()=>{const g=window.__sf,c=g.camp,o={dest:c.fl[0].dest,cr:c.cr};
 // isolation: enemy takes 3 & 6,7 behind -> simulate by flipping ownership around 트리온(10)
 for(const i of [6,7,3,11,12])c.own[i]=1;c.fl.find(f=>!f.side&&f.idx===3).loc=0;c.fl.find(f=>!f.side&&f.idx===4).loc=0;c.fl.find(f=>!f.side&&f.idx===2).loc=0;c.fl[0].dest=null;
 c.dip.truce=3;const s0=c.fl[1].ships;g.endTurn();o.state=g.state;o.iso=c.fl[1].iso;o.lost=s0-c.fl[1].ships;o.log=c.log.slice(0,3);o.turn=c.turn;return o});
await p.screenshot({path:'big2.png'});
// bot campaign fresh
const q=await p.evaluate(()=>{const g=window.__sf;g.newCamp();const out=[];
 for(let t=0;t<14&&!g.camp.over;t++){g.endTurn();let n=0;while(g.state==='brief'&&n++<8){g.startBattle();let k=0;while(g.state==='play'&&k<900){if(Math.round(k*20)%40===0)for(const f of g.fleets)if(!f.side&&f.alive&&!f.rout){const o=g.fleets.find(o=>o.side&&o.alive&&!o.rout);if(o)f.order={type:'attack',t:o}}g.step(.05);k+=.05}out.push(g.camp.turn+':'+document.querySelector('#box h2').textContent);g.nextBattle()}}
 return {out,turn:g.camp.turn,over:g.camp.over,own:g.camp.own.join(''),e:g.camp.fl.filter(f=>f.side).map(f=>f.loc+':'+f.ships).join(' ')}});
console.log(adj,JSON.stringify(r),JSON.stringify(q),errs);await b.close()})();
