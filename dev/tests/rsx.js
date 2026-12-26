// 자원 체계 점검: 수입·채굴·연구·보충·점령·거래·구버전 저장 호환
const {chromium}=require('playwright'),fs=require('fs');
const SRC='/home/user/claude-code-project/StarFront.html',T='/home/user/claude-code-project/dev/tests/t_rs.html';
fs.writeFileSync(T,fs.readFileSync(SRC,'utf8').replace('window.__sf={','window.__sf={resInc,eRep,linked,SYS,TECH,upkeep,crInc,get camp(){return camp},'));
(async()=>{const b=await chromium.launch();
for(const fac of[0,1]){const p=await b.newPage({viewport:{width:1400,height:900}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+T);await p.waitForTimeout(600);await p.click(`[data-act="fac${fac}"]`);await p.waitForTimeout(300);
for(let i=0;i<3;i++){const s=await p.$('[data-act="story"]');if(s){await s.click();await p.waitForTimeout(200)}}
const out=await p.evaluate(()=>{const g=window.__sf,c=g.camp,o={};
 o.dep=g.SYS.map((s,i)=>s.res?i+s.res.k+s.res.r+'/own'+c.own[i]+'/lv'+c.mine[i]:null).filter(Boolean).join(' ');
 o.start=[c.cr,c.mt,c.cy,g.resInc('m'),g.resInc('c'),g.eRep()];
 const cr0=c.cr;g.act('mine:6');o.mine6=[c.mine[6],cr0-c.cr,g.resInc('m')];
 c.cr=500;g.act('mine:10');g.act('mine:10');o.mine10=[c.mine[10],g.resInc('c')];
 // 연구: 결정 부족이면 막힘
 const t=g.TECH.find(x=>x.g===1&&!(x.r||[]).length);c.rp=999;c.cy=5;g.buy(t.k);o.techNoCy=c.tech.length;c.cy=20;g.buy(t.k);o.techOk=[c.tech.length,c.cy];
 // 턴 수입
 const m0=c.mt,y0=c.cy,im=g.resInc('m'),ic=g.resInc('c');g.endTurn();o.turn=[c.turn,c.mt-m0,im,c.cy-y0,ic];
 // 보충: 금속 충분 / 부족
 const f=c.fl.find(x=>!x.side&&x.loc===0);f.ships=f.full-4000;c.mt=100;let s0=f.ships,mm=c.mt,inc=g.resInc('m');g.endTurn();o.repOk=[f.ships-s0,+(mm+inc-c.mt).toFixed(1)];
 f.ships=f.full-4000;c.mt=0;s0=f.ships;g.endTurn();o.repShort=[f.ships-s0,c.mt,c.log.find(l=>l.includes('금속 부족'))];
 // 거래
 c.cr=200;c.mt=50;c.cy=50;g.act('mkt:bm');g.act('mkt:bc');o.buy=[c.cr,c.mt,c.cy];g.act('mkt:sm');g.act('mkt:sc');o.sell=[c.cr,c.mt,c.cy];
 // 비용
 c.fl.splice(c.fl.findIndex(x=>!x.side&&x.loc!==0),1);c.cr=1000;c.mt=5;g.act('newfl');o.newflNoMetal=c.fl.filter(x=>!x.side).length;c.mt=100;g.act('newfl');o.newfl=[c.fl.filter(x=>!x.side).length,c.mt,c.cr];
 g.act('ref:0:0');o.ref=[c.ref[0][0],c.mt,c.cr];
 // 점령: 적 금속 성계(11) → 적 보충률, 채굴 접수
 o.e0=g.eRep();c.own[11]=0;o.e1=[g.eRep(),c.mine[11]];c.own[17]=0;c.own[20]=0;o.e3=g.eRep();c.own[11]=1;c.own[17]=1;c.own[20]=1;c.own[12]=1;o.e4=g.eRep();c.own[12]=0;
 // 시설 지역 점령 시 채굴 중단
 const a=g.resInc('m');c.zp[6]=3;o.zone=[a,g.resInc('m')];c.zp[6]=0;
 return o});
console.log(fac?'제국':'연합',JSON.stringify(out,null,1));
await p.evaluate(()=>{const g=window.__sf;g.renderTech()});await p.screenshot({path:`rs_tech${fac}.png`});
await p.click('[data-act="back"]');await p.waitForTimeout(200);for(let i=0;i<6;i++){const s=await p.$('[data-act="story"]');if(s){await s.click();await p.waitForTimeout(200)}}await p.click('[data-sys="10"]');await p.waitForTimeout(200);await p.screenshot({path:`rs_map${fac}.png`});
await p.click('[data-act="home"]');await p.waitForTimeout(300);await p.screenshot({path:`rs_home${fac}.png`,fullPage:false});
const el=await p.$('.resc');await el.scrollIntoViewIfNeeded();await p.waitForTimeout(200);await p.screenshot({path:`rs_res${fac}.png`});
// 구버전 저장 호환
const comp=await p.evaluate(()=>{const g=window.__sf,c=JSON.parse(JSON.stringify(g.camp));delete c.mt;delete c.cy;delete c.mine;localStorage.setItem('sf_slot1',JSON.stringify({camp:c,t:Date.now()}));g.saveAct('load:1');g.saveAct('load:1');const d=g.camp;return[d.mt,d.cy,d.mine.join('')]}).catch(e=>'compat '+e.message);
console.log('old save',JSON.stringify(comp));await p.close()}
await b.close()})();
