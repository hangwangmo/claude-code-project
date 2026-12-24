const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:820}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
const run=async sk=>{await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(250);return p.evaluate(sk=>{const g=window.__sf;g.newCamp();const C=g.camp;C.seen=['pro'];C.dlgT=1e9;
  const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<1){f.loc=sys;f.lv=10;f.sk=[]}C.tech=sk.slice();C.zt[sys]=0;g.endTurn();g.startBattle();document.querySelector('#bpause').click();
  const F=g.fleets,u=F.find(f=>!f.side&&!f.tr),e=F.find(f=>f.side&&!f.tr),o={fb:u.fb,mr:u.mr,eform:e.form};
  const rst=()=>{for(const f of F){f.sup=100;f.ships=f.max;f.fxv=f.fxg=f.fxb=0;f.rout=false;f.order=null;f.reform=0;f.formCd=99;if(f.tr){f.x=f.side?1550:50;f.y=60}}u.form=e.form='line'};
  // 적이 바라보는 방향만 바꿔 정면/측면/후방에서 아군이 준 피해
  const dmg=eh=>{let d=0;for(let i=0;i<60;i++){rst();for(const f of F)f.morale=100;u.x=700;u.y=800;u.h=0;e.x=900;e.y=800;e.h=eh;const d0=u.dealt;g.step(.05);d+=u.dealt-d0}return d};
  o.front=dmg(Math.PI);o.side=dmg(Math.PI/2);o.rear=dmg(0);
  // 적 사격을 받는 동안 아군 사기 저하(정면/후방 피격)
  const ml=uh=>{let m=0;for(let i=0;i<60;i++){rst();e.morale=100;u.morale=100;u.x=700;u.y=800;u.h=uh;e.x=900;e.y=800;e.h=Math.PI;g.step(.05);m+=100-u.morale}return m};
  o.mFront=ml(0);o.mRear=ml(Math.PI);
  // 연속 교전에서 60초 뒤 남은 사기(초기화 없이, 위치만 고정)
  for(const f of F){f.morale=100;f.ships=f.max;f.sup=100}let t=0;for(let i=0;i<400&&g.state==='play';i++){for(const f of F){f.order=null;f.fxv=f.fxg=f.fxb=0;f.sup=100;f.rout=false;if(f.tr){f.x=f.side?1550:50;f.y=60}}u.x=700;u.y=800;u.h=0;e.x=900;e.y=800;e.h=Math.PI;g.step(.05);t+=.05;if(Math.abs(t-10)<.02)o.m10=u.morale;if(Math.abs(t-20)<.02)o.m20=u.morale}
  return o},sk)};
const B=await run([]),A=await run(['w3']);const f=(x,y)=>(x/y).toFixed(4);
console.log('fb',B.fb,A.fb,'정면',f(A.front,B.front),'측면',f(A.side,B.side),'후방',f(A.rear,B.rear));
console.log(errs);await b.close()})();
