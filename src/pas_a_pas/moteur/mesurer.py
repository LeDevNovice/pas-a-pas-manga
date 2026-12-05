"""Extrémités des plus grands traits d'une partie, en px et en cm du cadre.
python3 outils/mesurer.py <id_partie>   |   python3 outils/mesurer.py point x y  (conversion en cm)"""
import sys; sys.path.insert(0,'outils')
import numpy as np, cv2
from moteur import Moteur, charger, charger_couches
E=Moteur(charger(),charger_couches())
if sys.argv[1]=='point':
    x,y=float(sys.argv[2]),float(sys.argv[3]); print('(%.1f ; %.1f) cm'%E.cm(x,y)); sys.exit()
m=E.M[sys.argv[1]].astype(np.uint8); n,cl,st,_=cv2.connectedComponentsWithStats(m,8)
for i in sorted(range(1,n),key=lambda i:-st[i,4])[:6]:
    ys,xs=np.where(cl==i); out=[]
    for nm,j in [('gauche',xs.argmin()),('droite',xs.argmax()),('haut',ys.argmin()),('bas',ys.argmax())]:
        cx,cy=E.cm(xs[j],ys[j]); out.append(f"{nm} ({xs[j]},{ys[j]})px=({cx:.1f};{cy:.1f})cm")
    print(st[i,4],'px :',' | '.join(out))
