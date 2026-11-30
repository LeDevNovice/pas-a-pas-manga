"""Recadrage agrandi avec une grille en pixels de la case.
python3 outils/grille.py x0 y0 x1 y1 pas sortie.jpg [facteur]"""
import sys
from PIL import Image, ImageDraw, ImageFont
x0,y0,x1,y1,pas=map(int,sys.argv[1:6]); out=sys.argv[6]; s=float(sys.argv[7]) if len(sys.argv)>7 else max(1,min(4,900/max(x1-x0,y1-y0)))
im=Image.open('case.jpg').convert('RGB').crop((x0,y0,x1,y1)); im=im.resize((int((x1-x0)*s),int((y1-y0)*s)),Image.LANCZOS)
d=ImageDraw.Draw(im); f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",14)
for x in range((x0//pas+1)*pas,x1,pas):
    X=(x-x0)*s; d.line([(X,0),(X,im.size[1])],fill=(255,0,0) if x%(pas*2)==0 else (255,170,170)); d.text((X+2,2),str(x),fill=(220,0,0),font=f)
for y in range((y0//pas+1)*pas,y1,pas):
    Y=(y-y0)*s; d.line([(0,Y),(im.size[0],Y)],fill=(0,0,255) if y%(pas*2)==0 else (170,170,255)); d.text((2,Y+2),str(y),fill=(0,0,220),font=f)
im.save(out,quality=90); print(out, im.size)
