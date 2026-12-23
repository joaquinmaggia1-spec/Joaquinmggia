<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{font-family:Fig;font-weight:700;src:url(assets/fonts/figtree-latin-700-normal.woff2)}
@font-face{font-family:Arch;src:url(assets/fonts/archivo-black-latin-400-normal.woff2)}
*{margin:0;padding:0}body,#root{width:1080px;height:1920px;overflow:hidden;background:#f3e3c3}
#root{position:relative}svg{position:absolute;left:0;top:0}
text{font-family:Fig;font-weight:700;text-anchor:middle;fill:#2b2118}
.big{font-family:Arch;font-weight:400}
.cap{position:absolute;left:100px;right:100px;top:305px;text-align:center;font:700 52px/1.35 Fig}
.cap span{background:#2b2118ee;color:#fff;padding:6px 20px;border-radius:16px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="__TOTAL__">
<svg id="art" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
__SUBS__
__AUDIO__
</div>
<script src="assets/gsap.min.js"></script>
<script>
const S=__SCENES__, TOTAL=__TOTAL__, NS="http://www.w3.org/2000/svg", art=document.getElementById("art");
const el=(p,t,a={},txt)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;p.appendChild(e);return e};
const O="#2b2118"; // contorno
const st={stroke:O,"stroke-width":7,"stroke-linejoin":"round","stroke-linecap":"round"};
const path=(p,d,fill,x={})=>el(p,"path",{d,fill,...st,...x});
const circ=(p,cx,cy,r,fill,x={})=>el(p,"circle",{cx,cy,r,fill,...st,...x});
const rect=(p,x,y,w,h,fill,rx=16,e={})=>el(p,"rect",{x,y,width:w,height:h,rx,fill,...st,...e});
const people=[];
// personaje: origen en el medio de los pies, mide unos 640 de alto
function char(parent,o){
  const pos=el(parent,"g",{transform:`translate(${o.x} ${o.y}) scale(${o.sc||1})`}), body=el(pos,"g");
  el(body,"ellipse",{cx:0,cy:8,rx:150,ry:22,fill:"#00000022"});
  path(body,"M-55 -170 V-8 M55 -170 V-8","none",{stroke:o.pants||"#3d4a5c","stroke-width":62});
  path(body,"M-90 -5 h60 M30 -5 h60","none",{"stroke-width":34});
  if(o.dress) path(body,"M-95 -400 Q0 -430 95 -400 L140 -130 Q0 -95 -140 -130 Z",o.shirt); else path(body,"M-110 -390 Q0 -440 110 -390 L100 -160 Q0 -140 -100 -160 Z",o.shirt);
  if(o.tie){path(body,"M-45 -415 L0 -350 L45 -415","#fff");path(body,"M0 -385 l-22 30 22 120 22 -120 z",o.tie)}
  if(o.military){path(body,"M-100 -240 h200","none",{stroke:"#5a3a1c","stroke-width":26});for(const y of[-330,-290])circ(body,28,y,9,"#d9a520");rect(body,-135,-412,70,26,"#d9a520",8);rect(body,65,-412,70,26,"#d9a520",8)}
  const arm=side=>{const x=side*90, up=el(body,"g");
    const seg=(g,y1,y2,cap)=>{path(g,`M${x} ${y1} L${x} ${y2}`,"none",{"stroke-width":56,"stroke-linecap":cap});path(g,`M${x} ${y1} L${x} ${y2}`,"none",{stroke:o.shirt,"stroke-width":42})};
    seg(up,-378,-290,"round"); const fore=el(up,"g"); seg(fore,-283,-222,"butt"); circ(fore,x,-205,27,o.skin);
    const a={up,fore,side,x}; gsap.set(up,{rotation:-side*14,svgOrigin:`${x} -378`}); gsap.set(fore,{rotation:-side*6,svgOrigin:`${x} -290`}); return a};
  const L=arm(-1), R=arm(1);
  const head=el(body,"g");
  if(o.hair==="bun"){circ(head,80,-500,52,o.hairC)}
  if(o.hair==="long") path(head,"M-125 -530 Q-150 -360 -80 -380 L80 -380 Q150 -360 125 -530 Z",o.hairC);
  circ(head,-112,-515,26,o.skin);circ(head,112,-515,26,o.skin);
  path(head,"M-112 -560 Q-115 -420 0 -412 Q115 -420 112 -560 Q105 -650 0 -652 Q-105 -650 -112 -560 Z",o.skin);
  if(o.hair==="slick") path(head,"M-115 -550 Q-135 -690 15 -685 Q135 -680 115 -550 Q95 -625 30 -625 Q-30 -590 -115 -550 Z",o.hairC);
  if(o.hair==="bun"||o.hair==="long") path(head,"M-115 -540 Q-125 -672 5 -668 Q128 -672 115 -540 Q70 -625 15 -630 Q-40 -570 -115 -540 Z",o.hairC);
  if(o.hair==="short") path(head,"M-114 -555 Q-125 -670 0 -668 Q125 -670 114 -555 Q60 -615 0 -605 Q-60 -600 -114 -555 Z",o.hairC);
  if(o.helmet){path(head,"M-130 -585 Q-120 -700 0 -700 Q120 -700 130 -585 Z","#f2b21b");rect(head,-148,-595,296,28,"#f2b21b",14)}
  if(o.boina){path(head,"M-135 -600 Q-110 -690 20 -680 Q150 -665 120 -600 Z","#8c2f2f")}
  const eyes=el(head,"g"); for(const x of[-44,44]){circ(eyes,x,-540,13,O,{stroke:"none"})}
  const brows=el(head,"g"); path(brows,o.angry?"M-70 -588 l50 18 M70 -588 l-50 18":"M-68 -576 q24 -14 48 0 M20 -576 q24 -14 48 0","none");
  if(o.glasses){circ(head,-44,-540,32,"none");circ(head,44,-540,32,"none");path(head,"M-12 -540 h24","none")}
  path(head,"M0 -528 q14 26 -4 34","none",{"stroke-width":5});
  circ(head,-72,-488,17,"#e8837055",{stroke:"none"});circ(head,72,-488,17,"#e8837055",{stroke:"none"});
  if(o.mustache) path(head,"M-42 -478 q42 -26 84 0 q-42 14 -84 0",o.hairC,{"stroke-width":4});
  const mouth=el(head,"g",{transform:"translate(0 -455)"});
  const smile=path(mouth,o.sad?"M-32 10 q32 -26 64 0":"M-36 -4 q36 34 72 0","none");
  const open=el(mouth,"g",{opacity:0}); el(open,"ellipse",{cx:0,cy:4,rx:27,ry:24,fill:"#5b1f1f",...st,"stroke-width":5}); el(open,"ellipse",{cx:0,cy:17,rx:15,ry:7,fill:"#e07070"});
  const c={pos,body,head,L,R,eyes,smile,open}; people.push(c); return c;
}
const skin=["#f1c39b","#d9a075","#b97a52"];
const perKw={skin:skin[0],shirt:"#8a8f5a",pants:"#6f7446",hair:"slick",hairC:"#1d1a18",military:true};
const evaKw={skin:skin[0],shirt:"#4a6fa5",dress:true,hair:"bun",hairC:"#e7c15f",pants:skin[0]};
const narrKw={skin:skin[1],shirt:"#2f8f83",hair:"short",hairC:"#4a2f1d"};
// escenarios
const flag=(g,x,y,c,icon)=>{const f=el(g,"g");path(f,`M${x} ${y+420} V${y}`,"none",{"stroke-width":16});const cl=el(f,"g");path(cl,`M${x} ${y} q60 -30 120 0 t120 0 v160 q-60 30 -120 0 t-120 0 z`,c);el(cl,"text",{x:x+120,y:y+115,"font-size":100},icon);return {f,cl}};
const scenes=S.map(()=>el(art,"g",{opacity:0}));
const room=(g,wall,floor)=>{rect(g,-20,-20,1120,1960,wall,0,{stroke:"none"});rect(g,-20,1420,1120,520,floor,0)};
const sign=(g,x,y,w,txt,size=60)=>{const s=el(g,"g");rect(s,x-w/2,y-70,w,110,"#fffaf0",24);el(s,"text",{x,y:y+6,"font-size":size},txt);return s};
let A={};
// 1 la mesa dividida
{const g=scenes[0];room(g,"#f0c98f","#a8673c"); A.a=char(g,{x:270,y:1360,skin:skin[0],shirt:"#4a6fa5",hair:"short",hairC:"#999",mustache:true,angry:true});
 A.b=char(g,{x:810,y:1360,skin:skin[1],shirt:"#b5503c",hair:"long",hairC:"#5a2e1a",angry:true});
 rect(g,90,1120,900,70,"#8b5a2b");rect(g,150,1190,40,260,"#8b5a2b",6);rect(g,890,1190,40,260,"#8b5a2b",6);
 for(const x of[300,540,780]){el(g,"ellipse",{cx:x,cy:1120,rx:80,ry:18,fill:"#fff",...st})}
 A.b1=sign(g,300,640,330,"¡Sí!",70);A.b2=sign(g,790,560,330,"¡No!",70)}
// 2 aparece Perón
{const g=scenes[1];room(g,"#a9c7dd","#8b8f99");for(let i=0;i<7;i++)rect(g,30+i*150,900-(i*83)%260,130,620+(i*83)%260,"#c9bda6",6);
 rect(g,-20,1420,1120,520,"#7d7468",0);A.p=char(g,{x:540,y:1500,sc:1.25,...perKw});A.y=sign(g,540,520,420,"1945",90)}
// 3 las tres banderas
{const g=scenes[2];room(g,"#bfe0ef","#7aa35a");A.f=[flag(g,110,620,"#e86a5a","⚖"),flag(g,420,520,"#f2b21b","⚙"),flag(g,730,620,"#6aa6e0","★")];
 A.p3=char(g,{x:540,y:1500,...perKw})}
// 4 los seguidores
{const g=scenes[3];room(g,"#ffd98a","#b9784a");circ(g,540,560,170,"#fff2b8",{stroke:"none"});
 A.w=char(g,{x:250,y:1430,skin:skin[2],shirt:"#3b6ea8",hair:"short",hairC:"#222",helmet:true});
 A.e=char(g,{x:790,y:1430,...evaKw});
 A.k=char(g,{x:540,y:1520,sc:.62,skin:skin[1],shirt:"#e86a5a",hair:"short",hairC:"#3a2416"});
 const urn=el(g,"g");rect(urn,455,800,170,150,"#fffaf0",14);path(urn,"M500 830 h80","none",{"stroke-width":12});A.vote=rect(urn,505,720,70,90,"#fff",6);A.urn=urn}
// 5 los críticos
{const g=scenes[4];room(g,"#8f9bb0","#5d6270");
 A.c1=char(g,{x:290,y:1440,skin:skin[0],shirt:"#4d4d57",tie:"#8c2f2f",hair:"short",hairC:"#777",glasses:true,sad:true});
 A.c2=char(g,{x:790,y:1440,skin:skin[1],shirt:"#6b5a78",dress:true,hair:"long",hairC:"#2a1a10",sad:true,pants:skin[1]});
 A.news=el(g,"g");rect(A.news,130,1050,330,240,"#fffaf0",8);el(A.news,"text",{x:295,y:1110,"font-size":52,class:"big"},"DIARIO");for(const y of[1150,1190,1230])path(A.news,`M165 ${y} h260`,"none",{"stroke-width":8});
 A.x=path(g,"M150 1060 L440 1280 M440 1060 L150 1280","none",{stroke:"#c0392b","stroke-width":30});
 A.coins=el(g,"g");for(let i=0;i<6;i++)el(A.coins,"ellipse",{cx:540,cy:760-i*36,rx:80,ry:24,fill:"#f2b21b",...st})}
// 6 dos rumbos
{const g=scenes[5];room(g,"#e6d3f0","#8a6f9e");
 A.d1=char(g,{x:300,y:1440,skin:skin[0],shirt:"#2f4a7a",tie:"#e0b020",hair:"slick",hairC:"#3a3a3a"});
 A.d2=char(g,{x:780,y:1440,skin:skin[1],shirt:"#8c2f4a",dress:true,hair:"long",hairC:"#3a1d10",pants:skin[1]});
 A.ar1=path(g,"M420 600 H150 M220 530 L150 600 L220 670","none",{stroke:"#2f4a7a","stroke-width":38});
 A.ar2=path(g,"M660 600 H930 M860 530 L930 600 L860 670","none",{stroke:"#8c2f4a","stroke-width":38})}
// 7 mañana
{const g=scenes[6];room(g,"#f3c7a0","#9c5f3f");A.cal=el(g,"g");rect(A.cal,340,460,400,420,"#fffaf0",30);rect(A.cal,340,460,400,110,"#e86a5a",30);
 el(A.cal,"text",{x:540,y:540,"font-size":58},"MAÑANA");el(A.cal,"text",{x:540,y:800,"font-size":200,class:"big"},"2")}
// narrador con mate, siempre presente
const nPos=el(art,"g"); const N=char(nPos,{x:0,y:0,...narrKw});
{gsap.set(N.R.up,{rotation:-28}); gsap.set(N.R.fore,{rotation:-82});
 const mate=el(N.R.fore,"g",{transform:`translate(${N.R.x} -205) rotate(110)`});
 path(mate,"M-30 -28 q-8 72 30 74 q38 -2 30 -74 z","#7a4a22");path(mate,"M8 -28 l28 -72","none",{stroke:"#c8c8c8","stroke-width":13});circ(mate,0,14,20,narrKw.skin)}
gsap.set(nPos,{x:200,y:1880,scale:.62,svgOrigin:"0 0"});
// título de la serie
const tag=el(art,"g");rect(tag,250,190,580,86,"#2b2118",43,{stroke:"none"});el(tag,"text",{x:540,y:247,"font-size":40,style:"fill:#fff"},"PERONISMO · EP. __NUM__");
const tl=gsap.timeline({paused:true});
const s=S.map(x=>x.s), D=S.map(x=>x.d);
scenes.forEach((g,i)=>{tl.set(g,{opacity:1},s[i]); if(i<6) tl.set(g,{opacity:0},s[i+1]); tl.fromTo(g,{scale:1.12,svgOrigin:"540 1100"},{scale:1,duration:.7,ease:"power3.out",immediateRender:false},s[i])});
// narrador: grande al principio y al final, en la esquina en el medio
tl.to(nPos,{x:200,y:1880,scale:.62,duration:.6,ease:"power2.inOut"},s[1]); tl.to(nPos,{x:540,y:1820,scale:1,duration:.7,ease:"power3.out"},s[6]);
// boca al ritmo de la voz
S.forEach(sc=>{sc.m.forEach((v,j)=>{const t=sc.s+j/12;tl.set(N.open,{opacity:v>.12?1:0,scaleY:Math.max(.25,v),svgOrigin:"0 0"},t);tl.set(N.smile,{opacity:v>.12?0:1},t)});
  tl.set(N.open,{opacity:0},sc.s+sc.a);tl.set(N.smile,{opacity:1},sc.s+sc.a)});
// parpadeo, respiración y cabeceo de todos
people.forEach((c,i)=>{gsap.set(c.eyes,{svgOrigin:"0 -540"});
  for(let t=1+(i*.73)%2.3;t<TOTAL-.3;t+=2.6+(i*.41)%1.4){tl.to(c.eyes,{scaleY:.1,duration:.07},t).to(c.eyes,{scaleY:1,duration:.09},t+.09)}
  for(let t=(i*.3)%1,n=0;t<TOTAL-1;t+=1,n++){tl.to(c.body,{y:n%2?0:-9,duration:1,ease:"sine.inOut"},t);tl.to(c.head,{rotation:n%2?-2.5:2.5,svgOrigin:"0 -420",duration:1,ease:"sine.inOut"},t)}});
// gesto: el codo sale hacia afuera y el antebrazo se mueve, sin cruzar la cabeza
const wave=(arm,_,from,to,ang,p=.4)=>{const up=Math.min(70,ang*.55), k=arm.side, o1=`${arm.x} -378`, o2=`${arm.x} -290`;
  tl.to(arm.up,{rotation:-k*up,svgOrigin:o1,duration:.35,ease:"power2.out"},from); tl.to(arm.fore,{rotation:-k*85,svgOrigin:o2,duration:.35},from);
  for(let t=from+.35,n=0;t<to-p-.4;t+=p,n++) tl.to(arm.fore,{rotation:-k*(n%2?80:108),svgOrigin:o2,duration:p,ease:"sine.inOut"},t);
  if(to<TOTAL){tl.to(arm.up,{rotation:-k*14,svgOrigin:o1,duration:.3},to-.35); tl.to(arm.fore,{rotation:-k*6,svgOrigin:o2,duration:.3},to-.35)}};
const pop=(o,t)=>tl.from(o,{opacity:0,scale:0,transformOrigin:"center",duration:.45,ease:"back.out(1.8)"},t);
wave(A.a.R,-1,0,s[1],110,.3); wave(A.b.L,1,.25,s[1],120,.35); pop(A.b1,s[0]+.8); pop(A.b2,s[0]+1.7);
tl.from(A.p.pos,{opacity:0,duration:.2},s[1]); wave(A.p.R,-1,s[1]+1,s[2],140,.5); wave(A.p.L,1,s[1]+2.5,s[2],50,.5); pop(A.y,s[1]+D[1]*.35);
A.f.forEach((f,i)=>{const t=s[2]+D[2]*(.25+i*.22);tl.from(f.f,{opacity:0,y:500,duration:.6,ease:"back.out(1.4)"},t);for(let q=t,n=0;q<s[3]-.6;q+=.6,n++)tl.to(f.cl,{skewY:n%2?-3:3,svgOrigin:`${[110,420,730][i]} ${[620,520,620][i]}`,duration:.6},q)});
wave(A.p3.R,-1,s[2]+.5,s[3],60,.6);
wave(A.w.L,1,s[3]+.3,s[4],145,.4); wave(A.e.R,-1,s[3]+.8,s[4],130,.55); wave(A.k.L,1,s[3],s[4],150,.3); wave(A.k.R,-1,s[3],s[4],150,.3);
pop(A.urn,s[3]+D[3]*.4); tl.to(A.vote,{y:110,duration:.6,ease:"power2.in"},s[3]+D[3]*.6); tl.set(A.vote,{opacity:0},s[3]+D[3]*.6+.6);
pop(A.news,s[4]+.5); pop(A.x,s[4]+D[4]*.45); pop(A.coins,s[4]+D[4]*.72); wave(A.c1.R,-1,s[4]+1,s[5],40,.45); wave(A.c2.L,1,s[4]+D[4]*.6,s[5],100,.4);
pop(A.ar1,s[5]+D[5]*.35); pop(A.ar2,s[5]+D[5]*.5); wave(A.d1.L,1,s[5]+.6,s[6],90,.5); wave(A.d2.R,-1,s[5]+1,s[6],90,.5);
pop(A.cal,s[6]+D[6]*.5); wave(N.L,1,s[6]+D[6]*.55,TOTAL,140,.3);
window.__timelines=window.__timelines||{};window.__timelines.main=tl;
</script></body></html>
