const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:820}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const run=async tech=>{await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(250);return p.evaluate(tech=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;
  const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<1)f.loc=sys;C.zt[sys]=0;g.endTurn();C.turn=tech;g.startBattle();document.querySelector('#bpause').click();
  const F=g.fleets,u=F.find(f=>!f.side&&!f.tr),e=F.find(f=>f.side&&!f.tr);
  const fires=(sh,tg,d,form)=>{const d0=sh.dealt;for(let i=0;i<40;i++){for(const f of F){f.morale=100;f.sup=100;f.ships=f.max;f.fxv=f.fxg=f.fxb=0;f.rout=false;f.order=null;f.reform=0;f.formCd=99;if(f.tr){f.x=f.side?1550:50;f.y=60}}
      u.form=e.form=form;u.x=800-d/2;u.y=800;u.h=0;e.x=800+d/2;e.y=800;e.h=Math.PI;g.step(.05)}return sh.dealt>d0};
  const maxR=(sh,tg,form)=>{let lo=50,hi=1200;if(!fires(sh,tg,lo,form))return -1;while(hi-lo>.5){const m=(lo+hi)/2;fires(sh,tg,m,form)?lo=m:hi=m}return +lo.toFixed(1)};
  const o={erm:e.rm,urm:u.rm};o.n=Math.floor((C.turn-1)/5);for(const fm of['line','spindle','crane','sphere']){o['적 '+fm]=maxR(e,u,fm);o['아군 '+fm]=maxR(u,e,fm)}return o},tech)};
const B=await run(70),R=await run(71);
console.log('기준',JSON.stringify(B));console.log('71턴',JSON.stringify(R));
for(const k of Object.keys(B))console.log(k,(R[k]/B[k]).toFixed(4));
console.log(errs);await b.close()})();
