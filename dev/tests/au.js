const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const p=await b.newPage({viewport:{width:1300,height:820}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{const oc=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...a){if(d instanceof AudioDestinationNode&&!window.__an){const an=this.context.createAnalyser();an.fftSize=2048;window.__an=an;oc.call(this,an)}return oc.call(this,d,...a)}});
await p.goto('file:///home/user/claude-code-project/StarFront.html');
await p.click('[data-act="story"]');await p.waitForTimeout(300);
await p.evaluate(()=>{document.getElementById('vmus').value=0;document.getElementById('vmus').oninput()});
await p.waitForTimeout(700);
for(const n of ['click','order','beam','msl','shd','hit','boom','rout','good','win','lose']){
  const r=await p.evaluate(n=>new Promise(res=>{const g=window.__sf,an=window.__an,buf=new Float32Array(2048);let pk=0,sq=0,c=0;const t0=performance.now();g.sfx(n,300);
    const f=()=>{an.getFloatTimeDomainData(buf);for(const v of buf){pk=Math.max(pk,Math.abs(v));sq+=v*v;c++}if(performance.now()-t0<(n==='boom'?3500:1200))setTimeout(f,15);else res([g.ac.state,pk.toFixed(3),Math.sqrt(sq/c).toFixed(4)])};f()}),n);
  console.log(n,r.join(' '));await p.waitForTimeout(n==='boom'||n==='win'||n==='lose'?2500:600)}
console.log(errs);await b.close()})();
