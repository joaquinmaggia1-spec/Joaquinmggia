let A={};
const fran={skin:skin[0],shirt:"#4a78b0",dress:true,hair:"long",hairC:"#3a2416",pants:skin[0]};
const rob={skin:skin[0],shirt:"#b59a6a",pants:"#4a5a6a",hair:"short",hairC:"#b9b3a8"};
const heart=(g,x,y,sc=1)=>{const h=el(el(g,"g",{transform:`translate(${x} ${y}) scale(${sc})`}),"g");path(h,"M0 40 C-90 -20 -60 -90 0 -45 C60 -90 90 -20 0 40 Z","#d9455a");return h};
const truck=(g,x,y,c)=>{const t=el(el(g,"g",{transform:`translate(${x} ${y})`}),"g");rect(t,-200,-110,250,110,c,18);path(t,"M50 0 V-190 H150 L215 -100 V0 Z",c);path(t,"M75 -170 H140 L185 -105 H75 Z","#cfe8f5");for(const wx of[-130,140]){circ(t,wx,5,52,"#2b2118");circ(t,wx,5,20,"#bbb")}return t};
const bridge=(g,y)=>{rect(g,-20,y+260,1120,240,"#5b9bd5",0);for(const x of[190,850])rect(g,x,y+200,50,180,"#7a5030",4);
 rect(g,110,y-40,860,260,"#a8352f",6);path(g,`M70 ${y-30} L540 ${y-220} L1010 ${y-30} Z`,"#6d2520");rect(g,400,y+20,280,200,"#3a2418",4);
 for(const x of[170,280,740,850])rect(g,x,y+40,70,80,"#f3e3c3",4)};
const petals=(g,x,y)=>[...Array(16)].map((_,i)=>el(g,"circle",{cx:x,cy:y,r:9+(i%3)*4,fill:"#8b8680",opacity:0}));
// 1 los diarios
{const g=scenes[0];room(g,"#c9a982","#7a5a3a");rect(g,720,620,230,270,"#fff2c4",10);path(g,"M835 620 v270 M720 755 h230","none");
 A.h=char(g,{x:280,y:1440,skin:skin[0],shirt:"#4d6b4d",hair:"short",hairC:"#7a5a3a"});
 A.j=char(g,{x:800,y:1440,skin:skin[0],shirt:"#8c4a6a",dress:true,hair:"bun",hairC:"#8a5a2a",pants:skin[0]});
 A.book=el(g,"g");rect(A.book,420,1060,240,190,"#7a2f2f",14);path(A.book,"M540 1060 v190","none");el(A.book,"text",{x:540,y:1035,"font-size":54},"DIARIOS")}
// 2 la feria
{const g=scenes[1];room(g,"#bfe0ef","#8aa34a");rect(g,110,760,330,320,"#fffaf0",6);path(g,"M80 770 L275 610 L470 770 Z","#8c2f2f");rect(g,240,920,80,160,"#7a5030",4);
 A.sign=sign(g,760,600,420,"Iowa · 1965",60);A.f2=char(g,{x:280,y:1450,sc:.9,...fran});A.t2=truck(g,720,1380,"#3f7f5f")}
// 3 llega Robert
{const g=scenes[2];room(g,"#f5d9a0","#a98a52");circ(g,850,620,100,"#fff2b8",{stroke:"none"});A.t3=truck(g,230,1180,"#4a7a8a");
 A.r3=char(g,{x:700,y:1450,...rob});A.cam=el(A.r3.body,"g");rect(A.cam,-60,-330,120,80,"#2b2b2b",12);circ(A.cam,0,-290,26,"#9ad0f0");path(A.cam,"M-60 -320 L-70 -400 M60 -320 L70 -400","none");
 A.flash=el(g,"rect",{x:0,y:0,width:1080,height:1920,fill:"#fff",opacity:0})}
// 4 el puente
{const g=scenes[3];room(g,"#bfe0ef","#7aa35a");bridge(g,820);A.f4=char(g,{x:300,y:1520,sc:.8,...fran});A.r4=char(g,{x:760,y:1520,sc:.8,...rob});A.s4=sign(g,540,560,480,"Puente Roseman",58)}
// 5 cena y baile
{const g=scenes[4];room(g,"#5a3f5f","#6b4530");rect(g,380,620,320,300,"#2b2d52",12);circ(g,610,700,45,"#fffaf0",{stroke:"none"});
 A.f5=char(g,{x:390,y:1450,...fran});A.r5=char(g,{x:690,y:1450,...rob});A.hs=[heart(g,300,720,1.1),heart(g,800,660,.9),heart(g,540,520,1.4)]}
// 6 la valija
{const g=scenes[5];room(g,"#d8c3a5","#8a6a4e");A.f6=char(g,{x:540,y:1450,...fran,sad:true});A.r6=char(g,{x:170,y:1450,sc:.85,...rob,sad:true});
 A.bag=el(g,"g");rect(A.bag,650,1290,210,150,"#8b5a2b",18);path(A.bag,"M715 1290 v-35 h80 v35","none");
 A.fam=el(g,"g");sign(A.fam,830,640,330,"Su familia",54)}
// 7 la lluvia
{const g=scenes[6];room(g,"#6b7688","#40444f");rect(g,880,620,110,300,"#2b2b2b",30);A.red=circ(g,935,680,34,"#ff4d4d");circ(g,935,770,34,"#4a4a4a");circ(g,935,860,34,"#4a4a4a");rect(g,920,920,30,500,"#2b2b2b",4);
 A.t7=truck(g,330,1000,"#4a7a8a");
 const cab=el(g,"g");rect(cab,120,1090,840,640,"#3f7f5f",50);rect(cab,190,1140,700,260,"#cfe8f5",30);A.f7=char(cab,{x:540,y:1700,sc:.8,...fran,sad:true});rect(cab,120,1400,840,330,"#3f7f5f",20);for(const wx of[280,800]){circ(cab,wx,1730,90,"#2b2118");circ(cab,wx,1730,34,"#bbb")}
 A.handle=el(g,"g");rect(A.handle,740,1440,150,40,"#d9d9d9",20);A.hand=circ(A.handle,760,1470,38,skin[0]);
 A.rain=[...Array(70)].map((_,i)=>path(g,`M${(i*149)%1100} ${460+(i*97)%1000} l-14 50`,"none",{stroke:"#cfe0ff","stroke-width":5}))}
// 8 las cenizas
{const g=scenes[7];room(g,"#f2b880","#7a8a5a");circ(g,540,760,190,"#ffdc8a",{stroke:"none"});bridge(g,1000);A.pet=petals(g,540,960)}
// 9 pregunta
{const g=scenes[8];room(g,"#f3c7a0","#9c5f3f");A.q=el(g,"g");el(A.q,"text",{x:540,y:860,"font-size":380,class:"big",style:"fill:#8c2f2f"},"?")}
//---TIEMPOS---
pop(A.book,s[0]+.6); wave(A.j.R,1,s[0]+D[0]*.55,s[1],70,.5);
pop(A.sign,s[1]+.3); tl.to(A.t2,{x:620,duration:2,ease:"power2.in"},s[1]+D[1]*.5); wave(A.f2.L,1,s[1]+D[1]*.45,s[2],120,.4);
tl.from(A.t3,{x:-500,duration:1.4,ease:"power2.out"},s[2]); tl.from(A.r3.pos,{opacity:0,duration:.3},s[2]+1); [.55,.75].forEach(f=>{tl.to(A.flash,{opacity:.85,duration:.06},s[2]+D[2]*f);tl.to(A.flash,{opacity:0,duration:.25},s[2]+D[2]*f+.07)});
pop(A.s4,s[3]+.4); wave(A.f4.R,1,s[3]+.5,s[4],100,.5);
tl.to(A.f5.pos,{x:"+=50",duration:1.5},s[4]+1); tl.to(A.r5.pos,{x:"-=50",duration:1.5},s[4]+1);
for(let t=s[4]+2.4,n=0;t<s[5]-.8;t+=.6,n++){[A.f5,A.r5].forEach(c=>tl.to(c.body,{rotation:n%2?-5:5,svgOrigin:"0 0",duration:.55,ease:"sine.inOut"},t))}
A.hs.forEach((h,i)=>pop(h,s[4]+D[4]*(.45+i*.15)));
wave(A.r6.R,1,s[5]+.3,s[5]+D[5]*.45,80,.5); pop(A.bag,s[5]+D[5]*.35); pop(A.fam,s[5]+D[5]*.65); tl.to(A.r6.pos,{x:"-=320",opacity:0,duration:1.2},s[5]+D[5]*.72);
A.rain.forEach((r,i)=>{for(let t=s[6]+(i%10)*.05;t<s[7]-.6;t+=.55) tl.fromTo(r,{y:-60},{y:200,duration:.5,ease:"none",immediateRender:false},t)});
tl.to(A.hand,{x:30,duration:.5},s[6]+D[6]*.4); tl.to(A.handle,{y:14,duration:.25,yoyo:true,repeat:3},s[6]+D[6]*.55); tl.to(A.t7,{x:700,duration:D[6]*.2,ease:"power2.in"},s[6]+D[6]*.75); tl.to(A.hand,{y:110,opacity:0,duration:.6},s[6]+D[6]*.86);
A.pet.forEach((p,i)=>{const t=s[7]+D[7]*.3+i*.12; tl.fromTo(p,{opacity:.9,x:0,y:0},{opacity:0,x:-420+i*56,y:-260-(i*37)%180,duration:2.6,ease:"power1.out",immediateRender:false},t)});
pop(A.q,s[8]+.4);
