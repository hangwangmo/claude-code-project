const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const o=await p.evaluate(()=>{const g=window.__sf,o={};
 const base=(sys)=>{g.newCamp();const C=g.camp;C.fl.find(f=>!f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=23;C.fl.find(f=>f.side&&f.idx===1).loc=sys;g.endTurn();if(g.state!=='brief')return g.state;const br=document.querySelector('#box .stat').textContent;g.startBattle();return {br:br.slice(-90),base:C.base[sys],f:g.fleets.filter(f=>!f.tr&&f.idx===1).map(f=>(f.side?'e':'p')+' def'+f.def.toFixed(2)+' sdr'+(f.sdr||1).toFixed(2))}};
 o.d3=base(16);o.d2=base(19);o.d1=base(21);o.d0=base(23);
 g.newCamp();o.base=g.camp.base.join('');
 // passive bot 14 turns
 const out=[];for(let t=0;t<14&&!g.camp.over;t++){g.endTurn();let n=0;while(g.state==='brief'&&n++<8){g.startBattle();document.querySelector('#bpause').click();let k=0;while(g.state==='play'&&k<900){if(Math.round(k*20)%40===0)for(const f of g.fleets)if(!f.side&&f.alive&&!f.rout&&!f.tr){const o=g.fleets.find(o=>o.side&&o.alive&&!o.rout&&!o.tr);if(o)f.order={type:'attack',t:o}}g.step(.05);k+=.05}out.push(g.camp.turn+':'+document.querySelector('#box h2').textContent);g.nextBattle()}}
 o.bot={out,turn:g.camp.turn,over:g.camp.over,own:g.camp.own.join('')};return o});
console.log(JSON.stringify(o,null,1));
await p.evaluate(()=>window.__sf.newCamp());await p.reload();await p.click('[data-sys="1"]');await p.screenshot({path:'home.png'});
console.log(errs);await b.close()})();
