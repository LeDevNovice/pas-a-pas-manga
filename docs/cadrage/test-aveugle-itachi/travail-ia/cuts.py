import numpy as np, cv2, json, sys
L=np.load('couches.npz'); ap=L['aplats'].astype(np.uint8)
def thick(poly,w=2):
    m=np.zeros(ap.shape,np.uint8); cv2.polylines(m,[np.array(poly,np.int32)],False,1,w); return m.astype(bool)
cuts=json.load(open('travail/cuts.json'))
cm=np.zeros(ap.shape,bool)
for c in cuts.values(): cm|=thick(c)
a=ap.astype(bool)&~cm
a[:, :700]=False
n,cl,st,_=cv2.connectedComponentsWithStats(a.astype(np.uint8),8)
from PIL import Image
im=np.array(Image.open('case.jpg').convert('RGB')); fade=(im*0.5+127).astype(np.uint8)
pal=[(230,25,75),(60,180,75),(0,130,200),(245,130,48),(145,30,180),(0,170,170),(240,50,230),(128,128,0)]
k=0
for i in sorted(range(1,n),key=lambda i:-st[i,4]):
    if st[i,4]<80: continue
    c=(cl==i).astype(np.uint8); ring=c.astype(bool)&~(cv2.erode(c,np.ones((5,5),np.uint8))>0)
    print(i,st[i].tolist(),'ring',ring.sum())
    fade[c==1]=pal[k%8]; k+=1
fade[cm]=(255,255,0)
Image.fromarray(fade[40:573,700:1200]).resize((900,959)).save('travail/cuts.jpg')
for p in [(884,380),(884,340),(870,250),(960,350),(1020,300),(990,250),(930,300),(1080,300),(860,380)]:
    print(p, cl[p[1],p[0]], ap[p[1],p[0]])
np.save('travail/cutmask.npy',cm)
