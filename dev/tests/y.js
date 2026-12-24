const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const o=await p.evaluate(()=>{const g=window.__sf,o={};g.newCamp();let C=g.camp;
 // direct strike on empty 발트(14) main planet
 for(const f of C.fl)if(f.side)f.loc=23;const me=C.fl.find(f=>!f.side&&f.idx===1);me.loc=14;C.zt[14]=2;const s0=me.ships;g.endTurn();
 o.direct={own:C.own[14],lost:s0-me.ships,log:C.log.slice(0,3)};
 // sequential: facility only first on 소렌(16)
 me.loc=16;C.zt[16]=1;g.endTurn();o.fac={zp:C.zp[16],log:C.log[0]};
 // battle skip at 헬가(13) target 주성
 g.newCamp();C=g.camp;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=23;C.fl.find(f=>!f.side&&f.idx===1).loc=13;C.zt[13]=2;g.endTurn();
 o.brief=document.querySelector('#box').textContent.slice(0,230);
 g.startBattle();o.fl=g.fleets.map(f=>(f.side?'e':'p')+(f.tr?'TR':'')+' def'+f.def.toFixed(2)+' sup'+f.sup);return o});
console.log(JSON.stringify(o,null,1));
// UI: click zone buttons on map
await p.evaluate(()=>{window.__sf.newCamp()});await p.reload();
await p.click('[data-sys="13"]');await p.click('[data-zt="13:1"]');
const pr=await p.$$eval('[data-zt]',e=>e.map(x=>x.textContent+':'+x.getAttribute('aria-pressed')));
await p.screenshot({path:'zt.png'});
const q=await p.evaluate(()=>{const g=window.__sf;g.newCamp();const out=[];
 for(let t=0;t<12&&!g.camp.over;t++){g.endTurn();let n=0;while(g.state==='brief'&&n++<8){g.startBattle();document.querySelector('#bpause').click();let k=0;while(g.state==='play'&&k<900){if(Math.round(k*20)%40===0)for(const f of g.fleets)if(!f.side&&f.alive&&!f.rout&&!f.tr){const o=g.fleets.find(o=>o.side&&o.alive&&!o.rout&&!o.tr);if(o)f.order={type:'attack',t:o}}g.step(.05);k+=.05}out.push(g.camp.turn+':'+document.querySelector('#box h2').textContent);g.nextBattle()}}
 return {out,turn:g.camp.turn,over:g.camp.over,own:g.camp.own.join(''),zp:g.camp.zp.join('')}});
console.log(pr,JSON.stringify(q),errs);await b.close()})();
