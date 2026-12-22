#!/bin/bash
# landscape postcard inserts 940x588, muted, 30fps
cd /home/user/Joaquinmggia/cavagnero-2027
mk(){ ffmpeg -v error -y -ss $3 -i fuente/mk/$2 -t $4 -vf "$5scale=940:588:force_original_aspect_ratio=increase,crop=940:588,eq=saturation=1.12:contrast=1.03,fps=30" -an -c:v libx264 -crf 17 -pix_fmt yuv420p assets/ins/$1.mp4; }
mk disney disney.mp4 0.3 3.2 "crop=1080:675:0:420,"
mk corea 20089.mp4 1 2.5 ""
mk japon 4403.mp4 1 2.0 ""
mk costarica 49337.mp4 2 1.6 ""
mk colombia 25266.mp4 2 1.6 ""
mk turquia 12976.mp4 3 2.8 ""
mk dubai 28602.mp4 1 2.0 ""
mk sudafrica 11088.mp4 3 4.6 ""
mk europa 4145.mp4 2 2.8 ""
mk sudeste 7060.mp4 3 2.8 ""
mk india 33805.mp4 3 1.6 ""
