p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
# shipArt: armor + special
r("    if(o.stripe!=null&&p===parts[0]){x.fillStyle=ac;x.fillRect(o.stripe,y0,w*.035+.15,y1-y0)}",
"""    if(o.armor){const H=y1-y0,t=H*(.05+.035*o.armor);for(const yy of[y0+H*.17,y1-H*.17-t]){x.fillStyle=side?'rgba(70,46,14,.62)':'rgba(24,40,66,.62)';x.fillRect(x0,yy,x1-x0,t);x.fillStyle='rgba(255,255,255,.38)';x.fillRect(x0,yy,x1-x0,t*.22);x.fillStyle='rgba(0,0,0,.5)';for(let a=x0+.5;a<x1;a+=1.5-.25*o.armor)x.fillRect(a,yy,.09,t)}
      if(o.armor>=3){x.fillStyle=side?'rgba(70,46,14,.5)':'rgba(24,40,66,.5)';x.fillRect(x1-(x1-x0)*.3,y0,(x1-x0)*.06,H)}}
    if(o.stripe!=null&&p===parts[0]){x.fillStyle=ac;x.fillRect(o.stripe,y0,w*.035+.15,y1-y0);if(o.sp){x.fillStyle='#f3c860';x.fillRect(o.stripe-w*.06,y0,w*.022+.08,y1-y0)}}""")
r("    x.restore();x.strokeStyle='rgba(8,12,20,.8)';x.lineWidth=.12;path(p);x.stroke()}","    x.restore();x.strokeStyle='rgba(8,12,20,.8)';x.lineWidth=.12+.05*(o.armor||0);path(p);x.stroke()}")
r("  if(o.br){const b=o.br;","""  for(const g of o.gun||[]){x.fillStyle='#1a2030';x.fillRect(g[0],g[1]-g[3]/2,g[2],g[3]);x.fillStyle=B[0];x.fillRect(g[0],g[1]-g[3]/2,g[2],g[3]*.3);x.fillStyle='#f3c860';x.fillRect(g[0]+g[2]-.25,g[1]-g[3]*.8,.25,g[3]*1.6)}
  for(const f of o.fin||[]){x.beginPath();x.moveTo(f[0],f[1]);x.lineTo(f[2],f[3]);x.lineTo(f[4],f[5]);x.closePath();x.fillStyle=B[1];x.fill();x.strokeStyle='rgba(8,12,20,.8)';x.lineWidth=.1;x.stroke()}
  for(const m of o.mast||[]){x.fillStyle='#1a2030';x.fillRect(m[0],m[1],m[2],m[3]);x.fillStyle='#f3c860';x.beginPath();x.arc(m[0]+m[2]/2,m[1]+m[3]/2,m[3]*.28,0,7);x.fill()}
  if(o.br){const b=o.br;""")
# mkCls → defs + refit
a=s.index("function mkCls(side,ci){");e=s.index("const CSPR=[0,1].map(sd=>CLS.map((_,i)=>mkCls(sd,i)));")
old=s[a:e]
new=old.replace("function mkCls(side,ci){\n  const K=CLS[ci],A=(p,o)=>shipArt(K.w,K.h,14,side,p,o);","function clsDef(side,ci){\n  const A=(p,o)=>[p,o];")
assert new!=old
new+=r"""const XTUR=[[[[6.2,1.5,.36],[6.2,3.5,.36],[2.6,2.5,.4]],[[4.4,2.75,.3],[6.6,1.4,.26],[2.2,2.4,.28]],[[2.6,.95,.2],[2.6,1.85,.2],[4.6,1.4,.2]],[[3,1.5,.3],[8,4.6,.28],[8,1.4,.28]]],
 [[[6.5,2.5,.34],[3.6,1.6,.3],[3.6,3.4,.3]],[[3.4,1.5,.26],[3.4,2.5,.26],[6.2,2,.26]],[[2,1.4,.2],[4.2,1.4,.18],[1.5,1,.16]],[[4,2.6,.3],[5,3.4,.3],[10,3,.3]]]];
const XSP=[{gun:[[8.6,2.5,3.2,.34]]},{mast:[[4.6,1.05,.5,.5],[4.6,2.45,.5,.5]]},{fin:[[1.2,.75,.2,.05,2.6,.6],[1.2,2.05,.2,2.75,2.6,2.2]]},{decks:[[1,3.9,9.6,.7]]}];
function mkCls(side,ci,R){
  const K=CLS[ci],[p,o0]=clsDef(side,ci),o={...o0},L=R?R.l:[0,0,0];
  o.tur=(o.tur||[]).map(t=>[t[0],t[1],t[2]*(1+.12*L[0])]).concat(XTUR[side][ci].slice(0,L[0]));
  o.armor=L[1];o.eng=o.eng.map(e=>[e[0],e[1],e[2]*(1+.24*L[2])]);
  if(R&&R.s){o.sp=1;const X=XSP[ci];if(X.gun)o.gun=X.gun;if(X.mast)o.mast=X.mast;if(X.fin)o.fin=X.fin;if(X.decks)o.decks=(o.decks||[]).concat(X.decks)}
  return shipArt(K.w,K.h,14,side,p,o);
}
const CSPR=[[],[]],CSK=[[],[]];
function spr(side,ci){const R=refOf(side,ci),k=R.l.join('')+(R.s?1:0);if(CSK[side][ci]!==k){CSK[side][ci]=k;CSPR[side][ci]=mkCls(side,ci,R)}return CSPR[side][ci]}
"""
s=s[:a]+new+s[e+len("const CSPR=[0,1].map(sd=>CLS.map((_,i)=>mkCls(sd,i)));"):]
r("<img src=\"${CSPR[0][i].toDataURL()}\"","<img src=\"${spr(0,i).toDataURL()}\"")
r("const sp=CSPR[f.side];for(let i=0;i<n;i++)","const sp=CLS.map((_,i)=>spr(f.side,i));for(let i=0;i<n;i++)")
r("개조는 그 함종을 쓰는 모든 아군 함대에 편제 비율만큼 반영됩니다.","개조는 그 함종을 쓰는 모든 아군 함대에 편제 비율만큼 반영됩니다. 개조하면 함선의 모습도 바뀝니다. 무장은 포탑이 늘고 커지며, 장갑은 선체에 장갑띠가 덧붙고, 기관은 분사구가 커지며, 특수 개장은 금색 띠와 함종별 장비가 달립니다.")
open(p,'w').write(s);print('ok',s.count('CSPR'))
