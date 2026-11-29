import json, cv2, numpy as np
from score import GT, GTC
R=json.load(open('results.json'))
img=cv2.imread('/home/claude/llmtest/case.jpg'); base=cv2.addWeighted(img,0.4,np.full_like(img,255),0.6,0)
tiles=[]
for name,d in R.items():
    t=base.copy()
    cv2.circle(t,GTC[:2],GTC[2],(0,170,255),3); cv2.circle(t,tuple(d["cranium"][:2]),d["cranium"][2],(220,40,40),3)
    for k,g in GT.items():
        p=tuple(map(int,d["points"][k])); cv2.line(t,g,p,(220,40,40),2)
        cv2.drawMarker(t,g,(0,170,255),cv2.MARKER_CROSS,34,5); cv2.circle(t,p,10,(220,40,40),-1)
    cv2.putText(t,name,(15,50),cv2.FONT_HERSHEY_SIMPLEX,1.5,(0,0,0),4)
    tiles.append(cv2.resize(t,(418,640)))
cv2.imwrite('comparaison.jpg',np.hstack(tiles))
