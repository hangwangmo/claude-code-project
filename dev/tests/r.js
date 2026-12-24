const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{window.__sf.newCamp();const C=window.__sf.camp;C.seen=['pro','d_eve','d_duo','d_helga','d_emp1'];C.dlgT=99;for(const f of C.fl)if(!f.side&&f.idx<3)f.loc=0;});
await p.evaluate(()=>window.__sf.renderAdm());
const o={};o.btn=await p.$$eval('[data-tr]',e=>e.map(x=>x.textContent));
o.rel0=await p.$$eval('.tc',e=>e[0].textContent.match(/관계:.*?장비/)[0]);
await p.click('[data-tr="0"]');o.rel1=await p.$$eval('.tc',e=>e[0].textContent.match(/관계:.*?장비/)[0]);o.dis=await p.$eval('[data-tr]',e=>e.disabled);
await p.screenshot({path:'rel.png'});
o.b=await p.evaluate(()=>{const g=window.__sf,C=g.camp;C.rel['0-2']=80;C.rel['0-1']=10;C.dip.truce=0;for(const f of C.fl)if(f.side&&f.role==='strike')f.loc=22;for(const f of C.fl)if(!f.side&&f.idx<3)f.loc=13;g.endTurn();const br=[...document.querySelectorAll('#box table')][0].textContent;g.startBattle();const r={br:br.slice(0,400),f:g.fleets.filter(f=>!f.side&&!f.tr).map(f=>f.adm+' mr'+f.mr.toFixed(2)+' atk'+f.atk.toFixed(2))};
 document.querySelector('#bpause').click();let k=0;while(g.state==='play'&&k<900){if(Math.round(k*20)%40===0)for(const f of g.fleets)if(!f.side&&f.alive&&!f.rout&&!f.tr){const o=g.fleets.find(o=>o.side&&o.alive&&!o.rout&&!o.tr);if(o)f.order={type:'attack',t:o}}g.step(.05);k+=.05}
 r.res=document.querySelector('#box h2').textContent;r.rel=JSON.stringify(C.rel);r.log=C.log.slice(0,4);return r});
console.log(JSON.stringify(o,null,1),errs);await b.close()})();
