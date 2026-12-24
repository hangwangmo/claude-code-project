const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
// 1) UI 규칙
await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));await p.waitForTimeout(200);
const o=await p.evaluate(()=>{const g=window.__sf,C=g.camp,o={};C.dlgT=1e9;const f=C.fl[0];g.renderAdm();
  const en=()=>[...document.querySelectorAll(`[data-sk^="${f.idx}:"]:not([disabled])`)].map(b=>b.dataset.sk.split(':')[1]).join();
  o.lv1=en();f.lv=2;g.renderAdm();o.lv2=en();document.querySelector(`[data-sk="${f.idx}:a1"]`).click();o.afterA1=en()+' sk='+f.sk;
  f.lv=4;g.renderAdm();o.lv4=en();document.querySelector(`[data-sk="${f.idx}:a2"]`).click();document.querySelector(`[data-sk="${f.idx}:d1"]`).click();o.lv4b=en()+' sk='+f.sk;
  f.lv=7;g.renderAdm();o.lv7=en();document.querySelector(`[data-sk="${f.idx}:a3"]`).click();o.lv7b=en()+' sk='+f.sk;C.fl[1].lv=6;g.renderAdm();return o});
console.log(JSON.stringify(o,null,1));
await p.screenshot({path:'sk1.png'});
// 2) 전투 효과
const run=async sk=>{await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(250);return p.evaluate(sk=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;
  const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<1){f.loc=sys;f.lv=10;f.sk=sk.slice();f.st=60}C.zt[sys]=0;g.endTurn();g.startBattle();document.querySelector('#bpause').click();
  const F=g.fleets,u=F.find(f=>!f.side&&!f.tr),e=F.find(f=>f.side&&!f.tr),o={atk:u.atk,def:u.def,mob:u.mob,fb:u.fb,mr:u.mr,sup:u.sup,smax:u.smax};
  g.useOrd(u,'v');g.useOrd(u,'b');g.useOrd(u,'g');o.cd=[u.cdv,u.cdb,u.cdg].join('/');
  const meas=(who,set)=>{let d=0;for(let i=0;i<60;i++){for(const f of F){f.morale=100;f.sup=100;f.ships=f.max;f.fxv=f.fxg=f.fxb=0;f.rout=false;f.order=null;f.reform=0}set();u.x=700;u.y=800;u.h=0;e.x=900;e.y=800;e.h=Math.PI;const d0=who.dealt;g.step(.05);d+=who.dealt-d0}return d};
  o.dQ=meas(u,()=>{u.fxv=5})/meas(u,()=>{});o.tE=meas(e,()=>{u.fxg=5})/meas(e,()=>{});return o},sk)};
const B=await run([]);console.log('기준',JSON.stringify(B));
for(const k of['a1','a2','a3','d1','d2','d3','c1','c2','c3']){const R=await run([k]),out={};for(const x of Object.keys(B)){if(typeof B[x]==='number'){if(Math.abs(R[x]-B[x])>1e-6)out[x]=(x==='sup'||x==='smax'||x==='dQ'||x==='tE')?B[x].toFixed(3)+' → '+R[x].toFixed(3):(R[x]/B[x]).toFixed(4)}else if(R[x]!==B[x])out[x]=B[x]+' → '+R[x]}console.log(k,JSON.stringify(out))}
console.log(errs);await b.close()})();
