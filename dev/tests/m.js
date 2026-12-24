const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.evaluate(()=>{localStorage.setItem('sf_unlocked','3')});await p.reload();
await p.screenshot({path:'map.png'});
await p.click('.node.next');const t=await p.textContent('#box h3');console.log(t,errs);await b.close()})();
