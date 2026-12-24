import re
p='starfront.html';s=open(p).read()
a=s.index("function renderHome(){");b=s.index("function renderDip(){");e=s.index("function renderSave(){")
old=s[a:b]
m=re.search(r"\.join\(''\)\}</div>(<p class=\"dim\">함대의 능력은.*?</p>)`;",old,re.S);assert m
new=open('gov.jsfrag').read().replace("__NOTE__",m.group(1))
# the 3-decimal numbers in svg paths are fine
s=s[:a]+new+s[e:]
css=r"""
.gov{display:flex;flex-direction:column;gap:12px;background:linear-gradient(rgba(114,185,255,.03) 1px,transparent 1px) 0 0/100% 28px,linear-gradient(90deg,rgba(114,185,255,.03) 1px,transparent 1px) 0 0/28px 100%;margin:-6px;padding:6px}
.govh{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;padding:10px 14px;background:linear-gradient(180deg,#1a2336,#0c121f);border:1px solid #05080f;box-shadow:inset 0 0 0 1px #26334f,inset 0 1px 0 rgba(190,215,255,.18);border-radius:3px;position:relative}
.govh::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:linear-gradient(90deg,var(--union),transparent 70%)}
.govh>div{display:flex;flex-direction:column;gap:2px}
.gov .sp{flex:1}
.crest{flex:none;filter:drop-shadow(0 2px 4px rgba(0,0,0,.7))}
.ledger{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:1px;background:#26334f;border:1px solid #05080f;box-shadow:0 0 0 1px #26334f;border-radius:3px;overflow:hidden}
.ledger div{background:linear-gradient(180deg,#0f1726,#080c16);padding:9px 14px;display:flex;flex-direction:column;gap:2px;min-width:0}
.ledger span{font-size:11px;letter-spacing:.12em;color:var(--dim)}
.ledger b{font:600 24px ui-monospace,"SF Mono",Menlo,monospace;font-variant-numeric:tabular-nums;color:var(--ink);text-shadow:0 0 12px rgba(114,185,255,.35)}
.ledger b.u{color:var(--union)} .ledger b.e{color:var(--empire)} .ledger .neg b{color:var(--danger)}
.ledger small{font-size:13px;color:var(--dim);font-weight:400}
.gov .tc{position:relative;background:linear-gradient(180deg,rgba(22,31,52,.96),rgba(9,13,24,.98));border:1px solid #05080f;border-radius:2px;box-shadow:inset 0 0 0 1px #26334f,inset 0 1px 0 rgba(190,215,255,.14),0 2px 5px rgba(0,0,0,.55);padding:11px 12px;gap:7px}
.gov .tc::before{content:"";position:absolute;left:2px;top:2px;width:9px;height:9px;border:2px solid #53688f;border-right:0;border-bottom:0;pointer-events:none}
.gov .tree{grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.gov .sh{display:flex;align-items:center;gap:10px}
.gov .sh>div{display:flex;flex-direction:column;gap:2px;min-width:0;flex:1}
.gov .sh b{font-size:15px}
.pl{flex:none;width:42px;height:42px;border-radius:50%;background:radial-gradient(circle at 32% 30%,rgba(255,255,255,.85),transparent 22%),radial-gradient(circle at 34% 32%,hsl(var(--hue) 45% 62%),hsl(var(--hue) 50% 32%) 55%,#04060c 82%);box-shadow:0 0 0 1px rgba(255,255,255,.12),-7px -5px 16px -6px var(--st),inset -6px -7px 10px rgba(0,0,0,.75)}
.gov .ln{display:grid;grid-template-columns:58px 86px 1fr;align-items:center;gap:8px}
.gov .ln>span:first-child{font-size:11px;letter-spacing:.06em;color:#9fb0cc}
.gov .v{font-variant-numeric:tabular-nums;color:var(--ink)!important}
.pips{display:flex;gap:3px}
.pips i{flex:1;height:9px;background:#05080f;box-shadow:inset 0 0 0 1px #2a3855;transform:skewX(-14deg)}
.pips i.on{background:linear-gradient(180deg,#bfe2ff,#3d86cc);box-shadow:0 0 6px rgba(114,185,255,.7)}
.gov .bar{position:relative;display:block;height:8px;background:#05080f;box-shadow:0 0 0 1px #26334f;overflow:hidden}
.gov .bar i{display:block;height:100%}
.gov .bar::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 7px,#05080f 7px 8px)}
.gov .bar.s i{background:linear-gradient(180deg,#9ad0ff,#2f79c4)} .gov .bar.p i{background:linear-gradient(180deg,#d6c8ff,#7b62d6)} .gov .bar.d i{background:linear-gradient(180deg,#ff9c8e,#c23a2a)}
.comp{display:flex;height:10px;gap:1px;box-shadow:0 0 0 1px #26334f;background:#05080f}
.comp i{display:block}
.dot{display:inline-block;width:8px;height:8px;border-radius:1px;margin-right:4px;vertical-align:baseline}
.gov .tc.new{border-style:dashed;justify-content:center}
.gov .tc button{background:linear-gradient(180deg,#2a3650,#161e30 55%,#10172a);border:1px solid #05080f;border-radius:3px;box-shadow:inset 0 1px 0 rgba(190,215,255,.22),inset 0 -2px 0 rgba(0,0,0,.45),0 1px 2px rgba(0,0,0,.7)}
.gov .tc button:hover:not(:disabled){background:linear-gradient(180deg,#34446a,#1b2640 55%,#131c33)}
.gov .tc button:active:not(:disabled){transform:translateY(1px)}
.bpv{display:grid;place-items:center;min-height:86px;background:linear-gradient(rgba(114,185,255,.1) 1px,transparent 1px) 0 0/100% 12px,linear-gradient(90deg,rgba(114,185,255,.1) 1px,transparent 1px) 0 0/12px 100%,#07162c;box-shadow:inset 0 0 0 1px #1f4374,inset 0 0 24px rgba(0,0,0,.6);overflow:hidden}
.bpv img{max-width:92%;height:auto;filter:drop-shadow(0 0 6px rgba(114,185,255,.5))}
.spec{display:grid;grid-template-columns:44px 1fr 44px;gap:4px 8px;align-items:center}
.spec span{font-size:11px!important}
.comm{position:relative;padding:14px 64px 14px 18px;background:linear-gradient(180deg,#e9e2cf,#d6cdb4);color:#1d2330;border-radius:1px;box-shadow:0 4px 14px rgba(0,0,0,.6),inset 0 0 40px rgba(120,95,40,.22);font-family:var(--display);max-width:720px}
.comm .eyebrow{color:#6d5a2c!important;font-family:var(--body)}
.comm p{margin:6px 0 0!important;font-size:16px;font-weight:700}
.comm .seal{position:absolute;right:14px;top:50%;transform:translateY(-50%) rotate(-10deg);opacity:.9}
.chip{flex:none;font-size:11px!important;font-weight:600;padding:2px 8px;border:1px solid #3a4a6c;color:#9fb0cc!important;border-radius:2px;letter-spacing:.06em;background:rgba(0,0,0,.35);white-space:nowrap}
.chip.on{border-color:var(--ok);color:var(--ok)!important;box-shadow:0 0 8px rgba(127,214,160,.35)}
.chip.bad{border-color:var(--danger);color:#ffb3a8!important}
.rel{padding-bottom:16px}
.relbar{position:relative;height:12px;background:#05080f;box-shadow:0 0 0 1px #26334f}
.relbar i{display:block;height:100%;background:linear-gradient(90deg,#c23a2a 0,#d9a23c 110px,#7fd6a0 220px)}
.relbar u{position:absolute;top:-3px;bottom:-3px;width:1px;background:#fff;opacity:.75}
.relax{position:relative;height:0}
.relax span{position:absolute;top:5px;transform:translateX(-50%);font-size:10px!important;color:#9fb0cc;white-space:nowrap}
.tl{display:flex;gap:8px;align-items:flex-start;justify-content:space-between;padding:6px 8px;background:rgba(0,0,0,.28);box-shadow:inset 2px 0 0 #3a4a6c}
.tl b{color:var(--ink)}
.dos.a{box-shadow:inset 0 0 0 1px #26334f,inset 0 3px 0 #7fd6a0,0 2px 5px rgba(0,0,0,.55)!important}
.dos.b{box-shadow:inset 0 0 0 1px #26334f,inset 0 3px 0 #b9a4ff,0 2px 5px rgba(0,0,0,.55)!important}
.dos.e{box-shadow:inset 0 0 0 1px #26334f,inset 0 3px 0 var(--empire),0 2px 5px rgba(0,0,0,.55)!important}
"""
k="#ov{position:absolute;inset:0;display:flex;";assert s.count(k)==1
s=s.replace(k,css.strip()+"\n"+k)
open(p,'w').write(s);print('ok')
