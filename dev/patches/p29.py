p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
r("const B=side?['#fff0cf','#c9a05a','#5e4318']:","const B=side?[['#fff0cf','#c9a05a','#5e4318'],['#f3d6a0','#a87a3c','#4a3010'],['#d9a878','#7c4a2a','#34180c'],['#b97a6a','#4e2428','#1c0a10']][o.gen||0]:")
r("    if(o.stripe!=null&&p===parts[0]){x.fillStyle=ac;","    for(let i=0;i<(o.gen||0);i++){const bx=x0+(x1-x0)*.3+i*w*.085;x.fillStyle='#e23a44';x.fillRect(bx,y0,w*.05,y1-y0);x.fillStyle='rgba(255,220,200,.55)';x.fillRect(bx,y0,w*.012,y1-y0)}\n    if(o.stripe!=null&&p===parts[0]){x.fillStyle=ac;")
r("  o.armor=L[1];o.eng=","  if(side)o.gen=Math.min(3,Math.min(...L));o.armor=L[1];o.eng=")
r("특수 개장은 금색 띠와 함종별 장비가 달립니다.","특수 개장은 금색 띠와 함종별 장비가 달립니다. 제국 함선은 세대가 오를수록 선체가 금색에서 청동, 구리, 검붉은색으로 짙어지고 붉은 세대 띠가 한 줄씩 늘어납니다.")
open(p,'w').write(s)
