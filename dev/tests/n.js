const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const run=(mode)=>p.evaluate((mode)=>{const g=window.__sf,c=g.newCamp()||g.camp;const C=g.camp;
 // force battle at 헬가(13): move 3 fleets
 for(const f of C.fl)if(!f.side&&f.idx<3)f.dest=null,f.loc=13;
 C.turn=1;g.endTurn();if(g.state!=='brief')return 'nobrief '+g.state;g.startBattle();
 const F=()=>g.fleets,o={n:F().length,tr:F().filter(f=>f.tr).map(f=>f.name+':'+f.ships)};
 document.querySelector('#bpause').click();
 let k=0,minSup=100,fedSeen=0,etrDead=null,log=[];
 while(g.state==='play'&&k<600){
  if(Math.round(k*20)%20===0){const et=F().find(f=>f.tr&&f.side&&f.alive);
   for(const f of F())if(!f.side&&f.alive&&!f.rout&&!f.tr){const t=mode==='raid'&&f.idx===0&&et?et:F().find(x=>x.side&&x.alive&&!x.rout&&!x.tr);if(t)f.order={type:'attack',t}}
   if(mode==='stay'){const m=F().find(f=>f.tr&&!f.side);if(m){m.auto=false;m.order=null}}
   if(!et&&etrDead===null)etrDead=Math.round(k);
   log.length<8&&k%60<1&&log.push(Math.round(k)+':'+F().filter(f=>!f.tr).map(f=>(f.side?'e':'p')+Math.round(f.sup)+(f.fed?'f':'')).join(','))}
  g.step(.05);k+=.05;for(const f of F())if(!f.side&&!f.tr&&f.alive){minSup=Math.min(minSup,f.sup);if(f.fed)fedSeen++}}
 o.t=Math.round(k);o.minSup=Math.round(minSup);o.fed=fedSeen>0;o.etrDead=etrDead;o.res=document.querySelector('#box h2')?.textContent;o.cr=C.cr;o.log=log;o.notes=[...document.querySelectorAll('#box table td')].map(x=>x.textContent).join('|').slice(0,300);return o},mode);
console.log(JSON.stringify(await run('follow')));
console.log(JSON.stringify(await run('stay')));
console.log(JSON.stringify(await run('raid')));
// visual
await p.evaluate(()=>{const g=window.__sf;g.newCamp();for(const f of g.camp.fl)if(!f.side&&f.idx<3)f.loc=13;g.endTurn();g.startBattle();document.querySelector('#bpause').click();for(let i=0;i<700;i++){if(i%20==0)for(const f of g.fleets)if(!f.side&&!f.tr&&f.alive){const t=g.fleets.find(x=>x.side&&x.alive&&!x.tr);if(t)f.order={type:'attack',t}}g.step(.05)}});
await p.waitForTimeout(300);await p.screenshot({path:'conv.png'});
console.log(errs);await b.close()})();
