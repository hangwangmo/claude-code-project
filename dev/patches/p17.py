p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
a=s.index("function sched(){");b=s.index("const sfxLast={}")
s=s[:a]+open('mus.jsfrag').read()+s[b:]
r("  const dl=AC.createDelay(1),fb=AC.createGain(),wet=AC.createGain();dl.delayTime.value=.38;fb.gain.value=.32;wet.gain.value=.35;\n  musicG.connect(dl);dl.connect(fb);fb.connect(dl);dl.connect(wet);wet.connect(master);",
"  const mcv=AC.createConvolver(),wet=AC.createGain(),mcp=AC.createDynamicsCompressor();mcv.buffer=mkIR(3.4,2.6);wet.gain.value=.5;mcp.threshold.value=-14;mcp.ratio.value=4;\n  musicG.disconnect();musicG.connect(mcp);musicG.connect(mcv);mcv.connect(wet);wet.connect(mcp);mcp.connect(master);")
a=s.index("  const len=AC.sampleRate*2.6|0,ir=AC.createBuffer(2,len,AC.sampleRate);");b=s.index("  const cv=AC.createConvolver(),wet=AC.createGain();cv.buffer=ir;")
s=s[:a]+"  const ir=mkIR(2.6,3.2);\n"+s[b:]
open(p,'w').write(s);print('ok')
