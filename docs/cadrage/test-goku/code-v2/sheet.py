import sys; sys.path.insert(0,'.')
import numpy as np, cv2
from zones import ZONES, zone_map_full
import geom
L=np.load('../layers.npz'); lines=L['lines']; ap=L['aplats']
eff=np.zeros(lines.shape,np.uint8)
for p in geom.EFFECTS: cv2.fillPoly(eff,[np.array(p,np.int32)],1)
lab=zone_map_full(); edge=(cv2.dilate(ap,np.ones((5,5),np.uint8))-ap)
draw=((lines|edge)>0)&(eff==0)
names=sys.argv[1].split(','); box=tuple(map(int,sys.argv[2].split(','))); out=sys.argv[3]
x0,y0,x1,y1=box; tiles=[]
for n in names:
    i=[k for k,_ in ZONES].index(n)
    im=np.full(lines.shape+(3,),255,np.uint8); im[ap>0]=(230,230,230); im[draw]=(170,170,170)
    im[draw&(lab==i)]=(230,30,30)
    t=im[y0:y1,x0:x1].copy(); cv2.putText(t,n,(8,30),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,200),2); tiles.append(t)
cols=3; rows=(len(tiles)+cols-1)//cols
h,w=tiles[0].shape[:2]; S=np.full((rows*h,cols*w,3),255,np.uint8)
for j,t in enumerate(tiles): S[(j//cols)*h:(j//cols+1)*h,(j%cols)*w:(j%cols+1)*w]=t
cv2.imwrite(out,S[:,:,::-1])
