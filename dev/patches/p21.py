p='starfront.html';s=open(p).read()
a=s.index("function renderLore(){");b=s.index("\n",a)
lore_old=s[a:b]
s=s[:a]+"//LORE"+s[b:]
a=s.index("function renderSave(){");e=s.index("  show(h,true);\n}\n",a)+len("  show(h,true);\n}\n")
s=s[:a]+open('sl.jsfrag').read()+s[e:]
s=s.replace("//LORE\n","",1)
css=r"""
.mini{display:block;width:100%;height:auto;background:radial-gradient(ellipse at 30% 40%,rgba(114,185,255,.12),transparent 55%),radial-gradient(ellipse at 75% 55%,rgba(240,174,69,.12),transparent 55%),#04070e;box-shadow:inset 0 0 0 1px #26334f}
.gov.arc .tree{grid-template-columns:repeat(auto-fit,minmax(270px,1fr))}
.sno{flex:none;width:40px;height:40px;display:grid;place-items:center;font:700 20px ui-monospace,"SF Mono",Menlo,monospace!important;color:var(--ink)!important;background:linear-gradient(180deg,#2a3650,#10172a);box-shadow:inset 0 0 0 1px #53688f,inset 0 1px 0 rgba(190,215,255,.25);border-radius:2px}
.slot.cur .sno{font-family:var(--display)!important;color:var(--union)!important}
.slot.cur{box-shadow:inset 0 0 0 1px #26334f,inset 0 3px 0 var(--union),0 2px 5px rgba(0,0,0,.55)!important}
.led.used{background:var(--ok);box-shadow:0 0 8px var(--ok),0 0 0 2px #05080f}
.slot.empty{border-style:dashed}
.nodata{display:grid;place-items:center;aspect-ratio:100/46;font:12px ui-monospace,"SF Mono",Menlo,monospace;letter-spacing:.3em;color:#53688f;background:repeating-linear-gradient(135deg,transparent 0 8px,rgba(83,104,143,.1) 8px 9px),#04070e;box-shadow:inset 0 0 0 1px #26334f}
.gov .bar.duo{background:linear-gradient(180deg,#ffc76a,#c07a1c)}.gov .bar.duo i{background:linear-gradient(180deg,#9ad0ff,#2f79c4);box-shadow:1px 0 0 #fff}
.gov .slot .ln{grid-template-columns:34px 1fr auto}
.ts{font:11px ui-monospace,"SF Mono",Menlo,monospace!important;color:#8fa0bd!important}
.svm{padding:8px 12px!important;background:rgba(0,0,0,.35);box-shadow:inset 3px 0 0 var(--empire)}
.term{display:flex;flex-direction:column;background:#04070e;box-shadow:0 0 0 1px #26334f,inset 0 0 30px rgba(0,0,0,.7);border-radius:2px;overflow:hidden}
.term .th{padding:4px 10px;font:10px ui-monospace,"SF Mono",Menlo,monospace;letter-spacing:.15em;color:#9fb0cc;background:linear-gradient(180deg,#1a2336,#0c121f);border-bottom:1px solid #26334f}
.term textarea{border:0!important;background:repeating-linear-gradient(180deg,transparent 0 2px,rgba(114,185,255,.03) 2px 3px)!important;color:#9fe0b8!important;font:12px/1.5 ui-monospace,"SF Mono",Menlo,monospace!important;padding:10px!important;width:100%;box-sizing:border-box;resize:vertical}
.term textarea:focus-visible{outline:2px solid var(--union);outline-offset:-2px}
.chron{display:flex;flex-direction:column;gap:14px;max-width:940px;width:100%;margin:0 auto;padding-left:34px;box-sizing:border-box;position:relative}
.chron::before{content:"";position:absolute;left:12px;top:6px;bottom:6px;width:2px;background:linear-gradient(180deg,var(--union),#3a4a6c 30%,#3a4a6c 70%,var(--empire))}
.gov .doc{padding:16px 20px 18px!important;gap:9px!important}
.doc::after{content:"";position:absolute;left:-28px;top:20px;width:11px;height:11px;border-radius:50%;background:#0c121f;box-shadow:0 0 0 2px var(--union),0 0 10px var(--union)}
.doc.sig::after{box-shadow:0 0 0 2px var(--empire),0 0 10px var(--empire)}
.doc>b{font-family:var(--display);font-size:20px;letter-spacing:.04em}
.cn{position:absolute;right:16px;top:6px;font:800 54px var(--display)!important;color:rgba(114,185,255,.09)!important;line-height:1;pointer-events:none}
.doc.sig .cn{color:rgba(240,174,69,.1)!important}
.doc .body{max-width:72ch}
.doc .body p{font-family:var(--display);font-size:15px;line-height:1.95!important;color:#dfe6f2;margin:0 0 .7em!important}
.doc.sig{background:linear-gradient(180deg,rgba(44,30,10,.96),rgba(14,10,6,.98))!important;box-shadow:inset 0 0 0 1px #4a3a1c,inset 3px 0 0 var(--empire),0 2px 5px rgba(0,0,0,.55)!important}
.doc.brg{box-shadow:inset 0 0 0 1px #26334f,inset 3px 0 0 var(--union),0 2px 5px rgba(0,0,0,.55)!important}
.doc.sig .body,.doc.brg .body{padding:10px 12px;background:rgba(0,0,0,.3);box-shadow:inset 0 0 0 1px rgba(255,255,255,.05)}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
