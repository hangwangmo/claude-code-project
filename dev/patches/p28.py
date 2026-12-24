p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
r("for(const e of o.eng){const r=e[2]*2.4,g=x.createRadialGradient(e[0],e[1],0,e[0],e[1],r);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(.3,`rgba(${gl},.8)`);",
  "for(const e of o.eng){const r=Math.min((e[3]||e[2])*2.4,e[1],h-e[1]),q=e[3]?Math.min(.75,.3*e[2]/e[3]):.3,g=x.createRadialGradient(e[0],e[1],0,e[0],e[1],r);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(q,`rgba(${gl},.8)`);")
r("o.eng=o.eng.map(e=>[e[0],e[1],e[2]*(1+.24*L[2])]);","o.eng=o.eng.map(e=>[e[0],e[1],e[2]*(1+.24*L[2]),e[2]]);")
open(p,'w').write(s)
