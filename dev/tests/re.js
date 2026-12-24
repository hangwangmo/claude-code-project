const {chromium}=require('playwright');const fs=require('fs');
(async()=>{let h=fs.readFileSync('/home/user/claude-code-project/StarFront.html','utf8');
if(!h.includes('window.__sf={'))throw 'hook';h=h.replace('window.__sf={','window.__sf={spr,era,refOf,');fs.writeFileSync('t_emp.html',h);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:900},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/t_emp.html');await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));
const info=await p.evaluate(()=>{const g=window.__sf,C=g.camp;const rows=[];let html='<div id="emp" style="position:fixed;inset:0;z-index:99999;background:#0a1020;padding:16px;font:14px sans-serif;color:#dde">';
 for(const t of [1,19,49,79]){C.turn=t;const e=g.era(1);rows.push([t,e,JSON.stringify(g.refOf(1,0))]);html+=`<div style="display:flex;align-items:center;gap:28px;margin:10px 0"><div style="width:150px">${t}턴 · ${e}세대</div>`;
  for(let i=0;i<4;i++){const c=g.spr(1,i);html+=`<img src="${c.toDataURL()}" width="${c.width*1.6}" height="${c.height*1.6}">`}html+='</div>'}
 document.body.insertAdjacentHTML('beforeend',html+'</div>');return rows});
console.log(JSON.stringify(info),errs);await p.waitForTimeout(300);await p.screenshot({path:'re.png'});await b.close()})();
