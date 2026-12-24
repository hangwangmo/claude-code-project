const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:820},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{window.__sf.newCamp()});await p.reload();
const o=[];const h=()=>p.$eval('#box',e=>(e.querySelector('h2,h3')||{}).textContent);
const drain=async()=>{let k=0;while(await p.$('[data-act="story"]')&&k++<9){o.push(await h());await p.click('[data-act="story"]')}};
await drain();
await p.evaluate(()=>{const C=window.__sf.camp;C.dip.truce=30;C.seen.push('truce')});
for(let t=0;t<6;t++){
  if(t===1)await p.evaluate(()=>{const C=window.__sf.camp;C.dead=['노아 벨린'];C.fl.find(f=>!f.side&&f.a===0).rank=3;C.fl.push(Object.assign({},C.fl.find(f=>!f.side&&f.a===3),{idx:5,a:5}))});
  if(t===2){await p.click('[data-act="end"]');if(await p.$('[data-act="story"]')){await (await p.$('#box')).screenshot({path:'dlg.png'})}await drain();continue}
  await p.click('[data-act="end"]');await drain()}
const xp=await p.evaluate(()=>window.__sf.camp.fl.filter(f=>!f.side).map(f=>f.a+':'+f.xp).join(' '));
await p.click('[data-act="lore"]');o.push('lore dl:'+(await p.$$('.dl')).length);
console.log(o,xp,errs);await b.close()})();
