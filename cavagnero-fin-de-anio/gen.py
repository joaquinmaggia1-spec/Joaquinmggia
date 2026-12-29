import json, os, random
R='/home/user/Joaquinmggia/cavagnero-fin-de-anio'
B=60/117; T=lambda j: round(j*B*30)/30
J=json.load(open(R+'/assets/tiempos.json')); FO=json.load(open(R+'/assets/fotos.json')); rnd=random.Random(2027)
END=72.5; R0=J['end']/30; WEB0=J['web']/30; WEB1=J['v5'][1]/30
HB,MB,QB,FB=115,123,127,135  # pulsos: destinos, mosaico, pregunta, cierre
HER0,MOS0,Q0,FIN0=T(HB),T(MB),T(QB),T(FB)
h=[];j=[];sfx=[]
def ft(sel,a,b,t): j.append(f'tl.fromTo("{sel}", {a}, {b[:-1]}, immediateRender: false}}, {t:.3f});')
def to(sel,b,t): j.append(f'tl.to("{sel}", {b}, {t:.3f});')
def clip(cid,cls,s,e,inner,track,z=None): h.append(f'<div id="{cid}" class="clip {cls}" data-start="{s:.3f}" data-duration="{e-s:.3f}" data-track-index="{track}">{inner}</div>')
# ---------- movimiento de cámara por plano
c=J['cortes']
for k in range(len(c)-1):
    a,b=c[k]/30,c[k+1]/30
    if b-a<.4: z0,z1=1.0,1.03
    elif k<3: z0,z1=((1.0,1.05) if k%2==0 else (1.05,1.0))
    else: z0,z1=((1.0,1.06) if k%2 else (1.06,1.0))
    ft('#v',f'{{scale: {z0}}}',f'{{scale: {z1}, duration: {b-a-.002:.3f}, ease: "none"}}',a)
# ---------- degradé, gancho y subtítulos: mismos valores que cavagnero-2027
h.append(f'<div id="grad" class="clip" data-start="0" data-duration="{R0:.3f}" data-track-index="29"></div>')
def hook(cid,s,e,t,snd=None):
    clip(cid,'hook',s,e,f'<div class="in">{t}</div>',32)
    ft(f'#{cid} .in','{y: 30, scale: 0.9, opacity: '+('1' if s==0 else '0')+'}','{y: 0, scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.8)"}',s)
    if e-s>1.2: to(f'#{cid} .in','{opacity: 0, y: -20, duration: 0.2}',e-.21)
hook('hook',0,3.46,'Nuestro <b>2026</b><br>con ustedes')
LOW,GR=975,1130
C=[(0,1.12,'Este *2026*',LOW),(1.13,2.18,'*acompañamos*',LOW),(2.19,3.46,'muchísimas *historias.*',LOW),
(3.48,4.44,'En *Cavagnero Travel*',LOW),(4.45,5.24,'agradecemos',LOW),(5.25,6.12,'a quienes *confiaron*',LOW),(6.13,6.62,'en nosotros',LOW),
(6.63,7.42,'para *cumplir*',LOW),(7.43,8.02,'sus *sueños,*',LOW),(8.03,8.62,'para viajar',LOW),(8.63,9.3,'en *familia*',LOW),(9.31,10.0,'y conocer',LOW),(10.01,10.95,'ese *lugar*',LOW),(10.96,12.05,'*pendiente.*',LOW),
(36.52,37.2,'Les deseamos',LOW),(37.21,38.0,'un *cierre de año*',LOW),(38.01,38.78,'con *salud,*',LOW),(38.79,39.38,'*calma*',LOW),(39.39,39.86,'y *tiempo*',LOW),(39.87,40.84,'para *disfrutar.*',LOW),
(40.92,41.8,'Que el *2027*',LOW),(41.81,42.86,'traiga muchos',LOW),(42.87,43.48,'*sellos* nuevos',LOW),(43.49,44.41,'en el *pasaporte*',LOW),(44.42,45.38,'y nuevas *aventuras*',LOW),(45.39,45.97,'por *vivir.*',LOW),
(47.42,48.52,'*¡Gracias!*',GR),(48.56,50.7,'*¡Feliz* año!',GR)]
for k,(s,e,t,y) in enumerate(C):
    sp='';on=False
    for p in t.split(' '):
        if p.startswith('*'): on=True
        sp+=f'<span class="w{" on" if on else ""}">{p.replace("*","").upper()}</span> '
        if p.endswith('*'): on=False
    clip(f'c{k}','cap',s,e,f'<div class="in">{sp.strip()}</div>',31); h[-1]=h[-1].replace('class="clip',f'style="top: {y}px" class="clip')
    ft(f'#c{k} .in','{y: 14, opacity: '+('1' if s==0 else '0')+'}','{y: 0, opacity: 1, duration: 0.12, ease: "power2.out"}',s)
# ---------- postales
PC=[('17',2.16,2.58,'BRASIL','Porto de Galinhas','🇧🇷',44),('10',2.58,3.00,'R. DOMINICANA','Puerto Plata','🇩🇴',88),('47',3.00,3.46,'CARIBE','Aruba','🇦🇼',66),
('hug',5.30,6.72,'CONFIANZA','¡Gracias!','💙',50),('56',6.72,8.03,'SUEÑO','Cumplido','✨',45),('60',8.03,9.42,'VIAJE','En familia','🏖️',65),('25',9.42,12.10,'PENDIENTE','Nueva York','🗽',50)]
for k,(n,a,b,m,t,f,oy) in enumerate(PC):
    med=f'<video id="pv{k}" class="clip" src="assets/abrazo.mp4" data-start="{a-.1:.3f}" data-duration="{b-a+.25:.3f}" data-track-index="{40}" muted playsinline></video>' if n=='hug' else f'<img src="assets/fotos/p{n}.jpg" style="object-position: 50% {oy}%" alt="">'
    r0=-3 if k%2==0 else 3; fast=b-a<.6; e=min(b+.14,3.46 if k<3 else 12.28)
    cid=f'p{k}'
    if n=='hug': h.append(f'<div id="{cid}" class="pc"><div class="in">{med}<div class="lb"><span class="m">{m}</span><span class="nn">{t}</span><span class="f">{f}</span></div></div></div>'); j.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.set("#{cid}", {{opacity: 1}}, {a-.1:.3f});tl.set("#{cid}", {{opacity: 0}}, {e:.3f});')
    else: clip(cid,'pc',a-.1,e,f'<div class="in">{med}<div class="lb"><span class="m">{m}</span><span class="nn">{t}</span><span class="f">{f}</span></div></div>',20+k%3)
    ft(f'#{cid} .in',f'{{x: 1040, rotation: {r0*4}}}',f'{{x: 0, rotation: {r0}, duration: {.2 if fast else .32}, ease: "power3.out"}}',a-.1)
    if e>b: to(f'#{cid} .in',f'{{x: -1060, rotation: {-r0*3}, duration: {.14 if fast else .24}, ease: "power2.in"}}',b-(.02 if fast else .11))
    sfx.append((a-.08,'whoosh-short',.24))
# ---------- mejores momentos
M=[(24,26,'risas'),(26,31,'consejos'),(31,37,'equipo'),(37,43,'charlas'),(43,46,'picadas'),(46,48,'regalos'),(48,52,'abrazos'),(52,56,'')]
for k,(a,b,t) in enumerate(M):
    hook(f'm{k}',T(a),T(b),f'Un año de <b>{t}</b>' if t else 'y de todos <b>ustedes</b>'); sfx.append((T(a)-.02,'pop',.22))
# ---------- página web: anuncio (la página nueva sale en 2027, por eso va velada y sin dirección)
s,e=WEB0,WEB1
AV='M0-15c1.6 0 2.4 2 2.4 4.5V-4L14 4v3.4L2.4 4v7l3.4 2.6V16L0 14.4-5.8 16v-2.4L-2.4 11V4L-14 7.4V4L-2.4-4v-6.5C-2.4-13-1.6-15 0-15z'
hook('wt',s,e,'El año que viene<br>lanzamos nuestra<br><b>nueva página web</b>')
sfx+=[(s-.05,'whoosh',.3),(T(58)-.1,'whoosh-short',.3)]
clip('ph','ph',T(58)-.1,e,'<div class="in"><div class="scr"><img id="wimg" src="assets/web/velo.jpg" alt=""><div class="vel"></div><div class="tz"><div class="mk">Cavagnero travel</div><div class="ru"><svg viewBox="0 0 440 190"><path d="M30 150 Q220 -30 410 150" fill="none" stroke="rgba(255,255,255,.85)" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/><circle cx="30" cy="150" r="13" fill="#fff"/><circle cx="410" cy="150" r="13" fill="#fff"/><g id="avi"><path transform="scale(2.6)" fill="#fff" d="'+AV+'"/></g></svg><span class="a0">2026</span><span class="a1" id="a27">2027</span></div></div></div></div>',3)
ft('#ph .in','{y: 1500, rotation: 10}','{y: 0, rotation: -2, duration: 0.6, ease: "back.out(1.2)"}',T(58)-.1)
from PIL import Image as _I; VH=_I.open(R+'/assets/web/velo.jpg').height-1116
ft('#wimg','{y: 0}',f'{{y: -{VH}, duration: {e-T(58)-.05:.3f}, ease: "none"}}',T(58)-.05)
# avión por la curva: tres tramos, uno cada dos pulsos
def arco(u): x=(1-u)**2*30+2*u*(1-u)*220+u*u*410; y=(1-u)**2*150+2*u*(1-u)*-30+u*u*150; import math; dx=2*(1-u)*190+2*u*190; dy=2*(1-u)*-180+2*u*180; return x,y,math.degrees(math.atan2(dy,dx))+90
x0,y0,r0=arco(0); j.append(f'tl.set("#avi", {{x: {x0:.1f}, y: {y0:.1f}, rotation: {r0:.1f}, svgOrigin: "0 0"}}, 0);')
for q in range(3):
    N=6
    for i in range(N):
        a1=arco((q+(i+1)/N)/3); to('#avi',f'{{x: {a1[0]:.1f}, y: {a1[1]:.1f}, rotation: {a1[2]:.1f}, duration: {.72/N:.3f}, ease: "none"}}',T(60+q*2)+.72/N*i)
    sfx.append((T(60+q*2)-.02,'whoosh-short',.16))
ft('#a27','{scale: 1}','{scale: 1.35, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out"}',T(66))
clip('ur','ur',T(66),e,'<div class="in"><svg viewBox="-17 -17 34 34"><path transform="rotate(45)" fill="#fff" d="'+AV+'"/></svg>Muy pronto</div>',33); h[-1]=h[-1].replace('class="clip','style="top: 1470px" class="clip')
ft('#ur .in','{scale: 0.4, opacity: 0}','{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)"}',T(66))
to('#ur .in','{scale: 1.05, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut"}',T(68))
sfx+=[(T(66),'impact-bass-1',.3),(T(66),'pop',.4)]
# ---------- sellos del pasaporte
def sello(a,b,c_): return f'<svg viewBox="0 0 220 220"><circle cx="110" cy="110" r="100" fill="none" stroke="#fff" stroke-width="7"/><circle cx="110" cy="110" r="84" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="7 6"/><path transform="translate(110 78) scale(2.1) rotate(45)" fill="#fff" d="M0-15c1.6 0 2.4 2 2.4 4.5V-4L14 4v3.4L2.4 4v7l3.4 2.6V16L0 14.4-5.8 16v-2.4L-2.4 11V4L-14 7.4V4L-2.4-4v-6.5C-2.4-13-1.6-15 0-15z"/><text x="110" y="142" text-anchor="middle" class="s1">{a}</text><text x="110" y="172" text-anchor="middle" class="s2">{b}</text></svg>'
for k,(t,x,y,r,a,b,w) in enumerate([(42.95,40,1180,-16,'2027','DESTINO',250),(43.30,800,1235,13,'VERANO','2027',235),(43.75,62,1450,10,'VIAJE','GRUPAL',225),(44.15,790,1500,-9,'2027','FAMILIA',240)]):
    clip(f'se{k}','sello',t,45.96,f'<div class="in">{sello(a,b,0)}</div>',4+k); h[-1]=h[-1].replace('class="clip',f'style="left: {x}px; top: {y}px; width: {w}px; height: {w}px" class="clip')
    ft(f'#se{k} .in',f'{{scale: 2.3, rotation: {r-14}, opacity: 0}}',f'{{scale: 1, rotation: {r}, opacity: 0.95, duration: 0.16, ease: "power3.in"}}',t)
    sfx.append((t+.13,'impact-bass-1',.16)); sfx.append((t+.12,'click-soft',.35))
# ---------- papelitos
def confeti(pid,a,b,n,z):
    s=''
    for k in range(n):
        x=(rnd.choice([rnd.randrange(10,170),rnd.randrange(900,1060)]) if pid=='cg' else rnd.randrange(10,1060)); w=rnd.choice([12,16,20]); col=rnd.choice(['#ffffff','#5ccbf5','#1b2fd6','#8fb4ff'])
        s+=f'<i class="cf" id="{pid}{k}" style="left:{x}px; width:{w}px; height:{w*rnd.choice([.6,1.5]):.0f}px; background:{col}"></i>'
        d=rnd.uniform(1.6,2.6); t=a+rnd.uniform(0,max(.05,b-a-d))
        ft(f'#{pid}{k}',f'{{y: -60, x: 0, rotation: 0, opacity: 1}}',f'{{y: 2000, x: {rnd.randrange(-60,60)}, rotation: {rnd.randrange(-720,720)}, duration: {d:.2f}, ease: "none"}}',t)
    clip(pid,'conf',a,b,s,z)
hook('fa',48.56,R0,'¡Feliz <b>2027!</b>')
confeti('cg',48.5,R0,34,8); sfx.append((48.55,'pop',.35))
# ---------- LLUVIA
h.append(f'<div id="sky" class="clip" data-start="{R0:.3f}" data-duration="{END-R0:.3f}" data-track-index="1"></div>')
rain=['61','34','12','33','06','20','16','28','55','44','03','53','02','45','19','57','49','21','52','15','48','32','59','50','46','04','24','01']  # una por grupo; todas las demás van al mosaico
# fondo: fotos chicas desenfocadas
for k in range(9):
    n=rain[(k*7+3)%len(rain)]; w=rnd.choice([150,180,210]); x=rnd.randrange(-20,920); d=rnd.uniform(4.6,6.2); t=R0+.1+k*1.02
    clip(f'bg{k}','bgp',t,min(t+d,HER0+3),f'<img src="assets/fotos/b{n}.jpg" alt="">',5+k%6); h[-1]=h[-1].replace('class="clip',f'style="left: {x}px; width: {w}px" class="clip')
    ft(f'#bg{k} img',f'{{y: 200, rotation: {rnd.randrange(-14,14)}}}',f'{{y: 2000, rotation: {rnd.randrange(-20,20)}, duration: {d:.2f}, ease: "none"}}',t)
W_=492; GAP=26; top0=430
lane=[[],[]]; H=[0,0]
for n in rain:
    k=0 if H[0]<=H[1] else 1; w,hh=FO[n]; ih=(W_-32)*hh/w; ph=ih+16+54; lane[k].append((n,ih,ph,H[k])); H[k]+=ph+GAP
TL=HER0-R0+1.4; vis=[]
for k in (0,1):
    v=H[k]/TL
    for q,(n,ih,ph,off) in enumerate(lane[k]):
        t0=R0-1.75+off/v+(.32 if k else 0); dist=1960-(top0-ph); d=dist/v; s=max(t0,R0); r0=rnd.uniform(-5,5); r1=rnd.uniform(-5,5); x=(34 if k==0 else 554)+rnd.randrange(-8,9)
        clip(f'r{n}','pol rain',s,min(t0+d,HER0+2.2),f'<div class="in"><img src="assets/fotos/p{n}.jpg" style="height: {ih:.0f}px" alt=""></div>',12+(q%6)+6*k); h[-1]=h[-1].replace('class="clip',f'style="left: {x}px; width: {W_}px" class="clip')
        ft(f'#r{n} .in',f'{{y: {top0-ph:.0f}, rotation: {r0:.1f}}}',f'{{y: 1960, rotation: {r1:.1f}, duration: {d:.3f}, ease: "none"}}',t0)
        vis.append(d)
print('lluvia: velocidad',[round(x/TL) for x in H],'visible',round(min(vis),2),round(max(vis),2),'última arranca',round(HER0-.9,2))
cloud='<svg viewBox="0 0 1080 560" preserveAspectRatio="none"><g fill="#fff"><rect x="-60" y="-60" width="1200" height="460"/><circle cx="60" cy="385" r="105"/><circle cx="215" cy="425" r="95"/><circle cx="380" cy="405" r="118"/><circle cx="560" cy="435" r="98"/><circle cx="725" cy="402" r="120"/><circle cx="890" cy="430" r="92"/><circle cx="1030" cy="385" r="112"/></g></svg>'
CW=[(99,'viajes'),(104,'momentos'),(110,'recuerdos')]
clip('cloud','cloud',R0,HER0+.6,'<div class="in">'+cloud+'<div class="ct"><div class="l1">'+''.join(f'<span id="cw{k}"'+(' style="opacity: 1"' if k==0 else '')+f'>Sus {w}</span>' for k,(_,w) in enumerate(CW))+'</div><div class="l2">gracias por compartirlos con nosotras</div></div></div>',26)
ft('#cloud .in','{y: -560}','{y: 0, duration: 0.45, ease: "back.out(1.3)"}',R0)
to('#cloud .in','{y: -620, duration: 0.5, ease: "power2.in"}',HER0-.05)
for k,(a,_) in enumerate(CW):
    if k: ft(f'#cw{k}','{opacity: 0, y: 40}','{opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)"}',T(a)); sfx.append((T(a),'pop',.25))
    if k<len(CW)-1: j.append(f'tl.set("#cw{k}", {{opacity: 0}}, {T(CW[k+1][0]):.3f});')
sfx+=[(R0-.05,'whoosh',.4),(R0,'impact-bass-1',.4)]
# ---------- destinos: caen al centro cada 2 pulsos
HE=[('11','MÉXICO','Chichén Itzá','🇲🇽'),('08','FRANCIA','París','🇫🇷'),('14','ARGENTINA','Fin del mundo','🇦🇷'),('51','VIAJE','En familia','💙')]
for k,(n,m,l,f) in enumerate(HE):
    t=T(HB+2*k); w,hh=FO[n]; iw=900 if hh<w else 800; ih=iw*hh/w
    if ih>1090: ih=1090
    ph=ih+16+116; y=300+(1230-ph)/2; r=[-4,3,-2.5,1.5][k]
    clip(f'h{k}','pol hero',t-.16,Q0 if k==len(HE)-1 else min(T(HB+2*k)+3.2,Q0),f'<div class="in"><img src="assets/fotos/p{n}.jpg" style="height: {ih:.0f}px" alt=""><div class="lb" data-layout-allow-overlap data-layout-allow-occlusion><span class="m" data-layout-allow-overlap data-layout-allow-occlusion>{m}</span><span class="nn" data-layout-allow-overlap data-layout-allow-occlusion>{l}</span><span class="f">{f}</span></div></div>',40+k%5); h[-1]=h[-1].replace('class="clip',f'style="left: {540-iw/2-16:.0f}px; top: {y:.0f}px; width: {iw+32}px; z-index: {30+k}" class="clip')
    ft(f'#h{k} .in',f'{{y: -1700, rotation: {r*4}}}',f'{{y: 0, rotation: {r}, duration: 0.36, ease: "power3.out"}}',t-.16)
    sfx+=[(t-.2,'whoosh-short',.25),(t,'impact-bass-1',.22)]
    if k==len(HE)-1: to(f'#h{k} .in','{scale: 0.2, opacity: 0, duration: 0.3, ease: "power2.in"}',MOS0+.05)
# ---------- mosaico
al=[f'{i:02d}' for i in range(1,62) if i!=29]; rnd.shuffle(al); cells=(al+['52','60','56','20','17','14'])[:66]
tiles=''.join(f'<img id="t{k}" src="assets/fotos/t{n}.jpg" style="left: {k%6*180}px; top: {k//6*180-30}px" alt="">' for k,n in enumerate(cells))
clip('mos','mos',MOS0-.3,END,f'<div class="in">{tiles}</div><div class="ov"></div>',46)
for k in range(66):
    ft(f'#t{k}',f'{{y: -2100, opacity: 1}}',f'{{y: 0, opacity: 1, duration: 0.42, ease: "power3.out"}}',MOS0-.28+(10-k//6)*.05+(k%6)*.02)
ft('#mos .in','{scale: 1.0}',f'{{scale: 1.12, duration: {END-MOS0-.02:.2f}, ease: "none"}}',MOS0)
ft('#mos .ov','{opacity: 0}','{opacity: 1, duration: 0.5, ease: "power2.out"}',Q0-.35)
sfx+=[(MOS0-.3,'whoosh',.35),(MOS0+.72,'impact-bass-1',.25)]
# ---------- pregunta
clip('q','q',Q0-.05,FIN0,'<div class="k">Y vayan pensando…</div><div class="t">¿Cuál es el primer<br>destino que vamos a<br><b>tildar de la lista</b><br>en 2027?</div><div class="card">'+''.join(f'<div class="row" id="ro{k}"><svg viewBox="0 0 60 60"><rect x="4" y="4" width="52" height="52" rx="12" fill="#fff" stroke="#1b2fd6" stroke-width="6"/><path id="ck{k}" d="M15 31 L26 43 L47 17" fill="none" stroke="#1b2fd6" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="60" stroke-dashoffset="60"/></svg><span>{t}</span></div>' for k,t in enumerate(['Playa','Nieve','Una gran ciudad','¿_________?']))+'</div>',47)
ft('#q .k','{opacity: 0, y: -24}','{opacity: 1, y: 0, duration: 0.3, ease: "power3.out"}',Q0)
ft('#q .t','{opacity: 0, y: 40, scale: 0.92}','{opacity: 1, y: 0, scale: 1, duration: 0.38, ease: "back.out(1.6)"}',T(QB+1))
ft('#q .card','{opacity: 0, y: 500, rotation: 5}','{opacity: 1, y: 0, rotation: -1.5, duration: 0.45, ease: "back.out(1.4)"}',T(QB+2)-.1)
sfx+=[(T(QB+1)-.05,'pop',.3),(T(QB+2)-.1,'whoosh-short',.3)]
for k,t in enumerate([QB+4,QB+5,QB+6]): ft(f'#ck{k}','{strokeDashoffset: 60}','{strokeDashoffset: 0, duration: 0.22, ease: "power2.out"}',T(t)); sfx.append((T(t),'click-soft',.5))
to('#ro3','{scale: 1.07, duration: 0.24, yoyo: true, repeat: 1, ease: "sine.inOut"}',T(QB+6.5))
# ---------- cierre
LOGO='<img class="lg" src="assets/web/logo.png" alt="">' if os.path.exists(R+'/assets/web/logo.png') else '<div class="lg"><div class="pl">✈️</div><div class="br_">Cavagnero travel</div></div>'
clip('fin','fin',FIN0-.02,END,'<div class="bg"></div><div class="fz">¡Feliz 2027!</div>'+LOGO+'<div class="gr">Gracias por viajar con nosotras</div><div class="pi">@cavagnerotravel</div>',48)
ft('#fin .bg','{opacity: 0}','{opacity: 1, duration: 0.3, ease: "none"}',FIN0-.02)
ft('#fin .fz','{opacity: 0, scale: 0.4}','{opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)"}',FIN0+.05)
ft('#fin .lg','{opacity: 0, y: 60, scale: 0.85}','{opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "power3.out"}',T(FB+1))
ft('#fin .gr','{opacity: 0, y: 24}','{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}',T(FB+1.75))
ft('#fin .pi','{opacity: 0, scale: 0.5}','{opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)"}',T(FB+2.5))
sfx+=[(FIN0-.05,'impact-bass-1',.45),(T(FB+2.5),'pop',.35)]
confeti('cz',FIN0,END,40,49)
# ---------- css
css='''
:root { --navy: #0b1026; --cel: #5ccbf5; --azul: #1b2fd6; }
@font-face { font-family: "Cookie"; src: url("assets/fonts/cookie-latin-400-normal.woff2") format("woff2"); }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--azul); }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--azul); font-family: "Montserrat", sans-serif; }
#vw { position: absolute; inset: 0; overflow: hidden; z-index: 1; }
#vw video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
@font-face { font-family: "Noto Color Emoji"; src: url("assets/fonts/NotoColorEmoji.ttf") format("truetype"); }
#grad { position: absolute; inset: 0; z-index: 2; background: linear-gradient(180deg, rgba(11,16,38,.42) 0%, rgba(11,16,38,0) 18%, rgba(11,16,38,0) 52%, rgba(11,16,38,.22) 100%); }
.cap { position: absolute; left: 60px; width: 960px; z-index: 30; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 58px; line-height: 1.1; color: #fff; text-shadow: 0 4px 0 rgba(11,16,38,.55), 0 10px 28px rgba(11,16,38,.6); }
.cap .w { display: inline-block; margin: 0 .12em; }
.cap .w.on { font-family: "Poppins", sans-serif; font-weight: 800; color: #fff; background: var(--azul); border-radius: 12px; padding: 2px 14px 0; text-shadow: none; box-shadow: 0 8px 22px rgba(11,16,38,.35); }
.hook { position: absolute; left: 60px; width: 960px; top: 110px; z-index: 32; text-align: center; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 84px; line-height: 1.0; color: #fff; text-shadow: 0 8px 30px rgba(11,16,38,.6); }
.hook b { white-space: nowrap; color: #fff; background: var(--azul); border-radius: 16px; padding: 0 18px; text-shadow: none; }
#wt b { display: inline-block; line-height: 1.28; margin-top: 12px; }
.pc { position: absolute; left: 70px; top: 1090px; width: 940px; z-index: 20; }
.pc .in { background: #fff; padding: 16px 16px 0; border-radius: 14px; box-shadow: 0 24px 60px rgba(0,0,0,.4); }
.pc img, .pc video { display: block; width: 908px; height: 500px; object-fit: cover; border-radius: 6px; }
.lb { display: flex; align-items: center; gap: 18px; height: 96px; padding: 0 10px; }
.lb .m { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 26px; letter-spacing: .1em; color: #fff; background: var(--azul); padding: 9px 18px 7px; border-radius: 999px; white-space: nowrap; }
.lb .nn { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 50px; color: var(--navy); white-space: nowrap; }
.lb .f { margin-left: auto; font-size: 50px; font-family: "Noto Color Emoji", sans-serif; }
#webbg { position: absolute; inset: 0; z-index: 2; }
#webbg .in { position: absolute; inset: 0; background: linear-gradient(180deg, #1b2fd6 0%, #2f55f0 60%, #5ccbf5 100%); }
.ph { position: absolute; left: 260px; top: 440px; z-index: 20; width: 560px; height: 1140px; }
.ph .in { width: 560px; height: 1140px; background: #0b1026; border: 3px solid #fff; border-radius: 66px; padding: 9px; box-shadow: 0 40px 90px rgba(11,16,38,.55); }
.ph .scr { width: 536px; height: 1116px; border-radius: 54px; overflow: hidden; background: #fff; }
.ph img { display: block; width: 536px; }
.ph .scr { position: relative; }
.ph .vel { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(27,47,214,.34) 0%, rgba(20,36,170,.2) 50%, rgba(18,32,160,.4) 100%); }
.ph .tz { position: absolute; left: 0; top: 290px; width: 536px; text-align: center; color: #fff; }
.ph .mk { font-family: "Cookie", cursive; font-size: 90px; line-height: 1; white-space: nowrap; text-shadow: 0 4px 22px rgba(11,16,38,.55); }
.ph .ru { position: relative; width: 440px; height: 270px; margin: 90px auto 0; }
.ph .ru svg { position: absolute; left: 0; top: 0; width: 440px; height: 190px; overflow: visible; }
.ph .ru span { position: absolute; top: 185px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 50px; line-height: 1; text-shadow: 0 4px 18px rgba(11,16,38,.55); }
.ph .ru .a0 { left: -22px; } .ph .ru .a1 { right: -22px; }
.br { position: absolute; left: 90px; top: 620px; width: 900px; height: 640px; z-index: 20; }
.br .in { width: 900px; height: 640px; background: #fff; border-radius: 34px; overflow: hidden; box-shadow: 0 40px 90px rgba(11,16,38,.45); }
.br .bar { height: 110px; display: flex; align-items: center; gap: 14px; padding: 0 30px; background: #e9eeff; }
.br .bar i { width: 22px; height: 22px; border-radius: 50%; background: var(--cel); }
.br .bar b { margin-left: 16px; flex: 1; background: #fff; border-radius: 999px; padding: 14px 30px; font-weight: 700; font-size: 34px; color: var(--navy); }
.br .scr2 { height: 530px; display: flex; align-items: center; justify-content: center; background: var(--azul); }
.br .scr2 { font-family: "Cookie", cursive; font-size: 130px; color: #fff; }
.ur { position: absolute; left: 0; width: 1080px; z-index: 33; text-align: center; }
.ur .in { display: inline-flex; align-items: center; gap: 20px; background: var(--azul); color: #fff; border: 4px solid #fff; border-radius: 999px; padding: 20px 44px 18px 34px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 58px; line-height: 1; box-shadow: 0 18px 44px rgba(11,16,38,.35); }
.ur svg { width: 60px; height: 60px; }
.sello { position: absolute; z-index: 25; }
.sello .in, .sello svg { width: 100%; height: 100%; display: block; }
.sello text { font-family: "Poppins", sans-serif; font-weight: 800; fill: #fff; letter-spacing: 2px; }
.sello .s1 { font-size: 34px; } .sello .s2 { font-size: 23px; }
.conf { position: absolute; inset: 0; z-index: 34; overflow: hidden; }
.cf { opacity: 0; position: absolute; top: 0; border-radius: 3px; }
#sky { position: absolute; inset: 0; z-index: 3; background: linear-gradient(180deg, #1b2fd6 0%, #2f55f0 55%, #5ccbf5 100%); }
.bgp { position: absolute; top: 0; z-index: 4; }
.bgp img { width: 100%; display: block; border: 6px solid rgba(255,255,255,.75); opacity: .42; }
.pol .in { background: #fff; border-radius: 10px; box-shadow: 0 16px 40px rgba(11,16,38,.38); }
.pol img { display: block; width: 100%; object-fit: cover; border-radius: 4px; }
.rain { position: absolute; top: 0; z-index: 10; }
.rain .in { padding: 16px 16px 54px; }
.hero { position: absolute; }
.hero .in { padding: 16px 16px 0; }
.hero .lb { height: 116px; }
.cloud { position: absolute; left: 0; top: 0; width: 1080px; height: 560px; z-index: 28; }
.cloud .in { position: relative; width: 1080px; height: 560px; }
.cloud svg { position: absolute; left: 0; top: 0; width: 1080px; height: 560px; filter: drop-shadow(0 14px 22px rgba(11,16,38,.25)); }
.cloud .ct { position: absolute; left: 40px; width: 1000px; top: 232px; text-align: center; color: var(--azul); }
.cloud .l1 { font-family: "Poppins", sans-serif; font-weight: 800; font-size: 108px; line-height: 1; display: flex; justify-content: center; position: relative; height: 112px; }
.cloud .l1 span { position: absolute; left: 0; width: 1000px; top: 0; text-align: center; opacity: 0; }
.cloud .l2 { font-weight: 700; font-size: 38px; color: var(--navy); margin-top: 10px; }
.mos { position: absolute; inset: 0; z-index: 42; overflow: hidden; }
.mos .in { position: absolute; inset: 0; }
.mos img { opacity: 0; position: absolute; width: 180px; height: 180px; border: 3px solid #fff; }
.mos .ov { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(27,47,214,.84), rgba(18,32,160,.86)); opacity: 0; }
.q { position: absolute; inset: 0; z-index: 44; text-align: center; color: #fff; }
.q .k { position: absolute; left: 0; width: 1080px; top: 300px; font-family: "Cookie", cursive; font-size: 96px; line-height: 1; }
.q .t { position: absolute; left: 50px; width: 980px; top: 420px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 82px; line-height: 1.24; }
.q .t b { background: #fff; color: var(--azul); border-radius: 16px; padding: 0 20px; }
.q > div, .fin > div, .fin > img { opacity: 0; }
.q .card { position: absolute; left: 190px; width: 700px; top: 880px; background: #fff; border-radius: 34px; padding: 34px 44px; text-align: left; box-shadow: 0 30px 70px rgba(11,16,38,.4); }
.q .row { display: flex; align-items: center; gap: 28px; height: 92px; font-weight: 800; font-size: 50px; color: var(--navy); }
.q .row svg { width: 58px; height: 58px; }
.fin { position: absolute; inset: 0; z-index: 46; text-align: center; color: #fff; }
.fin .bg { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(27,47,214,.8), rgba(18,32,160,.85)); }
#cz { z-index: 60; }
.fin .fz { position: absolute; left: 0; width: 1080px; top: 400px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 150px; line-height: 1; }
.fin .lg { position: absolute; left: 60px; top: 620px; width: 960px; }
.fin .pl { font-size: 110px; line-height: 1.1; font-family: "Noto Color Emoji", sans-serif; }
.fin .br_ { font-family: "Cookie", cursive; font-size: 170px; line-height: 1; margin-top: 10px; }
.fin .gr { position: absolute; left: 0; width: 1080px; top: 1010px; font-weight: 700; font-size: 46px; }
.fin .pi { position: absolute; left: 190px; width: 700px; top: 1120px; background: #fff; color: var(--azul); border-radius: 999px; padding: 26px 0 22px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 54px; line-height: 1; }
'''
A=[('voz','assets/voz.mp3',0,END,1),('musica','assets/music/musica.mp3',0,END,.34)]
dur={}
import subprocess
for n in {x[1] for x in sfx}: dur[n]=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{R}/assets/sfx/{n}.mp3']))
for k,(t,n,v) in enumerate(sorted(sfx)): A.append((f'x{k}',f'assets/sfx/{n}.mp3',max(t,0),min(dur[n]-.02,END-max(t,0),4),v))
json.dump(A,open(R+'/assets/pistas.json','w'))
aud='\n'.join(f'<audio id="{i}" src="{s}" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{60+k}" data-volume="{v}"></audio>' for k,(i,s,t,d,v) in enumerate(A))
doc=f'''<!doctype html>
<html lang="es"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="vw"><video id="v" class="clip" src="assets/edit_full.mp4" data-start="0" data-duration="{R0:.3f}" data-track-index="0" muted playsinline></video></div>
{chr(10).join(h)}
{aud}
</div><script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(j)}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script></body></html>
'''
open(R+'/index.html','w').write(doc); print(len(h),'elementos',len(sfx),'efectos',[round(x,2) for x in (WEB0,WEB1,R0,HER0,MOS0,Q0,FIN0)])
