const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const o=await p.evaluate(()=>{const g=window.__sf;g.newCamp();const C=g.camp,o={};
 o.hud=document.querySelector('.row').textContent.slice(0,60);
 o.q0=document.querySelectorAll('.node em.q').length;
 C.fl.find(f=>!f.side&&f.idx===3).loc=1;const x0=C.fl.find(f=>!f.side&&f.idx===3).xp;const cr0=C.cr,rp0=C.rp;
 g.endTurn();o.state=g.state;o.xp=C.fl.find(f=>!f.side&&f.idx===3).xp-x0;o.dcr=C.cr-cr0;o.drp=C.rp-rp0;
 // battle at 케른(11, grav, empire) and 발트
 const base=(sys)=>{g.newCamp();const C=g.camp;C.fl.find(f=>!f.side&&f.idx===1).loc=sys;g.endTurn();if(g.state!=='brief')return g.state;const br=document.querySelector('#box .stat').textContent;g.startBattle();return {br:br.slice(-70),f:g.fleets.filter(f=>!f.tr).map(f=>(f.side?'e':'p')+' mob'+f.mob.toFixed(2)+' rm'+f.rm.toFixed(2)+' atk'+f.atk.toFixed(2)+' def'+f.def.toFixed(2)+' mr'+f.mr.toFixed(2)+' sdr'+(f.sdr||1))}};
 o.kern=base(11);o.helga=base(13);return o});
console.log(JSON.stringify(o,null,1));
await p.evaluate(()=>{const g=window.__sf;g.newCamp();location.hash=''});await p.reload();
await p.click('[data-sys="4"]');await p.screenshot({path:'feat.png'});
console.log(errs);await b.close()})();
