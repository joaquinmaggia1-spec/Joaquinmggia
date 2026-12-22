"""Arma template.tpl: 240 drones de luz que cambian de formación."""
import os
H=os.path.dirname(os.path.abspath(__file__))
tpl=open(f"{H}/../dron/template.tpl").read(); head=tpl[:tpl.index('<svg id="art"')]
sky="".join(f'<circle cx="{(i*347)%1000+40}" cy="{560+(i*211)%820}" r="{1+i%3}" fill="#ffffff55"/>' for i in range(90))
city='<g id="city">'+"".join(f'<rect x="{40+i*100}" y="{1540-(i*73)%170}" width="86" height="{(i*73)%170+80}" fill="#1f2937"/>' for i in range(10))+'</g>'
screen='<g id="screen"><rect x="130" y="620" width="820" height="700" rx="28" fill="none" stroke="#4b5563" stroke-width="10"/><path d="M430 1330 h220 l40 90 h-300 z" fill="#4b5563"/><g id="grid3d" stroke="#3b82f644" stroke-width="3">'+"".join(f'<path d="M{150+i*97.5} 645 V1295"/>' for i in range(9))+"".join(f'<path d="M155 {660+i*105} H925"/>' for i in range(7))+'</g></g>'
extra=('<g id="precise"><circle cx="540" cy="970" r="120" fill="none" stroke="#34d399" stroke-width="8" stroke-dasharray="20 14"/><path d="M540 810 V900 M540 1040 V1130 M380 970 H470 M610 970 H700" stroke="#34d399" stroke-width="8"/>'
  '<circle cx="540" cy="970" r="30" fill="#fff"/><text x="540" y="1145" font-size="60" style="fill:#34d399">pocos centímetros</text></g>'
  '<g id="clock"><rect x="370" y="1400" width="340" height="120" rx="60" fill="#111827" stroke="#3b82f6" stroke-width="6"/><text id="time" x="540" y="1482" font-size="66">00:00</text></g>')
js=r'''<script src="assets/gsap.min.js"></script>
<script>
const S=__SCENES__, TOTAL=__TOTAL__, s=S.map(x=>x.s), D=S.map(x=>x.d);
const N=240, NS="http://www.w3.org/2000/svg", box=document.getElementById("swarm");
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453; return x-Math.floor(x)};
// formaciones (todas calculadas, siempre iguales)
const scatter=i=>[100+rnd(i)*880, 620+rnd(i+999)*700];
const heart=i=>{const n=i<160?160:80, k=i<160?i:i-160, t=k/n*Math.PI*2, m=i<160?21:12;
  return [540+m*16*Math.sin(t)**3, 940-m*(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t))]};
const star=i=>{const n=i<160?160:80, k=i<160?i:i-160, R=i<160?340:190, p=k/n*10, a=Math.floor(p), f=p-a;
  const v=j=>{const r=j%2?R*.42:R, an=-Math.PI/2+j*Math.PI/5; return [540+r*Math.cos(an), 970+r*Math.sin(an)]};
  const A=v(a),B=v(a+1); return [A[0]+(B[0]-A[0])*f, A[1]+(B[1]-A[1])*f]};
const ground=i=>[160+(i%20)*40, 1180+Math.floor(i/20)*26];
const spiral=i=>{const r=26*Math.sqrt(i), a=i*2.39996; return [540+r*Math.cos(a), 960+r*Math.sin(a)]};
const smile=i=>{if(i<130){const t=i/130*Math.PI*2; return [540+390*Math.cos(t), 970+390*Math.sin(t)]}
  if(i<190){const t=.15*Math.PI+(i-130)/59*.7*Math.PI; return [540+230*Math.cos(t), 990+230*Math.sin(t)]}
  const e=i<215?-140:140, t=(i%25)/25*Math.PI*2; return [540+e+45*Math.cos(t), 850+55*Math.sin(t)]};
const colors=["#fbbf24","#60a5fa","#f472b6","#34d399","#ffffff"];
const dots=[...Array(N)].map((_,i)=>{const g=document.createElementNS(NS,"g"); box.appendChild(g);
  for(const [r,o] of [[17,.18],[7,1]]){const c=document.createElementNS(NS,"circle"); c.setAttribute("r",r); c.setAttribute("fill-opacity",o); g.appendChild(c)}
  g.setAttribute("fill",colors[i%5]); return g});
const tl=gsap.timeline({paused:true});
const show=(id,t,v)=>tl.to(id,{opacity:v,duration:.4},t);
const form=(fn,t,d,color)=>{dots.forEach((g,i)=>{const [x,y]=fn(i), delay=rnd(i+5)*d*.3;
  tl.to(g,{x,y,duration:d*.7,ease:"power2.inOut"},t+delay); tl.to(g,{attr:{fill:color?color(i):colors[i%5]},duration:d*.5},t+delay)})};
dots.forEach((g,i)=>{const [x,y]=scatter(i); gsap.set(g,{x,y})});
gsap.set(["#screen","#precise","#clock"],{opacity:0});
// 1 del caos al corazón
form(heart,D[0]*.35,2,()=>"#f472b6");
// 2 cada luz es un píxel
form(smile,s[1]+.2,2,()=>"#fbbf24");
// 3 diseño en computadora
show("#city",s[2],0); show("#screen",s[2],1); form(star,s[2]+.2,1.8,()=>"#60a5fa"); form(heart,s[2]+D[2]*.6,1.6,()=>"#34d399");
// 4 cada uno su recorrido
show("#screen",s[3]-.3,0); form(spiral,s[3],2.2); form(star,s[3]+D[3]*.55,2.4,()=>"#ffffff");
// 5 en el piso, en filas
show("#city",s[4],1); form(ground,s[4],2.2,i=>i%2?"#60a5fa":"#ffffff");
// 6 precisión
show("#swarm",s[5]-.2,.12); show("#city",s[5]-.2,0); show("#precise",s[5],1); tl.from("#precise circle",{scale:2,svgOrigin:"540 970",duration:1.2,ease:"power3.out"},s[5]); show("#precise",s[6]-.3,0);
// 7 mismo reloj
show("#swarm",s[6],1); show("#clock",s[6],1); show("#city",s[6],1); form(spiral,s[6],1.8); form(smile,s[6]+D[6]*.55,2.2,()=>"#fbbf24");
for(let k=0;k<=Math.floor(D[6]);k++) tl.set("#time",{textContent:"00:0"+k},s[6]+k);
// 8 pregunta
show("#clock",s[7]-.3,0); form(heart,s[7],2,()=>"#f472b6");
tl.to("#swarm",{scale:1.06,svgOrigin:"540 940",duration:.6,yoyo:true,repeat:1,ease:"sine.inOut"},s[7]+2.2);
tl.to({}, {duration:.01}, TOTAL-.01);
window.__timelines=window.__timelines||{}; window.__timelines.main=tl;
</script>
</body></html>
'''
open(f"{H}/template.tpl","w").write(head+f'<svg id="art" style="top:60px" width="1080" height="1920" viewBox="0 0 1080 1920">{sky}{city}{screen}<g id="swarm"></g>{extra}</svg>\n__CAPS__\n__AUDIO__\n</div>\n'+js)
