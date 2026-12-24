p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
a=s.index("function sfx(n){");b=s.index("function syncSnd()")
s=s[:a]+open('sfx.jsfrag').read()+s[b:]
r("{sfx('hit');const e=dotAt(t);hitFx(e[0],e[1],true)}","{const e=dotAt(t);sfx('hit',e[0]);hitFx(e[0],e[1],true)}")
r("sel.delete(t);sfx('boom');","sel.delete(t);sfx('boom',t.x);")
r("if(ms)parts.push({t:'ms',x:o[0],y:o[1],x2:ex,y2:ey,vx:0,vy:0,life:.55,max:.55,s:a.side});","if(ms){parts.push({t:'ms',x:o[0],y:o[1],x2:ex,y2:ey,vx:0,vy:0,life:.55,max:.55,s:a.side});sfx('msl',o[0])}")
r("if(Math.random()<.55)parts.push({t:'sh',","if(Math.random()<.55)sfx('shd',ex),parts.push({t:'sh',")
r("beamT=.08+Math.random()*.14;sfx('beam')","beamT=.07+Math.random()*.13;const hb=hits[(Math.random()*hits.length)|0][3];sfx('beam',hb.x)")
open(p,'w').write(s);print('ok')
