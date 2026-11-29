import cv2, numpy as np, math
from PIL import Image, ImageDraw, ImageFont
from geom import *
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(s): return ImageFont.truetype(FONT, s)
GRAY=(150,150,150); RED=(225,40,25); BLUE=(20,110,230); BLACK=(0,0,0); GREEN=(0,150,80)

def ellipse_pts(c, ax, ang, n=72):
    a=math.radians(ang); out=[]
    for i in range(n+1):
        t=2*math.pi*i/n; x=ax[0]*math.cos(t); y=ax[1]*math.sin(t)
        out.append((c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a)))
    return out
def smooth(pts, n=20):
    # Catmull-Rom
    if len(pts)<3: return pts
    P=[pts[0]]+list(pts)+[pts[-1]]; out=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for j in range(n):
            t=j/n; t2=t*t; t3=t2*t
            out.append(tuple(0.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t2+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t3) for k in range(2)))
    out.append(pts[-1]); return out
def limb(a,b,hw):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); nx,ny=-dy/L*hw,dx/L*hw
    return [[(a[0]+nx,a[1]+ny),(b[0]+nx*0.85,b[1]+ny*0.85)],[(a[0]-nx,a[1]-ny),(b[0]-nx*0.85,b[1]-ny*0.85)]]

def dashed(d, p, q, col, w=3, dash=14):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(1,int(L//dash))
    for i in range(0,n,2):
        a=(p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*min(i+1,n)/n, p[1]+(q[1]-p[1])*min(i+1,n)/n)
        d.line([a,b], fill=col, width=w)

# --- couches de construction, chacune = fonction(d, couleur)
def c_frame(d,col):
    d.rectangle([2,2,W-3,H-3], outline=col, width=6)
    for x in THIRDS_X: d.line([(x,0),(x,H)], fill=col, width=2)
    for y in THIRDS_Y: d.line([(0,y),(W,y)], fill=col, width=2)
def c_masses(d,col):
    for k,poly in MASSES.items(): d.line(poly+[poly[0]], fill=col, width=6, joint="curve")
    d.line(smooth(SPINE), fill=col, width=7); d.line(ARM_AXIS, fill=col, width=7)
def c_points(d,col,labels=True):
    f=font(30)
    for k,(p,_) in PTS.items():
        d.ellipse([p[0]-9,p[1]-9,p[0]+9,p[1]+9], fill=col)
        if labels: d.text((p[0]+12,p[1]-34), k, fill=col, font=f)
def c_head(d,col):
    (c,r)=CRANE; d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r], outline=col, width=6)
    d.line(smooth(BROW), fill=col, width=6); d.line(smooth(FACE_AXIS), fill=col, width=6)
    d.line(smooth(JAW), fill=col, width=6); d.line(ellipse_pts(*EAR), fill=col, width=6)
def c_body(d,col):
    for seg in NECK: d.line(seg, fill=col, width=6)
    d.line(SHOULDERS, fill=col, width=6); d.line(ellipse_pts(*RIBCAGE), fill=col, width=6)
    d.line(HIPS, fill=col, width=6)
    for (a,b,hw) in (UPPER_ARM, FOREARM):
        for s in limb(a,b,hw): d.line(s, fill=col, width=6)
        ends = ((a,hw),(b,hw*0.85)) if (a,b,hw)==UPPER_ARM else ((b,hw*0.85),)
        for p,h in ends: d.ellipse([p[0]-h*0.55,p[1]-h*0.55,p[0]+h*0.55,p[1]+h*0.55], outline=col, width=3)
    d.line(FIST_L+[FIST_L[0]], fill=col, width=6)
    d.line(FIST_R_BOX+[FIST_R_BOX[0]], fill=col, width=6)
    d.line(smooth(KNUCKLES), fill=col, width=6); d.line(smooth(PHALANGES), fill=col, width=6)
def c_checks(d,col,checks):
    for i,(txt,pts) in enumerate(checks):
        if len(pts)==4:
            dashed(d,pts[0],pts[1],col,4); dashed(d,pts[2],pts[3],col,4)
        else: dashed(d,pts[0],pts[1],col,4)
