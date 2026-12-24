p='starfront.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
r(".node i{width:14px;height:14px;border-radius:50%;box-sizing:border-box}",".node{text-shadow:0 0 4px #000,0 0 2px #000,0 1px 6px #000}\n.node i{position:relative;width:18px;height:18px;border-radius:50%;box-sizing:border-box;background:radial-gradient(circle,#fff 0 16%,var(--st) 36%,transparent 68%);box-shadow:0 0 14px 3px var(--st),0 0 34px 6px color-mix(in srgb,var(--st) 35%,transparent);outline:1.5px solid currentColor;outline-offset:4px;margin:5px 0 4px}\n.node i::after{content:\"\";position:absolute;width:5px;height:5px;border-radius:50%;background:currentColor;box-shadow:inset -1.5px -1.5px 0 rgba(0,0,0,.45);right:-8px;top:0}\n.node.cap i::before{content:\"\";position:absolute;inset:-14px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.8),transparent) center/100% 1px no-repeat,linear-gradient(0deg,transparent,rgba(255,255,255,.8),transparent) center/1px 100% no-repeat}")
r(".node.o0{color:var(--union)} .node.o0 i{background:var(--union);box-shadow:0 0 10px var(--union)}",".node.o0{color:var(--union)}")
r(".node.o1{color:var(--empire)} .node.o1 i{background:var(--empire);box-shadow:0 0 10px var(--empire)}",".node.o1{color:var(--empire)}")
r(".node.cap i{outline:2px solid currentColor;outline-offset:3px}",".node.cap i{width:24px;height:24px;outline-width:2px;outline-offset:6px;box-shadow:0 0 18px 5px var(--st),0 0 46px 10px color-mix(in srgb,var(--st) 40%,transparent)}")
r(".node em{font-style:normal;",".node em{text-shadow:none;font-style:normal;")
r("\" style=\"left:${s.x}%;top:${s.y}%\" data-sys=\"${i}\">","\" style=\"left:${s.x}%;top:${s.y}%;--st:${['#ffd9a0','#fff1c9','#cfe0ff','#ffb38a','#e9f0ff','#ffe6b0'][(i*7+3)%6]}\" data-sys=\"${i}\">")
r(".node{position:absolute;transform:translate(-50%,-12px);",".node{position:absolute;transform:translate(-50%,-19px);")
r("  for(const[a,b]of EDGES){const oa=c.own[a],ob=c.own[b],col=","""  h+=`<defs><filter id="mb" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="2.6 5.6"/></filter></defs><g filter="url(#mb)">`;
  SYS.forEach((s,i)=>{h+=`<ellipse cx="${s.x}" cy="${s.y}" rx="${s.cap?9:6.5}" ry="${(s.cap?9:6.5)*2.17}" fill="${c.own[i]?C.empire:C.union}" opacity="${L[i]||LE[i]?.13:.06}"/>`;
    if(s.neb)h+=`<ellipse cx="${s.x+1.2}" cy="${s.y-2}" rx="3.4" ry="6.5" fill="#b07cf0" opacity=".5"/><ellipse cx="${s.x-1.5}" cy="${s.y+2.5}" rx="2.4" ry="4.6" fill="#e070b0" opacity=".35"/>`});
  h+='</g>';
  SYS.forEach(s=>{if(s.ast)h+=`<ellipse cx="${s.x}" cy="${s.y}" rx="2.3" ry="5" fill="none" stroke="#b9ad9a" stroke-width="2.2" stroke-dasharray="0.6 2.6" opacity=".7" vector-effect="non-scaling-stroke"/>`});
  for(const[a,b]of EDGES){const oa=c.own[a],ob=c.own[b],col=""")
r("    h+=`<line x1=\"${SYS[a].x}\" y1=\"${SYS[a].y}\" x2=\"${SYS[b].x}\" y2=\"${SYS[b].y}\" stroke=\"${col}\" stroke-width=\"${live?1.6:1}\"","    if(live)h+=`<line x1=\"${SYS[a].x}\" y1=\"${SYS[a].y}\" x2=\"${SYS[b].x}\" y2=\"${SYS[b].y}\" stroke=\"${col}\" stroke-width=\"6\" opacity=\".13\" stroke-linecap=\"round\" vector-effect=\"non-scaling-stroke\"/>`;\n    h+=`<line x1=\"${SYS[a].x}\" y1=\"${SYS[a].y}\" x2=\"${SYS[b].x}\" y2=\"${SYS[b].y}\" stroke=\"${col}\" stroke-width=\"${live?1.6:1}\"")
r("load();renderMap();resize();","{const st=document.createElement('style');try{st.textContent='#map{background:linear-gradient(rgba(4,6,14,.3),rgba(4,6,14,.3)),#05070f url('+mkBg(1600,736,4242).toDataURL('image/jpeg',.84)+') center/cover}';document.head.appendChild(st)}catch(e){}}\nload();renderMap();resize();")
open(p,'w').write(s);print('ok')
