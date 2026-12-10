# Contact sheets: desglose de 6 videos de referencia (Pinterest)

Los contact sheets están en `breakdown/videoN_*/contact_sheet_videoN.jpg`. Los tiempos de corte de cada plano están en `breakdown/cortes.json`.
Los videos originales (`videos/`) y los planos cortados (`breakdown/*/partes/`) no se suben al repo por su peso: se regeneran con gallery-dl + ffmpeg.

| # | Pin | Duración | Planos | Ritmo | Estilo |
|---|-----|----------|--------|-------|--------|
| 1 | 1021754234232275141 | 15.8s | 6 | 2.6s | Timelapse de ilustración (boceto → color plano → sombras → textura). Paleta rojo/verde azulado/sepia, estilo póster de propaganda. |
| 2 | 1066016174322376478 | 70.1s | 7 | 10s | Collage vintage en vista cenital: mapas, sellos, fotos B/N, oro e hilos rojos. Subtítulos palabra por palabra con resaltado azul. |
| 3 | 1086986060091863153 | 26.2s | 19 | 1.4s | Storytelling editorial: fotos IA desaturadas, tarjetas de texto serif sobre papel gris y objetos 3D aislados. Grano + viñeta. |
| 4 | 1092967403345787904 | 15.2s | 6 | 2.5s | Póster suizo/brutalista: blanco y negro + rojo, círculo rojo, tipografía gigante recortada, kinetic type. |
| 5 | 1149192029970108241 | 84.2s | 5 | 17s | Collage de noticias: fotos B/N con un solo acento amarillo, papel rasgado, titulares en slab bold sobre bandas amarillas, cinta adhesiva. |
| 6 | 653303489754177498 | 21.2s | 5 | 4.2s | Explainer en cuadrícula blanca: objetos 3D/recortes que entran con motion blur, kinetic type sans bold, acento azul. |

## ADN común para replicar
1. **Formato 9:16** (720×1280), 30 fps.
2. **Fondo-soporte con textura**: papel, mapa, diario o cuadrícula. Nunca un color plano liso.
3. **Paleta reducida**: base desaturada (B/N o sepia) + **un único color de acento** (rojo, amarillo o azul) que marca lo importante.
4. **Recortes (cut-outs)** con borde blanco o sombra suave, apilados en capas: técnica de collage.
5. **Tipografía protagonista**: titulares condensados/slab en bold, o serif editorial chica. Texto animado palabra por palabra, sincronizado con la voz en off.
6. **Movimiento**: punch-in/zoom lento continuo dentro del plano, elementos que entran con motion blur o "stop-motion", pocos cortes duros. Dentro de un mismo plano largo, los elementos se agregan de a poco (build-up).
7. **Acabado**: grano de film, viñeta y leve aberración/ruido.
8. **Ritmo**: dos modos. Explicativo, con planos de 8 a 17 s que se van construyendo (videos 2 y 5), o hook rápido, con cortes de 0.5 a 2.5 s (videos 3 y 4).

## Plantilla de plano (para producir)
- Fondo con textura → 2 a 4 recortes B/N → 1 elemento en color de acento → titular con banda de color → subtítulo dinámico abajo → zoom 100→108 % en toda la duración del plano.
