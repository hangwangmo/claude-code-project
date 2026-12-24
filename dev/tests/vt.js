const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:820}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const run=async tech=>{await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(250);return p.evaluate(tech=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;C.tech=tech.slice();C.cr=500;
  const o={};
  // 전략 수치: 내정 화면에서 읽기
  document.querySelector('[data-act="story"]')?.click();g.act;document.querySelector('[data-act="home"]').click();
  o.upkeep=document.querySelector('.ledger div:nth-child(3) b').textContent;
  o.srate=[...document.querySelectorAll('.sysc')].slice(0,4).map(e=>e.querySelectorAll('.ln .v')[2].textContent).join(' | ');
  document.querySelector('[data-act="back"]').click();
  g.renderTech();o.research=document.querySelector('.ledger div:nth-child(2) b').textContent;document.querySelector('[data-act="back"]').click();
  // 전투 수치
  const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<1)f.loc=sys;C.zt[sys]=0;g.endTurn();g.startBattle();document.querySelector('#bpause').click();
  const F=g.fleets,u=F.find(f=>!f.side&&!f.tr),e=F.find(f=>f.side&&!f.tr);
  o.u={atk:u.atk,def:u.def,mob:u.mob,rm:u.rm,mr:u.mr};o.e={rm:e.rm,atk:e.atk};
  g.useOrd(u,'v');g.useOrd(u,'b');g.useOrd(u,'g');u.cmd=true;g.useOrd(u,'r');o.cd=[u.cdv,u.cdb,u.cdg,u.cdr];u.fxv=u.fxb=u.fxg=0;
  // 진형 변경 중 화력: 위치 고정, 매 스텝 상태 초기화 후 누적 피해 측정
  const meas=ref=>{let d=0;for(let i=0;i<60;i++){for(const f of F){f.morale=100;f.sup=100;f.ships=f.max;f.fxv=f.fxg=f.fxb=0;f.rout=false;f.order=null}u.x=700;u.y=450;u.h=0;e.x=900;e.y=450;e.h=Math.PI;u.reform=ref;e.reform=0;const d0=u.dealt;g.step(.05);d+=u.dealt-d0}return d};
  const base=meas(0),rf=meas(5);o.reform=(rf/base).toFixed(3);o.dmg=base.toFixed(1);
  {let d=0;for(let i=0;i<60;i++){for(const f of F){f.morale=100;f.sup=100;f.ships=f.max;f.fxv=f.fxg=f.fxb=0;f.rout=false;f.order=null;f.reform=0}u.x=700;u.y=450;u.h=0;e.x=900;e.y=450;e.h=Math.PI;const d0=e.dealt;g.step(.05);d+=e.dealt-d0}o.taken=d}
  {for(const f of F){f.morale=100;f.ships=f.max}let m=0;for(let i=0;i<60;i++){for(const f of F){f.sup=100;f.ships=f.max;f.rout=false;f.order=null;f.reform=0;f.fxv=f.fxg=f.fxb=0}u.x=700;u.y=450;u.h=0;e.x=900;e.y=450;e.h=Math.PI;const m0=u.morale;g.step(.05);m+=Math.max(0,m0-u.morale);u.morale=100}o.mloss=m}
  {for(const f of F)if(f!==u){f.x=1500;f.y=850}u.x=200;u.y=200;u.h=0;u.morale=100;u.reform=0;u.order={type:'move',x:1400,y:200};const x0=u.x;for(let i=0;i<60;i++){e.x=1500;e.y=850;u.fxb=0;g.step(.05)}o.dist=u.x-x0}
  return o},tech)};
const B=await run([]);console.log('기준',JSON.stringify(B));
const pct=(a,b)=>(a/b).toFixed(4);
for(const k of['w4','d4','m4','m5','m6','l1','l3','e1','e2','e3']){const R=await run([k]);const out={};
  for(const x of['atk','def','mob','rm','mr'])if(R.u[x]!==B.u[x])out['아군 '+x]=pct(R.u[x],B.u[x]);
  if(R.e.rm!==B.e.rm)out['적 rm']=pct(R.e.rm,B.e.rm);if(R.e.atk!==B.e.atk)out['적 atk']=pct(R.e.atk,B.e.atk);
  if(R.cd.join()!==B.cd.join())out.cd=R.cd.join('/')+' (기준 '+B.cd.join('/')+')';
  if(R.reform!==B.reform)out.reform=R.reform+' (기준 '+B.reform+')';
  if(R.upkeep!==B.upkeep)out.upkeep=R.upkeep+' (기준 '+B.upkeep+')';
  if(R.srate!==B.srate)out.srate=R.srate+' (기준 '+B.srate+')';
  if(R.research!==B.research)out.research=R.research+' (기준 '+B.research+')';
  if(Math.abs(R.dmg/B.dmg-1)>.005)out['실제 피해']=pct(R.dmg,B.dmg);
  for(const[x,n]of[['taken','실제 받은 피해'],['mloss','실제 사기 저하'],['dist','실제 이동 거리']])if(Math.abs(R[x]/B[x]-1)>.005)out[n]=pct(R[x],B[x]);
  console.log(k,JSON.stringify(out))}
console.log(errs);await b.close()})();
