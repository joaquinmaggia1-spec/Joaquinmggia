"""Arma template.tpl reutilizando ilustraciones de videos/dron-local."""
import os,re
H=os.path.dirname(os.path.abspath(__file__))
src=open(f"{H}/../dron-local/template.tpl").read()
head=src[:src.index('<svg id="art"')]
names=["street","block","house","site","ev","field","steps","cta"]
marks=[src.index(f'<g id="{n}" class="sc">') for n in names]+[src.index('<g id="drone">')]
G={n:src[marks[i]:marks[i+1]] for i,n in enumerate(names)}
drone=src[marks[-1]:src.index('</svg>',marks[-1])]
def R(x,y,w,h,f,r=10,e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def T(x,y,t,sz=46,f="#fff"): return f'<text x="{x}" y="{y}" font-size="{sz}" style="fill:{f}">{t}</text>'
same='<g id="same" class="sc">'+"".join(
  f'<g class="card">{R(x,y,360,330,"#1f2937",24)}{R(x+70,y+110,220,170,"#6b7280",6)}{R(x+55,y+80,250,45,"#4b5563",6)}{R(x+150,y+190,60,90,"#374151",4)}</g>'
  for x in (160,560) for y in (700,1070))+'</g>'
phone='<g id="phone" class="sc">'+R(330,620,420,860,"#111827",60,"stroke='#4b5563' stroke-width='8'")+'<clipPath id="scr"><rect x="350" y="660" width="380" height="780" rx="30"/></clipPath><g clip-path="url(#scr)"><g id="feed">'
for i in range(3): phone+=R(350,660+i*520,380,500,"#374151",20)+R(420,840+i*520,240,170,"#6b7280",8)
phone+=R(350,2220,380,780,"#1c3b2a",20)+R(400,2330,200,170,"#d97706")+R(580,2560,110,90,"#38bdf8",30)+R(380,2700,320,150,"#2f6b46")+'</g></g></g>'
shareds='<g id="uses" class="sc">'+"".join(f'<g class="use">{R(200,y,680,200,"#1f2937",40)}{R(250,y+45,110,110,c,24)}{T(610,y+122,t,58)}</g>' for y,t,c in [(690,"Redes","#f472b6"),(940,"Página web","#3b82f6"),(1190,"Presupuestos","#34d399")])+'</g>'
badge="".join(f'<g class="badge" id="b{n}"><circle cx="540" cy="1575" r="70" fill="#fbbf24"/>{T(540,1601,str(n),76,"#0f0f0f")}</g>' for n in (1,2,3,4))
G["site"]=G["site"].replace("mismo punto, cada visita","sin escaleras ni andamios")
cta=G["cta"].replace("Quiero ver mi local","Quiero").replace("desde arriba","mi vuelo")
body=same+G["block"]+phone+G["site"]+shareds+G["house"]+cta+badge+drone
js=r'''<script src="assets/gsap.min.js"></script>
<script>
const S=__SCENES__, TOTAL=__TOTAL__, s=S.map(x=>x.s), D=S.map(x=>x.d);
const tl=gsap.timeline({paused:true});
gsap.set(".sc",{opacity:0,svgOrigin:"540 1060"}); gsap.set("#same",{opacity:1}); gsap.set(".badge",{opacity:0});
const seq=["#same","#block","#phone","#site","#uses","#house","#cta"];
seq.forEach((id,i)=>{ if(i) tl.fromTo(id,{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.6,ease:"power3.out",immediateRender:false},s[i]);
  if(i<6) tl.to(id,{opacity:0,duration:.3},s[i+1]-.3)});
[1,2,3,4].forEach(n=>{tl.to("#b"+n,{opacity:1,duration:.3},s[n]+.2); tl.to("#b"+n,{opacity:0,duration:.3},s[n+1]-.3)});
tl.from(".card",{opacity:0,y:80,duration:.5,ease:"power3.out",stagger:.35},.1);
tl.to("#block",{scale:1.2,duration:D[1]*.45,ease:"power2.inOut"},s[1]+.8);
tl.to("#feed",{y:-520,duration:.4,ease:"power2.inOut"},s[2]+.9); tl.to("#feed",{y:-1040,duration:.4,ease:"power2.inOut"},s[2]+2); tl.to("#feed",{y:-1560,duration:.6,ease:"power3.out"},s[2]+3.1);
tl.from(".floor",{opacity:0,duration:.25,stagger:D[3]*.05},s[3]+.4);
tl.from(".use",{opacity:0,x:-220,duration:.45,ease:"power3.out",stagger:D[4]*.22},s[4]+.7);
tl.from("#house .tag",{opacity:0,y:40,duration:.4,stagger:.4},s[5]+.6);
tl.to("#send",{scale:.9,svgOrigin:"540 1285",duration:.15,yoyo:true,repeat:1},s[6]+D[6]*.75);
gsap.set("#drone",{x:1250,y:700,scale:.9});
const fly=(x,y,t,d)=>tl.to("#drone",{x,y,duration:d,ease:"power2.inOut"},t);
fly(860,700,s[1],1.2); fly(220,1330,s[1]+2,D[1]*.5); fly(1300,900,s[2]-.3,.8); tl.set("#drone",{x:-200,y:700},s[3]-.1); fly(870,720,s[3],1.4); fly(200,720,s[3]+D[3]*.5,D[3]*.4);
fly(-220,600,s[4]-.3,.8); tl.set("#drone",{x:1280,y:1200},s[5]-.1); fly(880,690,s[5],1.2); fly(220,1340,s[5]+2,2.5); fly(850,620,s[6],1.2);
for(let t=0,n=0;t<TOTAL-.7;t+=.7,n++) tl.to("#dr",{y:n%2?0:-16,duration:.7,ease:"sine.inOut"},t);
document.querySelectorAll(".prop").forEach((p,i)=>tl.to(p,{rotation:(i%3?-1:1)*TOTAL*700,svgOrigin:"0 0",duration:TOTAL,ease:"none"},0));
window.__timelines=window.__timelines||{}; window.__timelines.main=tl;
</script>
</body></html>
'''
open(f"{H}/template.tpl","w").write(head+f'<svg id="art" style="top:30px" width="1080" height="1920" viewBox="0 0 1080 1920">{body}</svg>\n__CAPS__\n__AUDIO__\n</div>\n'+js)
