const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const o=await p.evaluate(()=>{const g=window.__sf,o={};const fresh=()=>{g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=999;C.dip.truce=50;C.seen.push('truce');return C};
 let C=fresh();const F=i=>C.fl.find(f=>!f.side&&f.idx===i);
 // st dynamics: f1 deep enemy (16: not adjacent to linked? 16 adj 13,14,18,19 -> iso), f2 at 13 (adjacent to 10/12 linked), f0 capital
 C.dip.truce=0;for(const f of C.fl)if(f.side)f.loc=23;
 F(1).loc=16;F(2).loc=13;F(0).st=40;F(3).st=40;F(4).st=40;C.fl.find(f=>!f.side&&f.idx===4).loc=2;
 const cr0=C.cr;g.endTurn();
 o.st=C.fl.filter(f=>!f.side).map(f=>f.idx+'@'+f.loc+':'+f.st+(f.iso?'iso':''));o.cr=[cr0,C.cr];
 for(let i=0;i<5;i++)g.endTurn();o.st6=C.fl.filter(f=>!f.side).map(f=>f.idx+':'+f.st+'/'+f.ships);o.log=C.log.filter(l=>l.includes('물자')).slice(0,3);
 // blockade: enemy fleet sits on 칼리스(3)?? choose 6(테오) & 7(미르) to cut 10/12
 C=fresh();C.dip.truce=0;for(const f of C.fl)if(f.side)f.loc=23;const e=C.fl.filter(f=>f.side);e[1].loc=1;e[2].loc=2;C.dip.truce=50;
 for(const f of C.fl)if(!f.side)f.loc=10;const inc0=C.cr;g.endTurn();o.block={gain:C.cr-inc0,iso:C.fl.filter(f=>!f.side).map(f=>f.st+(f.iso?'iso':''))};
 // depot + lift
 C=fresh();g.act('depot:10');g.act('lift:0');o.dep=[C.dep[10],C.cr];
 // battle with low st
 C=fresh();C.dip.truce=0;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;F2=C.fl.find(f=>!f.side&&f.idx===1);F2.loc=13;F2.st=22;g.endTurn();g.startBattle();
 o.bat=g.fleets.map(f=>(f.side?'e':'p')+(f.tr?'TR':'')+' sup'+Math.round(f.sup)+' mor'+f.morale+' smax'+f.smax);
 document.querySelector('#bpause').click();let k=0;while(g.state==='play'&&k<600){g.step(.05);k+=.05}o.after=F2.st;
 return o});
console.log(JSON.stringify(o,null,1));
await p.evaluate(()=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=999;C.dep[10]=1;C.fl.find(f=>f.side&&f.idx===2).loc=6;C.fl.find(f=>!f.side&&f.idx===3).loc=8;C.fl.find(f=>!f.side&&f.idx===1).st=20;g.renderTech();});
await p.evaluate(()=>{document.querySelector('[data-act="back"]').click()});await p.click('[data-sys="10"]');await p.screenshot({path:'sup.png'});
const q=await p.evaluate(()=>{const g=window.__sf;g.newCamp();g.camp.seen=STORYALL=['pro','first','kern','trion','helga','ceres','truce','inner','crumble'];g.camp.dlgT=1e9;const out=[];
 for(let t=0;t<14&&!g.camp.over;t++){g.camp.dlgT=1e9;g.endTurn();let n=0;while(g.state==='brief'&&n++<8){g.startBattle();document.querySelector('#bpause').click();let k=0;while(g.state==='play'&&k<900){if(Math.round(k*20)%40===0)for(const f of g.fleets)if(!f.side&&f.alive&&!f.rout&&!f.tr){const o=g.fleets.find(o=>o.side&&o.alive&&!o.rout&&!o.tr);if(o)f.order={type:'attack',t:o}}g.step(.05);k+=.05}out.push(g.camp.turn+':'+document.querySelector('#box h2').textContent);g.nextBattle()}}
 return {out,turn:g.camp.turn,over:g.camp.over,own:g.camp.own.join(''),cr:g.camp.cr,est:g.camp.fl.filter(f=>f.side).map(f=>f.loc+':'+f.st).join(' '),pst:g.camp.fl.filter(f=>!f.side).map(f=>f.st).join(' ')}});
console.log(JSON.stringify(q),errs);await b.close()})();
