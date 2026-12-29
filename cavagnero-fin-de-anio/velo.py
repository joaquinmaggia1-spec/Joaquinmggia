"""página velada para el anuncio: sección de destinos, blancos pasados a azul de marca y desenfoque fuerte"""
from PIL import Image,ImageFilter,ImageEnhance
import numpy as np
im=Image.open('assets/web/movil.jpg').convert('RGB'); K=im.width/390
im=im.crop((0,round(1230*K),im.width,round(2560*K))); im=im.resize((536,round(im.height*536/im.width)),Image.LANCZOS)
im=ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(1.6)).enhance(1.35)
a=np.asarray(im).astype(float); w=np.clip((a.min(2)-215)/35,0,1)[...,None]; a=a*(1-w)+np.array([47,85,240.])*w
Image.fromarray(a.astype('uint8')).filter(ImageFilter.GaussianBlur(13)).save('assets/web/velo.jpg',quality=94); print(im.size)
