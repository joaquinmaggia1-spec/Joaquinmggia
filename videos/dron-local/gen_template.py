"""Arma template.tpl (el dibujo de cada escena)."""
import os
H = os.path.dirname(os.path.abspath(__file__))
def R(x,y,w,h,f,r=10,extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def C(x,y,r,f,extra=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'
def T(x,y,t,sz=46,f="#fff"): return f'<text x="{x}" y="{y}" font-size="{sz}" style="fill:{f}">{t}</text>'
def tag(x,y,t,cls="tag"):
    w = 30*len(t)+50
    return f'<g class="{cls}">{R(x-w/2,y-46,w,68,"#111827",34,"stroke=\'#3b82f6\' stroke-width=\'4\'")}{T(x,y+2,t,44)}</g>'
def tree(x,y,r=34): return C(x,y,r,"#2f6b46")+C(x-r*.3,y-r*.3,r*.5,"#3f8a5c")

# 1 vereda (frente)
street = (R(140,1260,800,120,"#4b5563",0)+R(250,800,580,460,"#e8d5b5",8)+R(230,760,620,70,"#c2410c")
  +"".join(R(260+i*80,830,40,70,"#fbbf24",4) for i in range(7))+R(300,960,200,190,"#60a5fa")+R(590,960,170,300,"#7c4a2d")+T(540,940,"TU LOCAL",56,"#1f2937")
  +C(190,1190,30,"#d1d5db")+R(172,1222,36,100,"#9ca3af",16))
# manzana vista desde arriba (1b y 2)
block = R(120,640,840,840,"#374151",24)
for x in (150,430,710):
    for y in (670,950,1230): block += R(x,y,220,220,"#1f2937",14)+R(x+30,y+30,100,80,"#6b7280")+R(x+140,y+120,55,70,"#4b5563")+tree(x+60,y+165,28)
block += f'<g class="mine">{R(430,950,220,220,"#e8d5b5",14)}{R(455,975,170,110,"#c2410c")}{T(540,1140,"TU LOCAL",36,"#1f2937")}</g>'
block += R(430,950,220,220,"none",14,"class='ring' stroke='#fbbf24' stroke-width='10'")
# 3 inmobiliaria
house = (R(140,650,800,820,"#1c3b2a",20)+R(940,650,20,820,"#6b7280",0)+R(250,730,330,300,"#b45309")+R(250,730,330,150,"#d97706")
  +R(640,760,240,180,"#38bdf8",60)+tree(220,1180,50)+tree(860,1060,44)+tree(820,1370,55)+R(300,1180,300,200,"#2f6b46")
  +R(170,680,740,760,"none",6,"class='lot' stroke='#fbbf24' stroke-width='9' stroke-dasharray='30 20'")
  +tag(415,1090,"patio")+tag(760,1010,"pileta")+tag(640,1260,"plaza a la vuelta"))
# 4 obra
site = R(140,650,800,820,"#5b4636",20)+R(280,760,520,560,"#6b7280",6)
for i in range(3):
    for j in range(3): site += R(300+i*165,780+j*178,150,162,"#d1d5db",4,f"class='floor' data-n='{j*3+i}'")
site += C(850,720,44,"#f59e0b")+'<g class="crane">'+R(560,705,300,30,"#f59e0b",8)+R(580,735,8,110,"#e5e7eb",0)+R(560,840,50,50,"#e5e7eb",4)+'</g>'
site += T(540,1420,"mismo punto, cada visita",44,"#fbbf24")
# 5 evento
ev = R(140,650,800,820,"#1e1b3a",20)+R(330,690,420,180,"#7c3aed")+T(540,800,"ESCENARIO",50)
for i in range(130):
    x=200+(i%13)*57+(i*37%19); y=940+(i//13)*48+(i*53%17)
    ev += C(x,y,15,["#fbbf24","#60a5fa","#f472b6","#e5e7eb"][i*7%4],"class='person'")
# 6 campo
field = (R(140,650,800,820,"#3f6212",20)+R(160,670,370,380,"#65a30d")+R(550,670,370,240,"#ca8a04")+R(550,930,370,520,"#4d7c0f")+R(160,1070,370,380,"#a16207")
  +"".join(R(175,1090+i*50,340,14,"#854d0e",7) for i in range(7))+'<ellipse cx="760" cy="1250" rx="120" ry="90" fill="#38bdf8"/>'
  +'<path class="road" d="M140 1060 H540 V660" stroke="#e7d3a8" stroke-width="28" fill="none"/>'
  +"".join(C(230+i*47%260,740+i*83%260,14,"#f5f5f4") for i in range(12))
  +tag(345,900,"lotes")+tag(760,1250,"aguada")+tag(540,1140,"camino"))
# 7 pasos
steps=""
for i,(n,t) in enumerate([("1","Coordinamos"),("2","Volamos"),("3","Fotos y videos")]):
    y=700+i*250
    steps += f'<g class="step">{R(200,y,680,190,"#1f2937",36)}{C(310,y+95,58,"#3b82f6")}{T(310,y+117,n,64)}{T(600,y+112,t,56)}</g>'
# 8 cierre
cta = (R(190,800,700,240,"#e8eaf0",70)+'<path d="M300 1030 l-30 110 130 -100" fill="#e8eaf0"/>'+T(540,900,"Quiero ver mi local",56,"#1f2937")+T(540,975,"desde arriba",56,"#1f2937")
  +f'<g id="send">{R(360,1220,360,130,"#3b82f6",65)}{T(540,1305,"Enviar",60)}</g>')
drone = ('<g id="drone"><g id="dr">'+'<path d="M-80 -80 L80 80 M80 -80 L-80 80" stroke="#9ca3af" stroke-width="18" stroke-linecap="round"/>'
  +R(-42,-50,84,100,"#e8eaf0",30)+C(0,-22,11,"#1f2937")
  +"".join(f'<g transform="translate({x} {y})">{C(0,0,56,"#60a5fa","fill-opacity=\'.2\'")}<g class="prop"><ellipse rx="52" ry="8" fill="#e2e8f0"/></g></g>' for x,y in [(-80,-80),(80,-80),(-80,80),(80,80)])
  +'</g></g>')
scenes = "".join(f'<g id="{i}" class="sc">{b}</g>' for i,b in [("street",street),("block",block),("house",house),("site",site),("ev",ev),("field",field),("steps",steps),("cta",cta)])
tpl = open(f"{H}/../dron/template.tpl").read()
head = tpl[:tpl.index('<svg id="art"')]
js = r'''<script src="assets/gsap.min.js"></script>
<script>
const S=__SCENES__, TOTAL=__TOTAL__, s=S.map(x=>x.s), D=S.map(x=>x.d);
const tl=gsap.timeline({paused:true});
gsap.set(".sc",{opacity:0,svgOrigin:"540 1060"}); gsap.set("#street",{opacity:1});
const inn=(id,t)=>{tl.fromTo(id,{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.7,ease:"power3.out",immediateRender:false},t)};
const out=(id,t)=>tl.to(id,{opacity:0,duration:.3},t-.3);
// 1 de la vereda a la vista aérea
const up=s[0]+D[0]*.6; tl.from("#street",{y:120,duration:.8,ease:"power3.out"},0); tl.to("#street",{scale:.3,opacity:0,duration:.8,ease:"power2.in"},up-.6);
tl.fromTo("#block",{opacity:0,scale:2.6},{opacity:1,scale:1,duration:1.4,ease:"power3.out",immediateRender:false},up);
gsap.set(".ring",{opacity:0}); tl.to(".ring",{opacity:1,duration:.3},up+1.2);
// 2 alrededor
tl.to("#block",{scale:1.3,duration:D[1]*.4,ease:"power2.inOut"},s[1]); tl.to("#block",{scale:.95,duration:D[1]*.5,ease:"power2.inOut"},s[1]+D[1]*.45);
out("#block",s[2]); inn("#house",s[2]); out("#house",s[3]); inn("#site",s[3]); out("#site",s[4]); inn("#ev",s[4]); out("#ev",s[5]); inn("#field",s[5]); out("#field",s[6]);
tl.to("#steps",{opacity:1,duration:.3},s[6]); out("#steps",s[7]); inn("#cta",s[7]);
tl.from("#house .tag",{opacity:0,y:40,duration:.4,stagger:D[2]*.2},s[2]+D[2]*.3);
tl.from(".floor",{opacity:0,duration:.25,stagger:D[3]*.07},s[3]+.8); tl.to(".crane",{rotation:-35,svgOrigin:"850 720",duration:D[3]-1,ease:"sine.inOut"},s[3]+.5);
tl.from(".person",{opacity:0,scale:0,transformOrigin:"center",duration:.3,stagger:{amount:D[4]*.55,from:"random"}},s[4]+.6);
tl.from("#field .tag",{opacity:0,y:40,duration:.4,stagger:D[5]*.15},s[5]+D[5]*.25);
tl.from(".step",{opacity:0,x:-200,duration:.5,ease:"power3.out",stagger:D[6]*.25},s[6]+.5);
tl.to("#send",{scale:.9,svgOrigin:"540 1285",duration:.15,yoyo:true,repeat:1},s[7]+D[7]*.75);
// el dron pasa de una escena a la otra
gsap.set("#drone",{x:1250,y:1350,scale:.9});
const fly=(x,y,t,d)=>tl.to("#drone",{x,y,duration:d,ease:"power2.inOut"},t);
fly(860,720,up,1.4); fly(220,1350,s[1]+.2,D[1]*.8); fly(880,690,s[2],1.5); fly(200,1330,s[2]+D[2]*.5,3); fly(180,690,s[3],1.2);
fly(880,1360,s[4],2); fly(200,720,s[5],1.5); fly(880,1000,s[5]+D[5]*.4,D[5]*.55); fly(1300,500,s[6],1); tl.set("#drone",{x:-200,y:1420},s[7]-.1); fly(850,660,s[7],1.6);
for(let t=0,n=0;t<TOTAL-.7;t+=.7,n++) tl.to("#dr",{y:n%2?0:-16,duration:.7,ease:"sine.inOut"},t);
document.querySelectorAll(".prop").forEach((p,i)=>tl.to(p,{rotation:(i%3?-1:1)*TOTAL*700,svgOrigin:"0 0",duration:TOTAL,ease:"none"},0));
window.__timelines=window.__timelines||{}; window.__timelines.main=tl;
</script>
</body></html>
'''
open(f"{H}/template.tpl","w").write(head+f'<svg id="art" style="top:130px" width="1080" height="1920" viewBox="0 0 1080 1920">{scenes}{drone}</svg>\n__CAPS__\n__AUDIO__\n</div>\n'+js)
