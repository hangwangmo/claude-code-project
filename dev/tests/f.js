const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.screenshot({path:'m0.png'});
await p.evaluate(()=>{window.__sf.camp.cr=700;window.__sf.camp.fl[1].ships=7000});
await p.click('[data-act="home"]');
await p.click('[data-do="dev:0"]');await p.click('[data-do="base:3"]');await p.click('[data-do="sup:1"]');
await p.screenshot({path:'home.png'});
await p.click('[data-act="back"]');await p.click('[data-act="dip"]');
await p.click('[data-do="envoy:a"]');
const dis=await p.$eval('[data-do="envoy:b"]',e=>e.disabled);
await p.evaluate(()=>{const g=window.__sf,D=g.camp.dip;D.acted=false;D.a.rel=80;g.act('pact:a');D.acted=false;g.act('aid:a');D.acted=false;D.b.rel=80;g.act('pact:b');D.acted=false;g.act('aid:b');D.acted=false;for(const f of g.camp.fl)if(f.side)f.ships=3000;g.act('truce')});
await p.screenshot({path:'dip.png'});
const r=await p.evaluate(()=>{const g=window.__sf,c=g.camp;const o={cr:c.cr,rp:c.rp,dip:JSON.stringify(c.dip),dev0:c.dev[0],base3:c.base[3],f1:c.fl[1].ships};
 c.dip.truce=4;const before=c.fl.filter(f=>f.side).map(f=>f.loc).join();c.turn=5;g.endTurn();o.same=before===c.fl.filter(f=>f.side).map(f=>f.loc).join();o.truce=c.dip.truce;o.cr2=c.cr;o.state=g.state;
 // break truce
 c.fl[0].dest=null;c.fl.find(f=>!f.side&&f.loc===3).dest=6;g.endTurn();o.st2=g.state;o.truce2=c.dip.truce;o.rel=c.dip.a.rel;o.log=c.log[0];
 if(g.state==='brief'){g.startBattle();o.def=g.fleets.filter(f=>f.side).map(f=>f.def.toFixed(2))}
 return o});
console.log(JSON.stringify(r),dis,errs);await b.close()})();
