let A={};
const cow=(g,x,y,sc=1)=>{const c=el(el(g,"g",{transform:`translate(${x} ${y}) scale(${sc})`}),"g");
  for(const lx of[-90,-40,50,100]) rect(c,lx,30,26,90,"#fffaf0",8);
  rect(c,-120,-70,250,130,"#fffaf0",60);circ(c,-20,-20,34,"#3a2a20",{stroke:"none"});circ(c,70,10,26,"#3a2a20",{stroke:"none"});
  rect(c,95,-135,110,110,"#fffaf0",40);circ(c,132,-90,9,O);circ(c,172,-90,9,O);rect(c,118,-62,70,38,"#e8a0a0",18);return c};
const ship=(g,x,y)=>{const b=el(g,"g");path(b,`M${x-150} ${y} h300 l-45 90 h-210 z`,"#8c2f2f");rect(b,x-60,y-80,130,80,"#fffaf0",10);rect(b,x+5,y-150,40,70,"#3a3a3a",6);return b};
const factory=(g,x,y)=>{rect(g,x,y,220,240,"#b5503c",4);path(g,`M${x} ${y} l70 -60 v60 l80 -60 v60 l70 -60 v60`,"#b5503c");rect(g,x+170,y-190,40,150,"#6d6d72",4);
  for(let i=0;i<3;i++) rect(g,x+28+i*65,y+80,40,50,"#ffd98a",6); return [0,1,2].map(i=>circ(g,x+190,y-230-i*55,30+i*9,"#d8d8dc",{stroke:"none"}))};
// 1 campo y puerto
{const g=scenes[0];room(g,"#bfe0ef","#7aa35a");rect(g,620,1040,480,380,"#5b9bd5",0);A.ship=ship(g,820,1020);
 for(let i=0;i<14;i++){const x=60+i*38;path(g,`M${x} 1420 v-150`,"none",{stroke:"#b58a1e","stroke-width":9});el(g,"ellipse",{cx:x,cy:1250,rx:14,ry:40,fill:"#f2c230",...st,"stroke-width":4})}
 A.cow=cow(g,350,1260,1.3)}
// 2 el golpe de 1930
{const g=scenes[1];room(g,"#d9c7a8","#7d6a58");rect(g,90,660,900,760,"#e8dcc0",10);for(let i=0;i<5;i++)rect(g,150+i*180,740,60,680,"#cdbf9f",8);
 A.yri=char(g,{x:760,y:1450,skin:skin[0],shirt:"#3a3a44",tie:"#2b2118",hair:"short",hairC:"#d9d9d9",mustache:true,sad:true});
 A.uri=char(g,{x:300,y:1450,...perKw,hair:"short",hairC:"#bbb",mustache:true,angry:true});A.sign=sign(g,540,590,340,"1930",80)}
// 3 Década Infame
{const g=scenes[2];room(g,"#4a4f66","#33303a");A.clouds=el(g,"g");for(const [x,y] of[[200,580],[520,520],[860,600]]){for(const [dx,dy,r] of[[-80,20,70],[0,-20,100],[85,20,75]])circ(A.clouds,x+dx,y+dy,r,"#2b2e3d",{stroke:"none"})}
 A.board=el(g,"g");rect(A.board,120,820,840,380,"#f3e3c3",30);el(A.board,"text",{x:540,y:980,"font-size":120,class:"big"},"DÉCADA");el(A.board,"text",{x:540,y:1130,"font-size":120,class:"big",style:"fill:#8c2f2f"},"INFAME");
 A.bolt=path(g,"M560 640 l-60 130 h55 l-40 110 130 -160 h-60 l50 -80 z","#f2c230")}
// 4 fraude
{const g=scenes[3];room(g,"#e6d3b0","#8a6a4e");
 A.frau=char(g,{x:270,y:1440,skin:skin[1],shirt:"#4d4d57",tie:"#111",hair:"short",hairC:"#222",boina:true,mustache:true});
 A.vot=char(g,{x:830,y:1440,skin:skin[0],shirt:"#4a6fa5",hair:"short",hairC:"#7a4a22",sad:true});
 rect(g,390,1240,300,40,"#8b5a2b",8);rect(g,420,1280,30,200,"#8b5a2b",6);rect(g,630,1280,30,200,"#8b5a2b",6);
 const urn=(c,t)=>{const u=el(g,"g");rect(u,455,1090,170,150,c,14);path(u,"M500 1118 h80","none",{"stroke-width":12});el(u,"text",{x:540,y:1200,"font-size":44},t);return u};
 A.u1=urn("#fffaf0","URNA");A.u2=urn("#f2c230","OTRA");gsap.set(A.u2,{x:700});
 A.votes=[0,1,2].map(i=>rect(g,510,830,60,80,"#fff",6))}
// 5 pacto Roca-Runciman
{const g=scenes[4];room(g,"#cfe3d4","#6f8a6a");
 A.ar=char(g,{x:290,y:1440,skin:skin[0],shirt:"#2f4a7a",tie:"#6aa6e0",hair:"slick",hairC:"#3a2416"});
 A.uk=char(g,{x:790,y:1440,skin:skin[0],shirt:"#2b2b33",tie:"#c0392b",hair:"short",hairC:"#c98a4a",mustache:true,glasses:true});
 A.paper=el(g,"g");rect(A.paper,440,1080,200,240,"#fffaf0",10);for(const y of[1130,1175,1220])path(A.paper,`M475 ${y} h130`,"none",{"stroke-width":8});
 el(A.paper,"text",{x:540,y:1290,"font-size":40},"1933");A.cow2=cow(g,330,590,.8);A.ship2=ship(g,790,620)}
// 6 a la ciudad
{const g=scenes[5];room(g,"#f0c98f","#7d7468");A.smoke=[...factory(g,120,1000),...factory(g,720,1060)];
 A.m1=char(g,{x:0,y:1500,sc:.8,skin:skin[2],shirt:"#8a6a3a",hair:"short",hairC:"#222",boina:true});
 A.m2=char(g,{x:-260,y:1500,sc:.8,skin:skin[1],shirt:"#b5503c",dress:true,hair:"long",hairC:"#2a1a10",pants:skin[1]});
 A.m3=char(g,{x:-470,y:1500,sc:.55,skin:skin[1],shirt:"#3b6ea8",hair:"short",hairC:"#3a2416"})}
// 7 trabajo sin protección
{const g=scenes[6];room(g,"#9a9fb0","#55565f");rect(g,110,620,860,800,"#b9b3a8",12);
 const gear=(x,y,r)=>{const q=el(g,"g");for(let i=0;i<8;i++){const a=i*Math.PI/4;circ(q,x+r*Math.cos(a),y+r*Math.sin(a),r*.22,"#6d6d72")}circ(q,x,y,r,"#6d6d72");circ(q,x,y,r*.35,"#b9b3a8");return [q,x,y]};
 A.g=[gear(330,800,110),gear(560,880,80)];circ(g,820,750,80,"#fffaf0");A.hand=path(g,"M820 750 v-55","none",{"stroke-width":9});
 A.o1=char(g,{x:300,y:1460,skin:skin[1],shirt:"#3b6ea8",hair:"short",hairC:"#222",boina:true,sad:true});
 A.o2=char(g,{x:780,y:1460,skin:skin[2],shirt:"#8a8f9a",hair:"long",hairC:"#1d1410",sad:true})}
// 8 lo que viene
{const g=scenes[7];room(g,"#f3c7a0","#9c5f3f");A.cal=el(g,"g");rect(A.cal,340,500,400,420,"#fffaf0",30);rect(A.cal,340,500,400,110,"#e86a5a",30);
 el(A.cal,"text",{x:540,y:580,"font-size":58},"MAÑANA");el(A.cal,"text",{x:540,y:840,"font-size":200,class:"big"},"3")}
//---TIEMPOS---
tl.from(A.cow,{x:-500,duration:1.2,ease:"power2.out"},s[0]+.2); tl.to(A.ship,{x:-90,duration:D[0]-.3,ease:"none"},s[0]+.2);
tl.from(A.uri.pos,{opacity:0,duration:.1},s[1]); pop(A.sign,s[1]+.4); wave(A.uri.R,-1,s[1]+1,s[2],110,.4); wave(A.yri.L,1,s[1]+D[1]*.5,s[2],60,.5);
tl.to(A.yri.body,{x:200,opacity:0,duration:1.2,ease:"power2.in"},s[1]+D[1]-1.5);
tl.from(A.clouds,{y:-400,duration:1,ease:"power2.out"},s[2]); pop(A.board,s[2]+D[2]*.45); tl.from(A.bolt,{opacity:0,duration:.08,repeat:3,yoyo:true},s[2]+1);
tl.to(A.u1,{x:-700,duration:.8,ease:"power2.inOut"},s[3]+D[3]*.4); tl.to(A.u2,{x:0,duration:.8,ease:"power2.inOut"},s[3]+D[3]*.4); wave(A.frau.R,-1,s[3]+.4,s[4],100,.35);
A.votes.forEach((v,i)=>{gsap.set(v,{opacity:0}); const t=s[3]+D[3]*.62+i*.45; tl.set(v,{opacity:1},t); tl.to(v,{y:270,duration:.35,ease:"power2.in"},t); tl.set(v,{opacity:0},t+.36)});
pop(A.cow2,s[4]+D[4]*.3); pop(A.ship2,s[4]+D[4]*.45); tl.to(A.ship2,{x:200,duration:D[4]*.45,ease:"power1.in"},s[4]+D[4]*.55); pop(A.paper,s[4]+.7); wave(A.ar.R,-1,s[4]+1,s[5],60,.6); wave(A.uk.L,1,s[4]+1,s[5],60,.6);
A.smoke.forEach((c,i)=>{for(let t=s[5];t<s[6]-1;t+=1.2) tl.fromTo(c,{y:40,opacity:.9},{y:-70,opacity:0,duration:1.15,ease:"none",immediateRender:false},t+(i%3)*.2)});
[A.m1,A.m2,A.m3].forEach(c=>tl.to(c.pos,{x:"+=820",duration:D[5]-.2,ease:"none"},s[5]));
A.g.forEach(([q,x,y],i)=>tl.to(q,{rotation:(i?-1:1)*360,svgOrigin:`${x} ${y}`,duration:D[6],ease:"none"},s[6])); tl.to(A.hand,{rotation:720,svgOrigin:"820 750",duration:D[6],ease:"none"},s[6]); wave(A.o1.R,-1,s[6]+.3,s[7],50,.3);
pop(A.cal,s[7]+D[7]*.55); wave(N.L,1,s[7]+D[7]*.6,TOTAL,120,.3);
