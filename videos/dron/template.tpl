<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<style>
@font-face{font-family:Fig;font-weight:400;src:url(assets/fonts/figtree-latin-400-normal.woff2)}
@font-face{font-family:Fig;font-weight:700;src:url(assets/fonts/figtree-latin-700-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body,#root{width:1080px;height:1920px;overflow:hidden;background:#0F0F0F;font-family:Fig,sans-serif;color:#fff}
#root{position:relative;background-image:linear-gradient(#ffffff0a 2px,transparent 2px),linear-gradient(90deg,#ffffff0a 2px,transparent 2px);background-size:90px 90px}
.cap{position:absolute;left:140px;right:140px;top:310px;text-align:center;font-size:66px;line-height:1.2;color:#c9c9c9}
.cap b{color:#fff;border:3px solid #3b82f6;background:#3b82f633;padding:0 12px}
svg{position:absolute;left:0;top:0}
text{font-family:Fig,sans-serif;font-weight:700;fill:#fff;text-anchor:middle}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="__TOTAL__">
<svg id="art" width="1080" height="1920" viewBox="0 0 1080 1920">
  <g id="side">
    <g id="air" stroke="#60a5fa" stroke-width="12" stroke-linecap="round" fill="none"></g>
    <g id="sd">
      <rect x="230" y="975" width="620" height="34" rx="17" fill="#8b8f99"/>
      <rect x="390" y="930" width="300" height="140" rx="60" fill="#e8eaf0"/>
      <circle cx="660" cy="1035" r="34" fill="#1f2937" stroke="#60a5fa" stroke-width="8"/>
      <path d="M440 1070 l-40 90 M640 1070 l40 90" stroke="#8b8f99" stroke-width="18" stroke-linecap="round" fill="none"/>
      <rect x="240" y="925" width="50" height="60" rx="10" fill="#4b5563"/><rect x="790" y="925" width="50" height="60" rx="10" fill="#4b5563"/>
      <g transform="translate(265 920)"><ellipse class="sp back" rx="165" ry="13" fill="#cbd5e1"/></g>
      <g transform="translate(815 920)"><ellipse class="sp front" rx="165" ry="13" fill="#cbd5e1"/></g>
    </g>
    <g id="lift"><path d="M540 870 V650 M480 720 L540 645 L600 720" stroke="#fbbf24" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="540" y="590" font-size="54" style="fill:#fbbf24">empuje</text></g>
    <g id="dirs" font-size="48"><text x="265" y="820">ATRÁS</text><text x="790" y="820">ADELANTE</text></g>
  </g>
  <g id="top"><g id="td">
    <path d="M290 780 L790 1280 M790 780 L290 1280" stroke="#8b8f99" stroke-width="42" stroke-linecap="round"/>
    <rect x="430" y="910" width="220" height="240" rx="70" fill="#e8eaf0"/><circle cx="540" cy="945" r="24" fill="#1f2937"/>
    <g id="rotors"></g>
  </g></g>
  <g id="chip"><rect x="480" y="990" width="120" height="120" rx="18" fill="#111827" stroke="#34d399" stroke-width="8"/>
    <circle class="pulse" cx="540" cy="1050" r="100" fill="none" stroke="#34d399" stroke-width="6"/>
    <text x="540" y="1400" font-size="46" style="fill:#9ca3af">inclinación corregida</text><text id="tilt" x="540" y="1500" font-size="100" style="fill:#34d399">0°</text></g>
  <g id="remote"><rect x="220" y="1250" width="640" height="340" rx="90" fill="#262a33" stroke="#4b5563" stroke-width="6"/>
    <circle cx="380" cy="1420" r="90" fill="#111827"/><circle cx="700" cy="1420" r="90" fill="#111827"/>
    <circle id="s1" cx="380" cy="1420" r="45" fill="#fbbf24"/><circle id="s2" cx="700" cy="1420" r="45" fill="#3b82f6"/></g>
  <text id="q" x="540" y="760" font-size="150" style="fill:#fbbf24">?</text>
</svg>
__CAPS__
__AUDIO__
</div>
<script src="assets/gsap.min.js"></script>
<script>
const S=__SCENES__, TOTAL=__TOTAL__;
const NS="http://www.w3.org/2000/svg";
const el=(p,t,a)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e};
// rotores vistos desde arriba: 0 adelante-izq, 1 adelante-der, 2 atrás-izq, 3 atrás-der
const pos=[[290,780],[790,780],[290,1280],[790,1280]], dir=[1,-1,-1,1], rot=[];
pos.forEach(([x,y],i)=>{
  const g=el(document.getElementById("rotors"),"g",{transform:`translate(${x} ${y})`});
  const col=dir[i]>0?"#3b82f6":"#fbbf24";
  el(g,"circle",{r:150,fill:col,"fill-opacity":.12,class:"disc"+i});
  const b=el(g,"g",{}); el(b,"ellipse",{rx:140,ry:20,fill:"#e2e8f0"}); el(b,"circle",{r:28,fill:col});
  const a=el(g,"g",{class:"arrow",transform:`scale(${dir[i]} 1)`});
  el(a,"path",{d:"M -120 -125 A 173 173 0 0 1 120 -125 M 78 -135 L 122 -123 L 118 -170",fill:"none",stroke:col,"stroke-width":14,"stroke-linecap":"round"});
  rot.push(b);
});
for(let i=0;i<8;i++){const x=(i<4?150:700)+(i%4)*76; el(document.getElementById("air"),"path",{d:`M${x} 960 v90`,class:"a"+(i<4?"b":"f")});}
const tl=gsap.timeline({paused:true});
const [s1,s2,s3,s4,s5,s6,s7,s8]=S.map(x=>x.s), D=S.map(x=>x.d);
const show=(id,t,on)=>tl.to(id,{opacity:on?1:0,duration:.3},t);
gsap.set(["#top","#chip","#remote","#lift","#dirs","#air",".arrow"],{opacity:0});
gsap.set("#sd",{svgOrigin:"540 1000"}); gsap.set("#td",{svgOrigin:"540 1030"});
// giro continuo de hélices; cada escena puede cambiar la velocidad de cada una
const speed=i=>S.map((_,k)=>{ if(k===5) return (i===0||i===3)?1300:350; return 800; });
rot.forEach((b,i)=>{let a=0;speed(i).forEach((v,k)=>{a+=v*D[k]*dir[i];tl.to(b,{rotation:a,svgOrigin:"0 0",duration:D[k],ease:"none"},S[k].s)})});
const spin=(sel,from,to,period)=>{for(let t=from,n=0;t<to-.001;t+=period,n++) tl.to(sel,{scaleX:n%2?1:.25,transformOrigin:"center",duration:Math.min(period,to-t),ease:"none"},t)};
spin(".sp.back",0,s5,.09); spin(".sp.front",0,s5,.09); spin(".sp.back",s5,s6,.06); spin(".sp.front",s5,s6,.14);
const air=(sel,from,to,p)=>{for(let t=from;t<to-p;t+=p) tl.fromTo(sel,{y:0,opacity:1},{y:220,opacity:0,duration:p,ease:"none",stagger:{each:.05,from:"random"},immediateRender:false},t)};
// 1 gancho
tl.from("#sd",{y:600,duration:1,ease:"power3.out"},0); tl.from("#q",{opacity:0,scale:.3,svgOrigin:"540 710",duration:.5,ease:"power3.out"},1);
for(let t=1,n=0;t<s2-.6;t+=.6,n++) tl.to("#sd",{y:n%2?0:-18,duration:.6,ease:"sine.inOut"},t);
show("#q",s2-.2,0);
// 2 empuje
show("#air",s2,1); air("#air path",s2,s3-.6,.6); show("#lift",s2+D[1]*.55,1); tl.to("#sd",{y:-60,duration:1.5,ease:"power2.out"},s2+D[1]*.55);
show("#lift",s3-.3,0); show("#air",s3-.3,0);
// 3 vista superior y sentidos de giro
show("#side",s3-.15,0); show("#top",s3,1); tl.from("#td",{scale:.5,duration:.7,ease:"power3.out"},s3); tl.to(".arrow",{opacity:1,duration:.3,stagger:.3},s3+.6);
show(".arrow",s4-.3,0); show("#top",s4-.25,0);
// 4 subir y bajar
show("#side",s4,1); tl.set("#sd",{y:0},s4); show("#air",s4,1); air("#air path",s4,s4+D[3]*.5,.3); air("#air path",s4+D[3]*.55,s5-.8,.8);
tl.to("#sd",{y:-220,duration:D[3]*.45,ease:"power2.inOut"},s4+.1); tl.to("#sd",{y:200,duration:D[3]*.45,ease:"power2.inOut"},s4+D[3]*.52);
// 5 avanzar
tl.to("#sd",{x:-30,y:0,duration:.5,ease:"power2.out"},s5); show("#dirs",s5,1); air("#air .ab",s5,s6-.4,.3); air("#air .af",s5,s6-.8,.8);
tl.to("#sd",{rotation:14,duration:.8,ease:"power2.inOut"},s5+D[4]*.45); tl.to("#sd",{x:150,duration:D[4]*.4,ease:"power2.in"},s5+D[4]*.58);
show("#side",s6-.25,0); show("#air",s6-.25,0); show("#dirs",s6-.25,0);
// 6 girar
show("#top",s6,1); tl.to([".disc0",".disc3"],{attr:{r:185},fillOpacity:.45,duration:.4},s6+D[5]*.35); tl.to([".disc1",".disc2"],{attr:{r:120},fillOpacity:.05,duration:.4},s6+D[5]*.6);
tl.to("#td",{rotation:-90,duration:D[5]*.55,ease:"power2.inOut"},s6+D[5]*.4);
tl.to(".disc0, .disc1, .disc2, .disc3",{attr:{r:150},fillOpacity:.12,duration:.3},s7-.3);
// 7 controladora
tl.to("#td",{rotation:0,scale:.75,duration:.6,ease:"power2.inOut"},s7); show("#chip",s7+.2,1);
tl.to("#chip rect",{opacity:1,duration:.1},s7);
for(let t=s7+.5;t<s8-.8;t+=.7) tl.fromTo(".pulse",{scale:.6,opacity:1,transformOrigin:"center"},{scale:1.8,opacity:0,duration:.65,immediateRender:false},t);
[8,-6,4,-3,2,-1,0].forEach((v,k)=>{const t=s7+1+k*.45; tl.to("#td",{rotation:v,duration:.25},t); tl.set("#tilt",{textContent:Math.abs(v)+"°"},t)});
// 8 control remoto
show("#chip",s8-.25,0); tl.to("#td",{y:-230,scale:.55,duration:.7,ease:"power3.out"},s8); show("#remote",s8,1); tl.from("#remote",{y:400,duration:.7,ease:"power3.out"},s8);
tl.to("#s1",{y:-50,duration:.5},s8+.8); tl.to("#td",{y:-310,duration:.6},s8+.9); tl.to("#s2",{x:50,duration:.5},s8+1.7); tl.to("#td",{x:130,duration:.7},s8+1.8);
tl.to(["#s1","#s2"],{x:0,y:0,duration:.4},s8+2.7); tl.to("#td",{x:0,duration:.6},s8+2.8);
tl.to({}, {duration:.01}, TOTAL-.01);
window.__timelines=window.__timelines||{}; window.__timelines.main=tl;
</script>
</body></html>
