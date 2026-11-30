import sys, os; sys.path.insert(0,'.'); sys.path.insert(0,'..')
import numpy as np, cv2, math
from PIL import Image, ImageDraw
from geom import *
from draw import c_frame,c_masses,c_points,c_head,c_body,c_checks,dashed,font,RED,BLUE,BLACK
from zones import ZONES, zone_map_full
from checks_v2 import CHECKS_3, CHECKS_4
IMG='../../cadrage/exemples/02-dbz-goku-ssj-freeza.jpg'
L=np.load('../layers.npz'); lines=L['lines'].astype(bool); ap=L['aplats'].astype(bool); small=L['small'].astype(bool)
H_,W_=lines.shape
eff=np.zeros((H_,W_),np.uint8)
for p in EFFECTS: cv2.fillPoly(eff,[np.array(p,np.int32)],1)
eff=eff.astype(bool)
lab=zone_map_full(); NAMES=[k for k,_ in ZONES]
# aplats par composante -> zone propriétaire
n,cl,st,_=cv2.connectedComponentsWithStats((ap&~eff).astype(np.uint8),8)
AP={}
owner={}
for i in range(1,n):
    if st[i,4]<300: continue
    z=np.bincount(lab[cl==i],minlength=len(ZONES)); k=NAMES[int(z.argmax())]
    if k in ('cou','bras_haut','poing_av','pantalon'): k='maillot'
    owner[i]=k
for k in set(owner.values()):
    m=np.isin(cl,[i for i,v in owner.items() if v==k]); AP[k]=m
edge_all=(cv2.dilate(ap.astype(np.uint8),np.ones((5,5),np.uint8))>0)&~ap
FACEHAIR={'oeil','nez','bouche','joue','oreille','front','meches_g','meches_d'}
M={}
for i,k in enumerate(NAMES):
    z=(lab==i)&~eff
    part=lines&z
    if k not in FACEHAIR: part&=~small
    m=part.copy()
    if k in AP:
        e=AP[k]&~(cv2.erode(AP[k].astype(np.uint8),np.ones((5,5),np.uint8))>0)
        m|=e
    M[k]=m
# les bords d'aplats déjà pris par une zone ne sont pas redessinés ailleurs
ALLPARTS=np.zeros((H_,W_),bool)
for k in NAMES: ALLPARTS|=M[k]
M['hach']=(small&~eff)&~ALLPARTS
M['effets']=((lines|ap)&eff)
for k in AP: M['ap_'+k]=AP[k]
HB=(95,95,95); DONE_MODEL=(150,150,150)
base=Image.open(IMG).convert('RGB')
FADE=Image.blend(Image.new('RGB',base.size,'white'),base,0.30)
CFN={'frame':c_frame,'masses':c_masses,'points':c_points,'head':c_head,'body':c_body,
     'checks1':lambda d,c:c_checks(d,c,CHECKS_1),'checks2':lambda d,c:c_checks(d,c,CHECKS_2),
     'checks3':lambda d,c:c_checks(d,c,CHECKS_3),'checks4':lambda d,c:c_checks(d,c,CHECKS_4)}
def paint(img,mask,col):
    a=np.array(img); a[mask]=col; return Image.fromarray(a)
def render(cons_done,cons_now,sketch_done,ink_done,now,erase=False,now_col=RED):
    paper=Image.new('RGB',(W_,H_),'white'); model=FADE.copy()
    dp=ImageDraw.Draw(paper); dm=ImageDraw.Draw(model)
    if not erase:
        for k in cons_done:
            CFN[k](dp,(200,200,200)); CFN[k](dm,(175,175,175))
    for k in sketch_done: paper=paint(paper,M[k],HB)
    for k in ink_done: paper=paint(paper,M[k],BLACK)
    for k in now: paper=paint(paper,M[k],now_col); model=paint(model,M[k],now_col)
    dp=ImageDraw.Draw(paper); dm=ImageDraw.Draw(model)
    for k in cons_now:
        col=BLUE if k.startswith('checks') else RED
        CFN[k](dp,col); CFN[k](dm,col)
    if erase: dp.rectangle([2,2,W_-3,H_-3],outline=(60,60,60),width=4)
    # version épurée pour le zoom : l'original estompé, la partie en cours, les repères en petits points
    zm=FADE.copy()
    for k in now: zm=paint(zm,M[k],now_col)
    dz=ImageDraw.Draw(zm); f=font(20)
    for k2,(p,_) in PTS.items():
        dz.ellipse([p[0]-5,p[1]-5,p[0]+5,p[1]+5],fill=(240,140,0)); dz.text((p[0]+7,p[1]+4),k2,fill=(220,120,0),font=f)
    for k in cons_now:
        if k.startswith('checks'): CFN[k](dz,BLUE)
    if 'head' in cons_now: CFN['head'](dz,RED)
    return model,paper,zm
def bbox(keys,pad=60):
    m=np.zeros((H_,W_),bool)
    for k in keys: m|=M[k]
    ys,xs=np.where(m)
    if len(xs)==0: return None
    x0,x1,y0,y1=xs.min()-pad,xs.max()+pad,ys.min()-pad,ys.max()+pad
    return max(0,x0),max(0,y0),min(W_,x1),min(H_,y1)
def zoom_panel(model,box,w,h):
    x0,y0,x1,y1=box
    # même rapport que le panneau
    bw,bh=x1-x0,y1-y0; r=w/h
    if bw/bh>r: nh=bw/r; cy=(y0+y1)/2; y0,y1=cy-nh/2,cy+nh/2
    else: nw=bh*r; cx=(x0+x1)/2; x0,x1=cx-nw/2,cx+nw/2
    if x0<0: x1-=x0; x0=0
    if y0<0: y1-=y0; y0=0
    if x1>W_: x0-=x1-W_; x1=W_
    if y1>H_: y0-=y1-H_; y1=H_
    x0,y0=max(0,x0),max(0,y0)
    z=model.crop((int(x0),int(y0),int(x1),int(y1))).resize((w,h),Image.LANCZOS)
    d=ImageDraw.Draw(z); s=w/(x1-x0); f=font(15)
    c0=math.ceil(x0/PX_PER_CM); c1=math.floor(x1/PX_PER_CM)
    for c in range(c0,c1+1):
        X=(c*PX_PER_CM-x0)*s; d.line([(X,0),(X,h)],fill=(60,150,60),width=1); d.text((X+3,3),f"{c}",fill=(30,120,30),font=f)
    r0=math.ceil(y0/PX_PER_CM); r1=math.floor(y1/PX_PER_CM)
    for c in range(r0,r1+1):
        Y=(c*PX_PER_CM-y0)*s; d.line([(0,Y),(w,Y)],fill=(60,150,60),width=1); d.text((3,Y+2),f"{c}",fill=(30,120,30),font=f)
    return z
def compose(model,paper,out,zoom_keys=None,zoom_box=None,zm=None):
    w,h=500,765
    panels=[("Sur le modèle",model.resize((w,h),Image.LANCZOS)),("Sur ta feuille",paper.resize((w,h),Image.LANCZOS))]
    box=zoom_box or (bbox(zoom_keys) if zoom_keys else None)
    if box: panels.append(("Zoom · grille de 1 cm",zoom_panel(zm or model,box,w,h)))
    canvas=Image.new('RGB',(len(panels)*(w+20)+20,h+70),(245,243,238)); d=ImageDraw.Draw(canvas); f=font(22)
    for j,(t,im) in enumerate(panels):
        x=20+j*(w+20); d.text((x,18),t,fill=(60,60,60),font=f); canvas.paste(im,(x,55)); d.rectangle([x,55,x+w,55+h],outline=(120,120,120))
    canvas.save(out,quality=80)
