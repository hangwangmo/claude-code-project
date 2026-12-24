const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{const b=document.querySelector('[data-act="fac0"]');if(b)b.click()}).then(()=>p.click('[data-act="story"]'));await p.waitForTimeout(300);
await p.evaluate(()=>{const g=window.__sf;g.camp.dlgT=1e9});
await p.screenshot({path:'map1.png'});
const st=()=>p.evaluate(()=>[!!document.getElementById('map'),document.querySelectorAll('[data-sys]').length,document.querySelectorAll('.node.sel').length,document.querySelectorAll('.node.adj').length].join(','));
console.log(await st());
await p.click('.node[data-sys="0"]');console.log(await st());
const fl=await p.$('[data-fl]');if(fl){await fl.click();console.log('fl',await st())}
await p.screenshot({path:'map2.png',clip:{x:34,y:130,width:760,height:630}});
console.log(errs);await b.close()})();
