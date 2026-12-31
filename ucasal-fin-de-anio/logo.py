#!/usr/bin/env python3
"""Rehace nítido el logo que tenemos (309 px): mismas formas y colores, bordes limpios a 8x."""
import numpy as np
from PIL import Image, ImageFilter
im=Image.open('../ucasal-varillas/assets/logo.png').convert('RGBA'); b=Image.new('RGBA',im.size,(255,)*4); b.alpha_composite(im); b=b.convert('RGB'); K=8
g=np.asarray(b.resize((im.width*K,im.height*K),Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))).astype(float)
AZ,RO=np.array([0,60,124.]),np.array([204,10,16.])
d=(255-g.min(2))/255*1.02; m=np.clip((d-.5)/.10+.5,0,1)[...,None]                      # tinta / papel con borde suave
rojo=(g[...,0]>g[...,2]+10)&(np.arange(g.shape[1])[None,:]<408); col=np.where(rojo[...,None],RO,AZ)
o=255*(1-m)+col*m; y,x=np.mgrid[0:g.shape[0],0:g.shape[1]]; det=(y<108)&(x>142)&(x<258); o[det]=np.clip((g[det]-128)*1.25+128,0,255)   # detalle chico: tal cual
Image.fromarray(o.astype('uint8')).save('assets/logo.png'); print(o.shape)
