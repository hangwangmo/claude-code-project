const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const o=await p.evaluate(()=>{const g=window.__sf,o={};g.newCamp();let C=g.camp;
 // unopposed invasion of 발트(14): remove enemy there
 for(const f of C.fl)if(f.side)f.loc=23;C.dip.cd=0;
 const me=C.fl.find(f=>!f.side&&f.idx===1);me.loc=14;o.seq=[];
 for(let t=0;t<4;t++){g.endTurn();if(g.state!=='map'){o.seq.push('battle?'+g.state);break}o.seq.push(C.own[14]+':'+C.zp[14])}
 o.log=C.log.slice(0,4);
 // recapture: partial then leave
 g.newCamp();C=g.camp;for(const f of C.fl)if(f.side)f.loc=23;const m2=C.fl.find(f=>!f.side&&f.idx===1);m2.loc=16;g.endTurn();g.endTurn();o.afterTwo=C.zp[16];m2.loc=10;g.endTurn();o.afterLeave=C.zp[16];o.log2=C.log.slice(0,2);
 // feature off: enemy holds 2 zones of 테오(6)
 g.newCamp();C=g.camp;const cr=()=>{const b=document.querySelector('[data-act="home"]');return b?b.textContent:''};
 C.zp[6]=0;g.endTurn();const c1=C.cr;C.zp[6]=2;const pre=C.cr;g.endTurn();o.inc=[c1-60,C.cr-pre];
 // battle zones
 g.newCamp();C=g.camp;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=23;C.fl.find(f=>!f.side&&f.idx===1).loc=13;
 const bt=(z)=>{C.zp[13]=z;g.endTurn();const h=document.querySelector('#box h3').textContent;g.startBattle();const e=g.fleets.find(f=>f.side&&!f.tr);const r=h+' | def'+e.def.toFixed(2)+' mr'+e.mr.toFixed(2);return r};
 o.b0=bt(0);return o});
console.log(JSON.stringify(o,null,1));
// passive bot
const q=await p.evaluate(()=>{const g=window.__sf;g.newCamp();const out=[];
 for(let t=0;t<16&&!g.camp.over;t++){g.endTurn();let n=0;while(g.state==='brief'&&n++<8){g.startBattle();document.querySelector('#bpause').click();let k=0;while(g.state==='play'&&k<900){if(Math.round(k*20)%40===0)for(const f of g.fleets)if(!f.side&&f.alive&&!f.rout&&!f.tr){const o=g.fleets.find(o=>o.side&&o.alive&&!o.rout&&!o.tr);if(o)f.order={type:'attack',t:o}}g.step(.05);k+=.05}out.push(g.camp.turn+':'+document.querySelector('#box h2').textContent);g.nextBattle()}}
 return {out,turn:g.camp.turn,over:g.camp.over,own:g.camp.own.join(''),zp:g.camp.zp.join('')}});
console.log(JSON.stringify(q));
await p.reload();await p.click('[data-sys="6"]');await p.screenshot({path:'zone.png'});
console.log(errs);await b.close()})();
