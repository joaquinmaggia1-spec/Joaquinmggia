"""Arma template.tpl (el dibujo de cada escena)."""
import os
H=os.path.dirname(os.path.abspath(__file__))
def R(x,y,w,h,f,r=10,e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def C(x,y,r,f,e=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def T(x,y,t,sz=46,f="#fff",e=""): return f'<text x="{x}" y="{y}" font-size="{sz}" style="fill:{f}" {e}>{t}</text>'
HX,HY,FX,FY=260,1330,820,720
# mapa visto desde arriba
m=R(120,620,840,840,"#1f2937",28)+"".join(R(x,620,26,840,"#374151",0) for x in (380,660))+"".join(R(120,y,840,26,"#374151",0) for y in (880,1140))
m+="".join(C(x,y,30,"#2f6b46") for x,y in [(200,720),(300,790),(520,1010),(760,1310),(880,1230),(470,720)])
m+=f'<g id="home">{C(HX,HY,62,"#34d399")}<path d="M{HX-32} {HY+4} L{HX} {HY-30} L{HX+32} {HY+4} M{HX-22} {HY} v28 h44 v-28" stroke="#0f0f0f" stroke-width="10" fill="none"/>{T(HX,HY+115,"CASA",44,"#34d399")}</g>'
m+=f'<circle class="pulse" cx="{HX}" cy="{HY}" r="80" fill="none" stroke="#34d399" stroke-width="7"/>'
m+=f'<path id="path" d="M{FX} {FY} L{HX} {HY}" stroke="#fbbf24" stroke-width="12" stroke-dasharray="26 22" fill="none"/>'
# satélites
sat="".join(f'<g class="sat">{R(x-18,y-18,36,36,"#e8eaf0",6)}{R(x-70,y-12,46,24,"#3b82f6",3)}{R(x+24,y-12,46,24,"#3b82f6",3)}<path class="beam" d="M{x} {y+24} L{HX} {HY-70}" stroke="#60a5fa" stroke-width="5" stroke-dasharray="10 16" fill="none"/></g>' for x,y in [(220,680),(540,640),(850,690),(900,900)])
# motivos
why=""
for i,(t,ic) in enumerate([("Botón",C(300,0,40,"#3b82f6")+C(300,0,58,"none","stroke='#3b82f6' stroke-width='8'")),
  ("Sin señal",'<path d="M255 -15 Q300 -60 345 -15 M275 12 Q300 -14 325 12" stroke="#9ca3af" stroke-width="12" fill="none"/>'+C(300,38,11,"#9ca3af")+'<path d="M250 -55 L350 50" stroke="#ef4444" stroke-width="14"/>'),
  ("Poca batería",R(250,-32,90,64,"none",12,"stroke='#e8eaf0' stroke-width='9'")+R(344,-14,14,28,"#e8eaf0",3)+R(262,-20,20,40,"#ef4444",4))]):
    why+=f'<g class="why"><g transform="translate(0 {720+i*240})">{R(180,-95,720,190,"#111827",40,"stroke=\'#374151\' stroke-width=\'4\'")}{ic}{T(630,20,t,60)}</g></g>'
# vista de costado
side=R(100,1420,880,60,"#374151",8)+R(150,1350,110,70,"#e8d5b5",4)+'<path d="M135 1355 L205 1295 L275 1355 Z" fill="#c2410c"/>'
side+=R(430,1010,170,410,"#4b5563",8)+"".join(R(450+i%3*48,1035+i//3*75,32,40,"#fbbf24",4) for i in range(15))
side+=R(690,1300,26,120,"#7c4a2d",4)+C(703,1260,80,"#2f6b46")
side+=f'<g id="alt"><path d="M100 850 H980" stroke="#34d399" stroke-width="7" stroke-dasharray="24 18"/>{T(330,825,"altura de regreso",44,"#34d399")}</g>'
side+=f'<g id="low"><path d="M100 1150 H980" stroke="#ef4444" stroke-width="7" stroke-dasharray="24 18"/>{T(330,1125,"muy baja",44,"#ef4444")}{T(515,1010,"✕",150,"#ef4444")}</g>'
# checklist
chk=""
for i,t in enumerate(["Satélites listos","Altura de regreso"]):
    y=820+i*260
    chk+=f'<g class="chk">{R(160,y,760,200,"#1f2937",40)}{C(280,y+100,58,"#34d399")}<path d="M252 {y+100} l20 22 40 -44" stroke="#0f0f0f" stroke-width="14" fill="none"/>{T(610,y+120,t,56)}</g>'
drone=('<g id="drone"><g id="dr"><path d="M-80 -80 L80 80 M80 -80 L-80 80" stroke="#9ca3af" stroke-width="18" stroke-linecap="round"/>'+R(-42,-50,84,100,"#e8eaf0",30)+C(0,-22,11,"#1f2937")
  +"".join(f'<g transform="translate({x} {y})">{C(0,0,56,"#60a5fa","fill-opacity=\'.2\'")}<g class="prop"><ellipse rx="52" ry="8" fill="#e2e8f0"/></g></g>' for x,y in [(-80,-80),(80,-80),(-80,80),(80,80)])+'</g></g>')
groups=[("map",m),("sats",sat),("why",why),("side",side),("chk",chk)]
body="".join(f'<g id="{i}">{b}</g>' for i,b in groups)
body+=T(540,590,"SIN SEÑAL",60,"#ef4444",'id="nosig"')
tpl=open(f"{H}/../dron/template.tpl").read(); head=tpl[:tpl.index('<svg id="art"')]
js=r'''<script src="assets/gsap.min.js"></script>
<script>
const S=__SCENES__, TOTAL=__TOTAL__, s=S.map(x=>x.s), D=S.map(x=>x.d);
const tl=gsap.timeline({paused:true});
const HX=260,HY=1330,FX=820,FY=720;
const show=(id,t,v)=>tl.to(id,{opacity:v,duration:.3},t);
gsap.set(["#sats","#why","#side","#chk","#path",".pulse","#nosig","#low","#alt","#home"],{opacity:0});
gsap.set("#drone",{x:HX,y:HY,scale:.9});
// 1 se aleja y pierde la señal
tl.to("#drone",{x:FX,y:FY,duration:D[0]*.4,ease:"power2.out"},0); show("#nosig",D[0]*.25,1); show("#home",D[0]*.5,1); show("#path",D[0]*.7,1); show("#nosig",s[1]-.3,0); show("#path",s[1]-.3,0);
// 2 despegue y punto guardado
tl.to("#drone",{x:HX,y:HY,duration:.6,ease:"power2.inOut"},s[1]-.3); show("#sats",s[1],1); tl.from(".sat",{opacity:0,y:-80,duration:.4,stagger:.3},s[1]+.2);
for(let t=s[1]+D[1]*.55;t<s[2]-.8;t+=.8) tl.fromTo(".pulse",{scale:.5,opacity:1,transformOrigin:"center"},{scale:2,opacity:0,duration:.75,immediateRender:false},t);
tl.to("#drone",{y:HY-180,duration:1,ease:"power2.inOut"},s[2]-1.1);
show(["#map","#sats","#drone"],s[2]-.3,0);
// 3 motivos
show("#why",s[2],1); tl.from(".why",{opacity:0,x:-250,duration:.45,ease:"power3.out",stagger:D[2]*.27},s[2]+.2);
show("#why",s[3]-.3,0);
// 4 sube a la altura de regreso
show("#side",s[3],1); tl.set("#drone",{x:870,y:1180,scale:.7},s[3]); show("#drone",s[3],1); show("#alt",s[3]+.5,1); tl.to("#drone",{y:780,duration:D[3]*.6,ease:"power2.inOut"},s[3]+D[3]*.2);
// 5 vuelve en línea recta y aterriza
tl.to("#drone",{x:205,duration:D[4]*.6,ease:"power1.inOut"},s[4]+.2); tl.to("#drone",{y:1270,duration:D[4]*.35,ease:"power1.out"},s[4]+D[4]*.64);
// 6 error: altura muy baja
show("#alt",s[5]-.3,0); tl.set("#drone",{x:870,y:1150},s[5]); show("#low",s[5]+D[5]*.45,1); tl.to("#drone",{x:645,duration:D[5]*.3,ease:"power1.in"},s[5]+D[5]*.55);
tl.to("#dr",{rotation:25,svgOrigin:"0 0",duration:.25},s[5]+D[5]*.85);
show(["#side","#drone","#low"],s[6]-.3,0);
// 7 lista de control
show("#chk",s[6],1); tl.from(".chk",{opacity:0,y:120,duration:.45,ease:"power3.out",stagger:D[6]*.22},s[6]+.2);
document.querySelectorAll(".prop").forEach((p,i)=>tl.to(p,{rotation:(i%3?-1:1)*TOTAL*700,svgOrigin:"0 0",duration:TOTAL,ease:"none"},0));
window.__timelines=window.__timelines||{}; window.__timelines.main=tl;
</script>
</body></html>
'''
open(f"{H}/template.tpl","w").write(head+f'<svg id="art" style="top:80px" width="1080" height="1920" viewBox="0 0 1080 1920">{body}{drone}</svg>\n__CAPS__\n__AUDIO__\n</div>\n'+js)
