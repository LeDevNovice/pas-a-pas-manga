import numpy as np, cv2, json, sys
L=np.load('couches.npz'); ap=L['aplats'].astype(np.uint8); ink=L['ink'].astype(np.uint8)
n,cl,st,_=cv2.connectedComponentsWithStats(ap,8)
m=((cl==1)|(cl==3)).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
cv2.fillPoly(m,[np.array([(845,330),(1000,230),(1185,340),(1190,572),(900,572),(870,450)],np.int32)],1)
m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
c=max(cs,key=cv2.contourArea)
p=cv2.approxPolyDP(c,1.5,True)[:,0,:]
print(len(p))
json.dump(p.tolist(),open('travail/silh.json','w'))
# overlay
im=cv2.imread('case.jpg'); ov=im.copy()
cv2.polylines(ov,[p.reshape(-1,1,2)],True,(0,0,255),1)
ov=cv2.resize(ov[0:573,600:1200],None,fx=1.6,fy=1.6); cv2.imwrite('travail/silh.jpg',ov)
