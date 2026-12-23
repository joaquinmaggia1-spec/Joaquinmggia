let A={};
const items=(g,n,fn)=>[...Array(n)].map((_,i)=>fn(el(el(g,"g"),"g"),i));
const meat=(g,x,y,sc=1)=>{const m=el(el(g,"g",{transform:`translate(${x} ${y}) scale(${sc})`}),"g");path(m,"M-150 -20 C-140 -110 40 -110 130 -70 C200 -30 170 70 60 80 C-60 100 -170 70 -150 -20 Z","#c4625a");path(m,"M-90 -40 q50 30 100 0 t80 20 M-80 30 q60 -20 120 10","none",{stroke:"#f4c9bd","stroke-width":14});return m};
const can=(g,x,y,sc=1)=>{const c=el(el(g,"g",{transform:`translate(${x} ${y}) scale(${sc})`}),"g");rect(c,-60,-110,120,220,"#d9a520",22);rect(c,-60,-40,120,80,"#fffaf0",0);el(c,"text",{x:0,y:12,"font-size":34},"CERVEZA");rect(c,-42,-126,84,18,"#bbb",6);return c};
const onion=(g,x,y,sc=1)=>{const o=el(el(g,"g",{transform:`translate(${x} ${y}) scale(${sc})`}),"g");path(o,"M0 -75 C30 -45 75 -25 70 20 C65 75 -65 75 -70 20 C-75 -25 -30 -45 0 -75 Z","#c98ab8");path(o,"M0 -75 C-30 -20 -30 30 -12 62 M0 -75 C30 -20 30 30 12 62","none",{"stroke-width":4});return o};
const garlic=(g,x,y)=>{const a=el(el(g,"g",{transform:`translate(${x} ${y})`}),"g");path(a,"M0 -45 C10 -15 35 0 28 28 C20 55 -20 55 -28 28 C-35 0 -10 -15 0 -45 Z","#fffaf0");return a};
const pepper=(g,x,y,c)=>{const p=el(el(g,"g",{transform:`translate(${x} ${y})`}),"g");path(p,"M-70 -50 C-30 -75 -15 -50 0 -55 C15 -50 30 -75 70 -50 C95 0 70 90 35 90 C15 90 10 75 0 75 C-10 75 -15 90 -35 90 C-70 90 -95 0 -70 -50 Z",c);path(p,"M0 -55 q-4 -35 22 -50","none",{stroke:"#3f6b2a","stroke-width":18});return p};
const jar=(g,x,y,c,t)=>{const j=el(el(g,"g",{transform:`translate(${x} ${y})`}),"g");rect(j,-90,-90,180,220,"#fffaf0",24);rect(j,-90,-20,180,90,c,0);rect(j,-70,-130,140,44,"#8b5a2b",10);el(j,"text",{x:0,y:175,"font-size":38},t);return j};
const chef=(g,x,y,sc=1)=>{const c=char(g,{x,y,sc,skin:skin[1],shirt:"#fffaf0",pants:"#33333a",hair:"short",hairC:"#2a1a10",mustache:true});
  path(c.head,"M-90 -630 C-170 -650 -150 -760 -60 -730 C-50 -800 60 -800 65 -730 C150 -760 170 -650 90 -630 Z","#fff");rect(c.head,-92,-640,184,50,"#fff",8);return c};
const pot=(g,x,y)=>{const p=el(g,"g");path(p,`M${x-300} ${y} h600 l-30 300 h-540 z`,"#4a4f5a");rect(p,x-330,y-30,660,50,"#6b7280",20);for(const s of[-1,1])rect(p,x+s*350-40,y+40,80,40,"#33363d",12);return p};
const flames=(g,x,y)=>[...Array(7)].map((_,i)=>{const f=el(el(g,"g",{transform:`translate(${x-240+i*80} ${y})`}),"g");path(f,"M0 -80 C35 -40 40 -5 0 0 C-40 -5 -35 -40 0 -80 Z","#f2891b");path(f,"M0 -40 C15 -18 16 -3 0 0 C-16 -3 -15 -18 0 -40 Z","#ffd23f",{stroke:"none"});return f});
const steam=(g,x,y)=>[...Array(5)].map((_,i)=>path(g,`M${x-200+i*100} ${y} q-40 -50 0 -100 t0 -100`,"none",{stroke:"#fff","stroke-width":18,opacity:0}));
const rnd=i=>{const x=Math.sin(i*91.7+13.1)*43758.5453; return x-Math.floor(x)};
const hebra=(g,i,cx,cy,rx,ry)=>{const a=rnd(i)*6.283, r=Math.sqrt(rnd(i+500)), x=cx+Math.cos(a)*r*rx, y=cy+Math.sin(a)*r*ry, an=rnd(i+900)*3.1416, L=34+rnd(i+77)*30;
  const dx=Math.cos(an)*L, dy=Math.sin(an)*L*.45, d=`M${x-dx} ${y-dy} Q${x+dy*.8} ${y-dx*.35} ${x+dx} ${y+dy}`, q=el(g,"g");
  path(q,d,"none",{"stroke-width":22}); path(q,d,"none",{stroke:["#b5604a","#d98a6a","#9c4a3a","#e3a184"][i%4],"stroke-width":13}); return q};
{const g=scenes[0];room(g,"#f6d79a","#8a5a3a");A.c0=chef(g,540,1470,1.15);A.m0=sign(g,540,640,760,"Para desmenuzar",62)}
{const g=scenes[1];room(g,"#cfe3d4","#8a5a3a");rect(g,100,1040,880,80,"#b07a48",20);A.b=[meat(g,320,960,1.15),meat(g,740,960,1.15)];A.l=[can(g,400,1290),can(g,680,1290)];A.q1=sign(g,540,620,620,"2 bondiolas + 2 latas",52)}
{const g=scenes[2];room(g,"#e9d6f0","#8a5a3a");A.o=[onion(g,320,850,1.4),onion(g,520,850,1.4)];A.g=[garlic(g,300,1150),garlic(g,420,1150),garlic(g,540,1150)];
 A.pm=meat(g,830,1000,.8);A.q2=sign(g,540,620,760,"Cada una: 2 cebollas, 3 ajos",48)}
{const g=scenes[3];room(g,"#bfe0ef","#8a5a3a");A.p=[pepper(g,260,950,"#d9362b"),pepper(g,540,950,"#f2c230"),pepper(g,820,950,"#3f8a3a")];A.q3=sign(g,540,620,760,"1 de cada color",58);A.q3b=sign(g,540,1240,620,"½ para cada bondiola",48)}
{const g=scenes[4];room(g,"#f3e3c3","#8a5a3a");A.j=[jar(g,310,760,"#6f8a3a","Orégano"),jar(g,770,760,"#b5503c","Condimento"),jar(g,310,1140,"#4d7a52","Romero"),jar(g,770,1140,"#8fa34a","Laurel")]}
{const g=scenes[5];room(g,"#f6d79a","#8a5a3a");rect(g,90,1120,900,90,"#d9a86a",24);A.bits=items(g,36,(b,i)=>{rect(b,200+(i%12)*62,1040+Math.floor(i/12)*34,30,26,["#d9362b","#f2c230","#3f8a3a","#c98ab8"][i%4],6);return b});
 A.kn=el(g,"g");path(A.kn,"M300 830 h330 q10 80 -70 100 h-260 z","#d9dde3");rect(A.kn,630,830,170,50,"#4a2f1d",14);A.on5=onion(g,230,940)}
{const g=scenes[6];room(g,"#cfe3d4","#8a5a3a");A.pot6=pot(g,540,1100);A.in=[meat(g,420,700,.9),meat(g,680,640,.9),onion(g,300,720,.8),pepper(g,820,740,"#d9362b"),garlic(g,560,760),pepper(g,200,600,"#3f8a3a")]}
{const g=scenes[7];room(g,"#f6d79a","#8a5a3a");pot(g,540,1100);A.m7=[meat(g,420,1070,.9),meat(g,680,1060,.9)];A.pour=path(g,"M560 760 q-40 150 -30 330","none",{stroke:"#e8a81e","stroke-width":46});
 A.can=el(g,"g");const c=can(A.can,0,0,1.3);gsap.set(A.can,{x:660,y:720,rotation:-115,svgOrigin:"0 0"});A.st7=steam(g,540,1050)}
{const g=scenes[8];room(g,"#e6b98a","#6b4530");A.fl=flames(g,540,1420);pot(g,540,1020);A.st8=steam(g,540,960);A.q8=sign(g,540,620,520,"FUEGO MEDIO",64)}
{const g=scenes[9];room(g,"#f3c7a0","#8a5a3a");el(g,"ellipse",{cx:540,cy:1150,rx:420,ry:110,fill:"#fffaf0",...st});A.whole=meat(g,540,1070,1.8);
 A.sh=[...Array(90)].map((_,i)=>hebra(g,i,540,1090,270,75));
 const fork=s=>{const f=el(g,"g");const x=540+s*240;path(f,`M${x} 700 v250 M${x-40} 950 v100 M${x} 950 v100 M${x+40} 950 v100 M${x-40} 950 h80`,"none",{stroke:"#9aa0aa","stroke-width":22});return f};A.fk=[fork(-1),fork(1)]}
{const g=scenes[10];room(g,"#ffd98a","#8a5a3a");A.c10=chef(g,540,1330,.95);rect(g,220,1210,640,240,"#b07a48",20);el(g,"ellipse",{cx:540,cy:1210,rx:250,ry:60,fill:"#fffaf0",...st});for(let i=0;i<60;i++)hebra(g,i+200,540,1185,165,42);A.ok=sign(g,540,610,560,"Guardá la receta",58)}
//---TIEMPOS---
const drop=(o,t)=>tl.from(o,{y:-500,opacity:0,duration:.45,ease:"back.out(1.3)"},t);
wave(A.c0.R,1,s[0]+.2,s[1],110,.3); pop(A.m0,s[0]+D[0]*.45);
pop(A.q1,s[1]+.2); A.b.forEach((o,i)=>drop(o,s[1]+.3+i*.25)); A.l.forEach((o,i)=>drop(o,s[1]+D[1]*.55+i*.25));
pop(A.q2,s[2]+.2); pop(A.pm,s[2]+.2); A.o.forEach((o,i)=>drop(o,s[2]+D[2]*.35+i*.2)); A.g.forEach((o,i)=>drop(o,s[2]+D[2]*.65+i*.15));
pop(A.q3,s[3]+.2); A.p.forEach((o,i)=>drop(o,s[3]+.25+i*.25)); pop(A.q3b,s[3]+D[3]*.6);
A.j.forEach((o,i)=>pop(o,s[4]+.15+i*D[4]*.2));
for(let t=s[5]+.1,n=0;t<s[6]-.3;t+=.14,n++) tl.to(A.kn,{y:n%2?0:110,x:n*9,duration:.14},t);
A.bits.forEach((b,i)=>{gsap.set(b,{opacity:0});tl.set(b,{opacity:1},s[5]+.2+i*(D[5]-.5)/36)});
A.in.forEach((o,i)=>tl.to(o,{y:520,x:"+=0",opacity:0,duration:.6,ease:"power2.in"},s[6]+.2+i*D[6]*.12));
tl.from(A.can,{x:1200,duration:.4,ease:"power3.out"},s[7]); tl.from(A.pour,{opacity:0,duration:.15},s[7]+.5); tl.to(A.pour,{opacity:0,duration:.2},s[7]+D[7]*.7);
const vapor=(arr,from,to)=>arr.forEach((p,i)=>{for(let t=from+i*.18;t<to-.8;t+=1) tl.fromTo(p,{opacity:.85,y:30},{opacity:0,y:-160,duration:.95,ease:"none",immediateRender:false},t)});
vapor(A.st7,s[7]+D[7]*.55,s[8]+.5); vapor(A.st8,s[8],s[9]+.3);
A.fl.forEach((f,i)=>{for(let t=s[8]+(i%3)*.06,n=0;t<s[9]-.2;t+=.18,n++) tl.to(f,{scaleY:n%2?1:.65,svgOrigin:"0 0",duration:.18},t)}); pop(A.q8,s[8]+.3);
A.sh.forEach(o=>gsap.set(o,{opacity:0})); A.fk.forEach((f,i)=>{for(let t=s[9]+.3,n=0;t<s[10]-.4;t+=.25,n++) tl.to(f,{x:(i?-1:1)*(n%2?20:150),duration:.25},t)});
tl.to(A.whole,{opacity:0,duration:.5},s[9]+D[9]*.35); A.sh.forEach((o,i)=>tl.set(o,{opacity:1},s[9]+D[9]*.35+i*.015));
pop(A.ok,s[10]+.4); wave(A.c10.L,1,s[10]+.1,TOTAL,130,.3); tl.set(nPos,{opacity:0},s[10]);
