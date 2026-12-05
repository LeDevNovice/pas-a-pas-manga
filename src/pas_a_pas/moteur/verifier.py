"""Vérifie analyse.json en surimpression sur la case.
python3 outils/verifier.py [construction|parties|partie:<id>|controle:<id>] [x0 y0 x1 y1]  -> verif_*.jpg + statistiques
Les images sont agrandies (facteur 2) pour être lisibles."""
import sys; sys.path.insert(0,'outils')
import numpy as np, cv2
from PIL import Image, ImageDraw
from moteur import Moteur, charger, charger_couches
A=charger(); E=Moteur(A,charger_couches()); mode=sys.argv[1] if len(sys.argv)>1 else 'construction'
box=list(map(int,sys.argv[2:6])) if len(sys.argv)>5 else [E.x0,E.y0,E.x1,E.y1]
base=Image.open('case.jpg').convert('RGB'); fade=Image.blend(Image.new('RGB',base.size,'white'),base,0.45)
pal=[(230,25,75),(60,180,75),(0,130,200),(245,130,48),(145,30,180),(0,170,170),(240,50,230),(128,128,0),(0,0,128),(170,110,40),(128,0,0),(0,128,128),(200,150,0),(90,90,90),(0,200,100),(200,0,100),(100,60,200),(30,30,200)]
if mode=='construction':
    im=fade.copy(); d=ImageDraw.Draw(im)
    for q,c in [('cadre',(0,150,0)),('masses',(0,90,255)),('tete',(230,0,0)),('corps',(230,0,0)),('reperes',(255,120,0))]:
        try: E.dessiner(d,q,c,2)
        except KeyError: pass
elif mode=='parties' or mode.startswith('partie:'):
    a=np.array(fade)
    a[E.ap&E.garde]=(215,215,215)
    for i,p in enumerate(A['parties']):
        if mode=='parties' or p['id']==mode.split(':')[1]: a[E.M[p['id']]]=pal[i%len(pal)]
        else: a[E.M[p['id']]]=(150,150,150)
    if mode=='parties': a[E.M['_hachures']]=(255,0,255)
    im=Image.fromarray(a); d=ImageDraw.Draw(im)
    if mode=='parties':
        for i,p in enumerate(A['parties']):
            for pg in p['polygones']: d.line([tuple(x) for x in pg]+[tuple(pg[0])],fill=pal[i%len(pal)],width=1)
elif mode.startswith('controle:'):
    im=fade.copy(); d=ImageDraw.Draw(im); E.dessiner(d,'reperes',(255,120,0),2); E.dessiner(d,mode,(0,80,255),2)
im=im.crop(box); s=max(1,min(4,1100/max(im.size))); im=im.resize((int(im.size[0]*s),int(im.size[1]*s)),Image.LANCZOS)
out='verif_'+mode.replace(':','_')+'.jpg'; im.save(out,quality=88)
print(out,'| échelle',round(E.ppc,2),'px/cm | encre du personnage non couverte :',int(E.couverture),'px')
if mode=='parties':
    for p in A['parties']: print(f"  {p['id']:<18} {int(E.M[p['id']].sum()):>6} px")
    print(f"  {'(hachures)':<18} {int(E.M['_hachures'].sum()):>6} px")
