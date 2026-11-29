import json, sys, numpy as np
PX=69.77
GT={"nose_tip":(415,660),"visible_eye":(478,582),"chin":(545,800),"ear_center":(692,560),"neck_base":(790,868),
    "shoulder_arm":(430,885),"elbow_arm":(520,1330),"wrist_arm":(180,1262),"other_shoulder":(1090,630),
    "foreground_fist_center":(1080,960),"belt_knot":(950,1240)}
GTC=(600,555,165)
def score(name, pts, cr):
    e={k:np.hypot(pts[k][0]-v[0],pts[k][1]-v[1])/PX for k,v in GT.items() if k in pts}
    face=[e[k] for k in ("nose_tip","visible_eye","chin","ear_center")]
    body=[e[k] for k in GT if k not in ("nose_tip","visible_eye","chin","ear_center")]
    ce=np.hypot(cr[0]-GTC[0],cr[1]-GTC[1])/PX
    print(f"\n== {name} ==  moyenne {np.mean(list(e.values())):.2f} cm | visage {np.mean(face):.2f} | corps {np.mean(body):.2f} | max {max(e.values()):.2f} | centre crâne {ce:.2f} cm, rayon {cr[2]} vs {GTC[2]}")
    print("  ", {k:round(v,2) for k,v in e.items()})
    print("   sous 0,5 cm :", sum(v<0.5 for v in e.values()), "/", len(e), "| sous 1 cm :", sum(v<1 for v in e.values()))
    return e
if __name__=="__main__":
  R=json.load(open(sys.argv[1]))
  for n,d in R.items(): score(n,d["points"],d["cranium"])
