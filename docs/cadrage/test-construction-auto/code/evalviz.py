import json, cv2, numpy as np, itertools
IMGS = {"goku": "/home/claude/cadrage/exemples/02-dbz-goku-ssj-freeza.jpg",
        "kamehameha": "/home/claude/cadrage/exemples/01-dbz-kamehameha-pere-fils.jpg",
        "itachi": "/home/claude/cadrage/exemples/03-naruto-itachi-sasuke.jpg"}
o = json.load(open('detect/results.json')); PXCM = 69.77
GT = {"nose":(415,660),"eye":(478,582),"ear":(692,560),"shoulderE":(430,885),"shoulderK":(1090,630),"elbow":(520,1330),"wrist":(180,1262)}
def d(a,b): return float(np.hypot(a[0]-b[0],a[1]-b[1]))
def score(p):
    e={}
    g=lambda n: p[n][:2] if n in p else None
    e["nose"]=d(g("nose"),GT["nose"])
    e["eye"]=min(d(g("l_eye"),GT["eye"]),d(g("r_eye"),GT["eye"]))
    e["ear"]=min(d(g("l_ear"),GT["ear"]),d(g("r_ear"),GT["ear"]))
    a=d(g("l_shoulder"),GT["shoulderE"])+d(g("r_shoulder"),GT["shoulderK"]); b=d(g("r_shoulder"),GT["shoulderE"])+d(g("l_shoulder"),GT["shoulderK"])
    if a<b: e["shoulderE"],e["shoulderK"]=d(g("l_shoulder"),GT["shoulderE"]),d(g("r_shoulder"),GT["shoulderK"])
    else: e["shoulderE"],e["shoulderK"]=d(g("r_shoulder"),GT["shoulderE"]),d(g("l_shoulder"),GT["shoulderK"])
    e["elbow"]=min(d(g("l_elbow"),GT["elbow"]),d(g("r_elbow"),GT["elbow"]))
    e["wrist"]=min(d(g("l_wrist"),GT["wrist"]),d(g("r_wrist"),GT["wrist"]))
    return {k:round(v/PXCM,2) for k,v in e.items()}
res={}
v=o["goku"]
for meth,poses in (("mediapipe",v["mediapipe"]),("dwpose_full",v["dwpose"]["dwpose_full"])):
    best=None
    for p in poses:
        s=score(p); m=np.mean(list(s.values()))
        if best is None or m<best[0]: best=(m,s)
    res[meth]=best
    print(meth, "moyenne cm:", round(best[0],2) if best else None, best[1] if best else None)
# visage anime
f=v["animeface"][0]; kps=np.array(f["kps"])[:,:2]
for name in ("nose","eye","ear"):
    dd=np.min(np.hypot(kps[:,0]-GT[name][0],kps[:,1]-GT[name][1]))/PXCM
    print("animeface plus proche de",name,":",round(dd,2),"cm")
print("animeface bbox", [round(x) for x in f["bbox"][:4]], "score", round(f["bbox"][4],2))
json.dump(res,open('detect/goku_scores.json','w'),indent=1)
# Surimpressions
SK=[("l_shoulder","r_shoulder"),("l_shoulder","l_elbow"),("l_elbow","l_wrist"),("r_shoulder","r_elbow"),("r_elbow","r_wrist"),("l_shoulder","l_hip"),("r_shoulder","r_hip"),("l_hip","r_hip"),("nose","l_eye"),("nose","r_eye"),("l_eye","l_ear"),("r_eye","r_ear")]
COL=[(0,0,230),(0,140,0),(200,0,160)]
for k,pth in IMGS.items():
    img=cv2.imread(pth); fade=cv2.addWeighted(img,0.45,np.full_like(img,255),0.55,0)
    tiles=[]
    for meth,poses in (("MediaPipe",o[k]["mediapipe"]),("DWPose (image entiere)",o[k]["dwpose"]["dwpose_full"]),("Visage anime (hysts)",None)):
        t=fade.copy()
        if poses is None:
            for fc in o[k]["animeface"]:
                x0,y0,x1,y1,sc=fc["bbox"]; cv2.rectangle(t,(int(x0),int(y0)),(int(x1),int(y1)),(200,0,160),3)
                cv2.putText(t,f"{sc:.2f}",(int(x0),int(y0)-8),cv2.FONT_HERSHEY_SIMPLEX,1.2,(200,0,160),3)
                for x,y,s in fc["kps"]: cv2.circle(t,(int(x),int(y)),5,(200,0,160),-1)
        else:
            for i,p in enumerate(poses):
                c=COL[i%3]
                for a,b in SK:
                    if a in p and b in p: cv2.line(t,tuple(map(int,p[a][:2])),tuple(map(int,p[b][:2])),c,4)
                for n,(x,y,s) in [(n,p[n]) for n in p if n!="face68"]: cv2.circle(t,(int(x),int(y)),8,c,-1)
        if k=="goku":
            for n,(x,y) in GT.items(): cv2.drawMarker(t,(x,y),(0,170,255),cv2.MARKER_CROSS,40,5)
        cv2.putText(t,meth,(15,45),cv2.FONT_HERSHEY_SIMPLEX,1.4,(0,0,0),4)
        h=700; tiles.append(cv2.resize(t,(int(t.shape[1]*h/t.shape[0]),h)))
    cv2.imwrite(f"detect/viz_{k}.jpg",np.hstack(tiles))
