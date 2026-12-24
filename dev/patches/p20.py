import re
p='starfront.html';s=open(p).read()
a=s.index("function renderTech(){");e=s.index("const pips=(n,m)=>")
old=s[a:e]
assert old.rstrip().endswith("show(h,true);\n}"),old[-200:]
m=re.search(r"(<p class=\"dim\"><b>능력치</b>.*?</p>)`;",old,re.S);assert m
s=s[:a]+open('ta.jsfrag').read().replace("__NOTE__",m.group(1))+s[e:]
css=r"""
.gov .br{display:flex;flex-direction:column;gap:0;min-width:0}
.gov .brh{display:flex;align-items:center;gap:8px;padding:6px 10px;margin-bottom:8px;color:var(--bc);background:linear-gradient(90deg,color-mix(in srgb,var(--bc) 16%,transparent),transparent);box-shadow:inset 3px 0 0 var(--bc)}
.gov .brh .eyebrow{color:var(--bc)!important;flex:1;font-size:13px!important}
.gov .br .lk{display:block;height:22px;font-size:0;position:relative}
.gov .br .lk::before{content:"";position:absolute;left:50%;top:0;bottom:0;width:2px;margin-left:-1px;background:repeating-linear-gradient(180deg,#3a4a6c 0 3px,transparent 3px 6px)}
.gov .br .lk.on::before{background:var(--bc);box-shadow:0 0 8px var(--bc)}
.gov .br.cap{align-items:center}.gov .br.cap .tc{width:min(100%,420px);box-sizing:border-box}
.led{flex:none;width:10px;height:10px;border-radius:50%;background:#2a3348;box-shadow:inset 0 0 0 1px #000,0 0 0 2px #05080f}
.tk.done .led{background:var(--ok);box-shadow:0 0 8px var(--ok),0 0 0 2px #05080f}
.tk.open .led{background:var(--union);box-shadow:0 0 8px var(--union),0 0 0 2px #05080f;animation:ledp 1.6s ease-in-out infinite}
@keyframes ledp{50%{opacity:.35}}
@media (prefers-reduced-motion:reduce){.tk.open .led{animation:none}}
.gov .tk.done{box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ok) 55%,#26334f),inset 0 0 22px rgba(127,214,160,.08),0 2px 5px rgba(0,0,0,.55)}
.gov .tk.lock{opacity:.6}
.gov .tk .ln{grid-template-columns:58px 1fr auto}
.gov .tc button.primary{background:linear-gradient(180deg,#bfe2ff,#5aa9f0 60%,#3d86cc);color:#04101f;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 0 10px rgba(114,185,255,.5)}
.gov .tc button.primary:hover:not(:disabled){background:linear-gradient(180deg,#d6edff,#6fb6f5 60%,#4a93d8)}
.gov.per .tree{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.pfile{padding-top:22px!important}
.fno{position:absolute;right:10px;top:6px;font:10px ui-monospace,"SF Mono",Menlo,monospace!important;letter-spacing:.1em;color:#6f80a0!important}
.pfile .face{box-shadow:0 0 0 1px #05080f,0 0 0 2px #53688f,0 3px 8px rgba(0,0,0,.6)}
.ins{color:#f3c860!important;font-size:13px!important;letter-spacing:2px;text-shadow:0 0 6px rgba(243,200,96,.6)}
.ins i{font-style:normal;color:#2c374f;text-shadow:none}
.gov .bar.g i{background:linear-gradient(180deg,#ffe29a,#c9952a)}
.gov .bar u{position:absolute;left:60%;top:0;bottom:0;width:1px;background:#fff;opacity:.8;z-index:1}
.gov .pfile .ln{grid-template-columns:34px 70px 1fr}
.sgs{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;padding:8px;background:rgba(0,0,0,.28);box-shadow:inset 0 0 0 1px #26334f}
.gov .pfile .ln.sg{grid-template-columns:28px 1fr 26px 26px;gap:6px}
.sg .v{font:600 13px ui-monospace,"SF Mono",Menlo,monospace;text-align:right}
.gov .tc .sg button{padding:0;width:24px;height:22px;line-height:1;font-size:13px}
.rels{display:flex;flex-wrap:wrap;gap:5px;align-items:center}
.rl{display:inline-flex;align-items:center;gap:5px;padding:2px 7px 2px 2px;border:1px solid #3a4a6c;background:rgba(0,0,0,.3);border-radius:2px;color:var(--ink)!important}
.rl span{color:var(--ink)!important}.rl b{font-weight:600;color:#9fb0cc}
.rl.good{border-color:var(--union)}.rl.good b{color:var(--union)}
.rl.bad{border-color:var(--danger)}.rl.bad b{color:#ffb3a8}
.tl.eq{box-shadow:inset 2px 0 0 #f3c860}
.vault .tl{flex:1 1 220px;box-shadow:inset 2px 0 0 #f3c860;font-size:12px;color:var(--dim)}
.trn{padding:8px 10px;background:rgba(0,0,0,.28);box-shadow:inset 3px 0 0 var(--union)}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
