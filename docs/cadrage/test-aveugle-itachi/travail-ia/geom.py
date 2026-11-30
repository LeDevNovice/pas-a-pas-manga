"""Calcule les polygones de coupe (a_omettre) : coupes droites + bandes de contour (astuce des liserés)."""
import numpy as np, cv2, json
L=np.load('couches.npz'); AP=L['aplats'].astype(bool)
H,W=AP.shape
def poly_mask(polys):
    m=np.zeros((H,W),np.uint8)
    for p in polys: cv2.fillPoly(m,[np.array(p,np.int32)],1)
    return m.astype(bool)
def line_mask(pts,t=2):
    m=np.zeros((H,W),np.uint8); cv2.polylines(m,[np.array(pts,np.int32)],False,1,t); return m.astype(bool)
cuts=json.load(open('travail/cuts.json'))
perso=poly_mask(json.load(open('travail/perso.json')))
cm=np.zeros((H,W),bool)
for c in cuts.values(): cm|=line_mask(c)
def comps(cm):
    a=(AP&perso&~cm).astype(np.uint8); n,cl,st,_=cv2.connectedComponentsWithStats(a,8); return n,cl,st
n,cl,st=comps(cm)
seeds={'crane':(940,100),'joue':(990,250),'centrale':(870,250),'gauche':(785,300),'menton':(900,480),'corps':(800,560),'queue':(1180,320)}
cid={k:cl[y,x] for k,(x,y) in seeds.items()}
print('comps',cid)
def disk(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
# régions blanches et composantes concernées
regions=json.load(open('travail/regions.json'))
strips={}
for nom,R in regions.items():
    P=poly_mask([R['poly']])
    free=(P&~AP).astype(np.uint8)
    n2,cl2=cv2.connectedComponents(free,connectivity=4)
    Wm=np.zeros((H,W),bool)
    for (x,y) in R['graines']: Wm|=(cl2==cl2[y,x])&(cl2[y,x]>0)
    sel=np.isin(cl,[cid[k] for k in R['contre']])
    D3=cv2.dilate(Wm.astype(np.uint8),disk(R.get('r',3)))>0
    D6=cv2.dilate(Wm.astype(np.uint8),disk(R.get('r',3)+3))>0
    if 'limite' in R: lim=poly_mask([R['limite']])
    else: lim=np.ones((H,W),bool)
    ring=D6&~D3&sel&lim
    cm|=ring
    strips[nom]=(D3&sel&lim)
for c in json.load(open('travail/coupes_fines.json')).values(): cm|=line_mask(c)
n,cl,st=comps(cm)
for nom,s in strips.items():
    ids=set(np.unique(cl[s&(cl>0)]))
    print(nom,[(int(i),int(st[i,4])) for i in ids])
# polygones des coupes par tuiles
polys=[]
T=24
for ty in range(0,H,T):
    for tx in range(0,W,T):
        sub=np.zeros((H,W),np.uint8); sub[ty:ty+T,tx:tx+T]=cm[ty:ty+T,tx:tx+T]
        if not sub.any(): continue
        cs,_=cv2.findContours(sub,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        for c in cs:
            p=c[:,0,:].tolist()
            if len(p)<3:
                x0,y0=c[:,0,:].min(0); x1,y1=c[:,0,:].max(0); p=[[int(x0),int(y0)],[int(x1),int(y0)],[int(x1),int(y1)],[int(x0),int(y1)]]
            polys.append(p)
back=poly_mask(polys)
print('coupes px',int(cm.sum()),'repro',int(back.sum()),'manquants',int((cm&~back).sum()),'en trop',int((back&~cm).sum()),'trop sur encre',int((back&~cm&AP).sum()),'npoly',len(polys))
json.dump(polys,open('travail/coupes_poly.json','w'))
