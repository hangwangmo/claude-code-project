const {chromium}=require('playwright');const fs=require('fs');
(async()=>{let h=fs.readFileSync('/home/user/claude-code-project/StarFront.html','utf8');
if(!h.includes('window.__sf={'))throw 'hook';h=h.replace('window.__sf={','window.__sf={FTR,');fs.writeFileSync('t_ft.html',h);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:820}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/t_ft.html');
const run=async(fac,neutral,tech)=>{await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(250);return p.evaluate(([fac,neutral,tech])=>{const g=window.__sf;
  document.querySelector('[data-act="fac'+fac+'"]').click();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;C.tech=tech.slice();C.cr=500;
  if(neutral)Object.assign(g.FTR[fac],{m:{},fall:.3,sd:1,ms:1,cm:[{},{},{},{}]});
  const o={};
  document.querySelector('[data-act="story"]')?.click();document.querySelector('[data-act="home"]').click();
  o.upkeep=document.querySelector('.ledger div:nth-child(3) b').textContent;o.led=[...document.querySelectorAll('.ledger div')].slice(0,4).map(e=>e.textContent).join(' | ');
  document.querySelector('[data-act="back"]').click();
  const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<1)f.loc=sys;C.zt[sys]=0;g.endTurn();g.startBattle();document.querySelector('#bpause').click();
  const F=g.fleets,u=F.find(f=>!f.side&&!f.tr),e=F.find(f=>f.side&&!f.tr);
  o.u={atk:u.atk,def:u.def,mob:u.mob,rm:u.rm,mr:u.mr,fb:u.fb};
  const meas=(d,side)=>{let dm=0,ml=0,su=0;for(let i=0;i<60;i++){for(const f of F){f.morale=100;f.sup=100;f.ships=f.max;f.fxv=f.fxg=f.fxb=0;f.rout=false;f.order=null;f.reform=0;if(f!==u&&f!==e){f.x=1500;f.y=880}}
    u.x=600;u.y=300;u.h=0;e.x=600+d;e.y=300;e.h=Math.PI;if(side){e.h=Math.PI/2}const d0=u.dealt;g.step(.05);dm+=u.dealt-d0;ml+=100-e.morale;su+=100-u.sup}return{dm,ml,su}};
  o.near=meas(90);o.far=meas(190);o.flank=meas(90,1);
  return o},[fac,neutral,tech])};
const R=(a,b)=>(a/b).toFixed(4);
for(const fac of[0,1]){const T=await run(fac,0,[]),N=await run(fac,1,[]);
  console.log(fac?'제국':'연합','특성/중립 — atk',R(T.u.atk,N.u.atk),'def',R(T.u.def,N.u.def),'mob',R(T.u.mob,N.u.mob),'rm',R(T.u.rm,N.u.rm),'| 근거리 피해',R(T.near.dm,N.near.dm),'원거리 피해',R(T.far.dm,N.far.dm),'| 사기타격/피해',R(T.near.ml/T.near.dm,N.near.ml/N.near.dm),'| 물자 소모',R(T.near.su,N.near.su));
  for(const k of(fac?['i1','i2','i3','i4']:['u1','u2','u3','u4'])){const X=await run(fac,0,[k]);const o={};for(const x of['atk','def','mob','rm','mr','fb'])if(X.u[x]!==T.u[x])o[x]=R(X.u[x],T.u[x]);
    if(X.led!==T.led)o.ledger=X.led+' (기준 '+T.led+')';if(Math.abs(X.near.dm/T.near.dm-1)>.003)o['정면 피해']=R(X.near.dm,T.near.dm);if(Math.abs(X.flank.dm/T.flank.dm-1)>.003)o['측면 피해']=R(X.flank.dm,T.flank.dm);console.log(' ',k,JSON.stringify(o))}}
console.log(errs);await b.close()})();
