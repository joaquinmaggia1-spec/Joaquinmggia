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
//---TIEMPOS---
wave(A.a.R,-1,0,s[1],110,.3); wave(A.b.L,1,.25,s[1],120,.35); pop(A.b1,s[0]+.8); pop(A.b2,s[0]+1.7);
tl.from(A.p.pos,{opacity:0,duration:.2},s[1]); wave(A.p.R,-1,s[1]+1,s[2],140,.5); wave(A.p.L,1,s[1]+2.5,s[2],50,.5); pop(A.y,s[1]+D[1]*.35);
A.f.forEach((f,i)=>{const t=s[2]+D[2]*(.25+i*.22);tl.from(f.f,{opacity:0,y:500,duration:.6,ease:"back.out(1.4)"},t);for(let q=t,n=0;q<s[3]-.6;q+=.6,n++)tl.to(f.cl,{skewY:n%2?-3:3,svgOrigin:`${[110,420,730][i]} ${[620,520,620][i]}`,duration:.6},q)});
wave(A.p3.R,-1,s[2]+.5,s[3],60,.6);
wave(A.w.L,1,s[3]+.3,s[4],145,.4); wave(A.e.R,-1,s[3]+.8,s[4],130,.55); wave(A.k.L,1,s[3],s[4],150,.3); wave(A.k.R,-1,s[3],s[4],150,.3);
pop(A.urn,s[3]+D[3]*.4); tl.to(A.vote,{y:110,duration:.6,ease:"power2.in"},s[3]+D[3]*.6); tl.set(A.vote,{opacity:0},s[3]+D[3]*.6+.6);
pop(A.news,s[4]+.5); pop(A.x,s[4]+D[4]*.45); pop(A.coins,s[4]+D[4]*.72); wave(A.c1.R,-1,s[4]+1,s[5],40,.45); wave(A.c2.L,1,s[4]+D[4]*.6,s[5],100,.4);
pop(A.ar1,s[5]+D[5]*.35); pop(A.ar2,s[5]+D[5]*.5); wave(A.d1.L,1,s[5]+.6,s[6],90,.5); wave(A.d2.R,-1,s[5]+1,s[6],90,.5);
pop(A.cal,s[6]+D[6]*.5); wave(N.L,1,s[6]+D[6]*.55,TOTAL,140,.3);
