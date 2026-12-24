const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message+' '+(e.stack||'').split('\n')[1]));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.waitForTimeout(300);
await p.click('[data-act="fac1"]');await p.click('[data-act="story"]');
// 외교 화면
await p.evaluate(()=>{window.__sf.camp.dlgT=1e9});
await p.click('[data-act="dip"]');await p.waitForTimeout(200);await p.screenshot({path:'fb_dip.png'});await p.click('[data-act="back"]');
// 저장 슬롯 1에 제국 전역 저장
await p.evaluate(()=>{window.__sf.saveAct('save:1')});
// 전투
const info=await p.evaluate(()=>{const g=window.__sf,C=g.camp;const sys=18;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;C.fl.find(f=>f.side&&f.idx===1).loc=sys;for(const f of C.fl)if(!f.side&&f.idx<2)f.loc=sys;C.zt[sys]=0;g.endTurn();return document.querySelector('#box').innerText.slice(0,260)});
console.log('브리핑:',info.replace(/\n+/g,' / '));
await p.screenshot({path:'fb_brief.png'});
await p.evaluate(()=>{const g=window.__sf;g.startBattle();document.querySelector('#bpause').click()});
for(let i=0;i<120;i++)await p.evaluate(()=>{const g=window.__sf,F=g.fleets;const u=F.filter(f=>!f.side&&!f.tr),e=F.filter(f=>f.side&&!f.tr);u.forEach((f,k)=>{f.x=640;f.y=330+k*170;f.h=0});e.forEach((f,k)=>{f.x=820;f.y=330+k*170;f.h=Math.PI});for(const f of F){f.ships=Math.max(f.ships,f.max*.8)}g.step(.05)});
await p.waitForTimeout(500);await p.screenshot({path:'fb_bat.png'});
const kinds=await p.evaluate(()=>{const g=window.__sf;return JSON.stringify(g.fleets.map(f=>[f.side,f.name,Math.round(f.ships)]))});console.log(kinds);
// 적 전멸시켜 결과 화면
await p.evaluate(()=>{const g=window.__sf;for(const f of g.fleets)if(f.side){f.ships=1;f.morale=0}for(let i=0;i<400&&g.state==='play';i++)g.step(.05)});
await p.waitForTimeout(400);await p.screenshot({path:'fb_res.png'});
console.log('state',await p.evaluate(()=>window.__sf.state),'결과:',(await p.evaluate(()=>document.querySelector('#box').innerText.slice(0,200))).replace(/\n+/g,' / '));
// 새 전역(연합) 후 슬롯 1 불러오기 → 제국으로 복귀하는지
await p.evaluate(()=>{const g=window.__sf;g.newCamp(0)});
const a=await p.evaluate(()=>[window.__sf.camp.fac,getComputedStyle(document.documentElement).getPropertyValue('--union')]);
await p.evaluate(()=>{const g=window.__sf;g.saveAct('load:1');g.saveAct('load:1')});await p.waitForTimeout(200);
const c=await p.evaluate(()=>[window.__sf.camp.fac,window.__sf.camp.turn,getComputedStyle(document.documentElement).getPropertyValue('--union'),document.getElementById('fp').textContent]);
console.log('연합 새 전역:',JSON.stringify(a),'슬롯 불러오기 후:',JSON.stringify(c));
await p.click('[data-act="save"]').catch(()=>{});await p.waitForTimeout(200);await p.screenshot({path:'fb_save.png'});
console.log(errs);await b.close()})();
