const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').split('\n')[1]));p.on('console',m=>m.type()==='error'&&console.log(m.text()));
await p.goto('file:///home/user/claude-code-project/StarFront.html');await p.waitForTimeout(800);await b.close()})();
