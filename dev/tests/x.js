const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const go=(sys,z,steps)=>p.evaluate(([sys,z,steps])=>{const g=window.__sf;g.newCamp();const C=g.camp;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<2)f.loc=sys;C.zt[sys]=z;g.endTurn();
 const br=document.querySelector('#box .stat').textContent.slice(-150,-0);g.startBattle();document.querySelector('#bpause').click();const m=g.mission;
 const me=g.fleets.find(f=>!f.side&&!f.tr),s0=me.ships;let mined=0;
 for(let i=0;i<steps;i++){if(i%20==0)for(const f of g.fleets)if(!f.side&&!f.tr&&f.alive){f.order=z===2&&i<400?{type:'move',x:800,y:f===me?165:450}:{type:'attack',t:g.fleets.find(x=>x.side&&x.alive&&!x.tr)||f}}if(g.state!=='play')break;g.step(.05);if(me.mined)mined++}
 return {name:m.name,ast:m.ast.length,neb:m.neb.length,mine:m.mine.length,planet:!!m.planet,depot:[m.depot.x,m.depot.own],mined,br,state:g.state,minDistPlanet:m.planet?Math.round(Math.min(...g.fleets.filter(f=>f.alive&&!f.rout).map(f=>Math.hypot(f.x-m.planet.x,f.y-m.planet.y)))):null}},[sys,z,steps]);
for(const [sys,z] of [[13,0],[13,1],[13,2],[20,1],[23,2],[23,3]]){console.log(JSON.stringify(await go(sys,z,sys===23&&z===2?300:200)));await p.waitForTimeout(150);await p.screenshot({path:`fz_${sys}_${z}.png`})}
console.log(errs);await b.close()})();
