import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
import numpy as np, cv2
from zones import ZONES, zone_map
import geom
L=np.load('../layers.npz'); lines=L['lines']; ap=L['aplats']; small=L['small']
eff=np.zeros(lines.shape,np.uint8)
for p in geom.EFFECTS: cv2.fillPoly(eff,[np.array(p,np.int32)],1)
from zones import zone_map_full
lab=zone_map_full()
edge=(cv2.dilate(ap,np.ones((5,5),np.uint8))-ap)
draw=((lines|edge)>0)&(eff==0)
rng=np.random.RandomState(3); cols=rng.randint(30,230,(len(ZONES),3))
out=np.full(lines.shape+(3,),255,np.uint8)
out[ap>0]=(225,225,225)
for i in range(len(ZONES)): out[draw&(lab==i)]=cols[i]
out[draw&(lab<0)]=(255,0,255)
out[(eff>0)&((lines|ap)>0)]=(190,190,190)
for i,(k,p) in enumerate(ZONES):
    cv2.polylines(out,[np.array(p,np.int32)],True,tuple(int(c) for c in cols[i]),1)
    c=np.array(p).mean(0).astype(int); cv2.putText(out,k,tuple(c),cv2.FONT_HERSHEY_SIMPLEX,0.8,tuple(int(x) for x in cols[i]),2)
cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else 'zones.png', out[:,:,::-1])
print('non assignés:', int((draw&(lab<0)).sum()))
