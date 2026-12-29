import json,os
from PIL import Image,ImageOps,ImageFilter
from concurrent.futures import ProcessPoolExecutor
R='/home/user/Joaquinmggia/cavagnero-fin-de-anio'; I=R+'/fuente/fotos/f%s.jpg'; O=R+'/assets/fotos/'
HERO=['11','08','14','25','10','02','51']
def one(n):
    im=ImageOps.exif_transpose(Image.open(I%n)).convert('RGB'); w,h=im.size
    m=1240 if n in HERO else 760
    a=im.copy(); a.thumbnail((m,1700),Image.LANCZOS); a.save(O+f'p{n}.jpg',quality=93,subsampling=0)
    s=min(w,h); y=int((h-s)*.6); x=(w-s)//2; t=im.crop((x,y,x+s,y+s)).resize((240,240),Image.LANCZOS); t.save(O+f't{n}.jpg',quality=92)
    b=im.copy(); b.thumbnail((260,340)); b.filter(ImageFilter.GaussianBlur(5)).save(O+f'b{n}.jpg',quality=85)
    return n,[w,h]
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex: d=dict(ex.map(one,[f'{i:02d}' for i in range(1,62)]))
    json.dump(d,open(R+'/assets/fotos.json','w')); print(len(d))
