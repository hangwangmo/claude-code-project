const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.screenshot({path:process.argv[2]+'/menu.png'});
for(let m=0;m<5;m++){
 // passive player, and simple "all attack nearest" player
 for(const mode of ['idle','attack']){
 const r=await p.evaluate(([m,mode])=>{const g=window.__sf;g.startMission(m);let t=0;
  while(g.state==='play'&&t<900){ if(mode==='attack'&&Math.round(t*20)%40===0){const F=g.fleets;for(const f of F)if(f.side===0&&f.alive&&!f.rout){let b=null,bd=1e9;for(const o of F)if(o.side===1&&o.alive&&!o.rout){const d=Math.hypot(o.x-f.x,o.y-f.y);if(d<bd){bd=d;b=o}}if(b)f.order={type:'attack',t:b}}}
   g.step(.05);t+=.05}
  return {m,mode,t:Math.round(t),state:g.state,res:document.querySelector('#box h2')?.textContent,fl:g.fleets.map(f=>(f.side?'E':'P')+Math.round(f.ships)+(f.rout?'r':'')+(f.alive?'':'x')).join(' ')}},[m,mode]);
 console.log(JSON.stringify(r));}}
await p.evaluate(()=>{window.__sf.startMission(1)});
await p.mouse.click(200,300);await p.waitForTimeout(300);
await p.keyboard.press('a');await p.keyboard.press('1');await p.mouse.click(800,330);
await p.keyboard.press('f');await p.keyboard.press('f');await p.waitForTimeout(9000);
await p.screenshot({path:process.argv[2]+'/play.png'});
console.log('errs',errs);await b.close()})();
