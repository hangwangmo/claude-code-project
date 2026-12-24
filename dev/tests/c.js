const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
// UI: select 칼리스(3), move to 트리온(6)
await p.click('[data-sys="3"]');await p.click('[data-sys="7"]');await p.click('[data-sys="7"]');
await p.screenshot({path:'smap.png'});
await p.click('[data-sys="6"]');await p.evaluate(()=>{window.__sf.newCamp()});
// passive-ish bot campaign: player masses fleets toward 6 then on; tactical: attack nearest
const r=await p.evaluate(()=>{const g=window.__sf;const out=[];
 function fight(){g.startBattle();let t=0;while(g.state==='play'&&t<900){if(Math.round(t*20)%40===0){const F=g.fleets;for(const f of F)if(f.side===0&&f.alive&&!f.rout){let b=null,bd=1e9;for(const o of F)if(o.side===1&&o.alive&&!o.rout){const d=Math.hypot(o.x-f.x,o.y-f.y);if(d<bd){bd=d;b=o}}if(b)f.order={type:'attack',t:b}}}g.step(.05);t+=.05}
  out.push(g.camp.turn+':'+document.querySelector('#box h2').textContent)}
 for(let turn=0;turn<25&&!g.camp.over;turn++){
  g.endTurn();let n=0;
  while(g.state==='brief'&&n++<10){fight();g.nextBattle()}
 }
 return {out,turn:g.camp.turn,over:g.camp.over,own:g.camp.own.join(''),fl:g.camp.fl.map(f=>(f.side?'E':'P')+f.idx+'@'+f.loc+':'+f.ships).join(' '),log:g.camp.log.slice(0,6)}});
console.log(JSON.stringify(r,null,1));
await p.screenshot({path:'smap2.png'});
await p.setViewportSize({width:400,height:800});await p.screenshot({path:'smap3.png'});
console.log(errs);await b.close()})();
