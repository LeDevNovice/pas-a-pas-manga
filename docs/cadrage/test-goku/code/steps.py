import cv2, numpy as np
from draw import *
L=np.load('layers.npz'); lines=L['lines']; aplats=L['aplats']; small=L['small']; big=L['big']
def polymask(polys):
    m=np.zeros((H,W),np.uint8)
    for p in polys: cv2.fillPoly(m,[np.array(p,np.int32)],1)
    return m
eff=polymask(EFFECTS); face=polymask([FACE])
M={}
M['face']=lines*face*(1-eff)
bas=polymask([[(230,1500),(1000,1480),(1000,1920),(230,1920)],[(1000,1240),(1255,1200),(1255,1920),(1000,1920)]])
edge=(cv2.dilate(aplats,np.ones((5,5),np.uint8))-aplats)
edge=cv2.morphologyEx(edge,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
M['formes']=np.clip(big*(1-face)*(1-eff)*(1-bas) + edge*(1-eff)*(1-face),0,1)
M['trait']=lines*(1-small)*(1-eff)*(1-face)*(1-(big*(1-bas)))
M['aplats']=aplats*(1-eff)
M['hach']=np.clip(small*(1-eff)*(1-face) + (lines|aplats)*eff,0,1)
base=Image.open('../cadrage/exemples/02-dbz-goku-ssj-freeza.jpg').convert('RGB')
FADE=Image.blend(Image.new('RGB',base.size,'white'),base,0.30)

CONS=['frame','masses','points','head','body','checks1','checks2']
CFN={'frame':c_frame,'masses':c_masses,'points':c_points,'head':c_head,'body':c_body,
     'checks1':lambda d,c:c_checks(d,c,CHECKS_1),'checks2':lambda d,c:c_checks(d,c,CHECKS_2)}
FIN=['formes','face','trait','aplats','hach']

def paint(img, mask, col):
    a=np.array(img); a[mask.astype(bool)]=col; return Image.fromarray(a)

def render(cons_done, cons_now, fin_done, fin_now, erase=False):
    paper=Image.new('RGB',(W,H),'white'); model=FADE.copy()
    dp=ImageDraw.Draw(paper); dm=ImageDraw.Draw(model)
    if not erase:
        for k in cons_done:
            if k.startswith('checks'): continue
            CFN[k](dp,(185,185,185)); CFN[k](dm,(170,170,170))
    for k in fin_done: paper=paint(paper,M[k],BLACK)
    for k in fin_now:  paper=paint(paper,M[k],RED); model=paint(model,M[k],RED)
    dp=ImageDraw.Draw(paper); dm=ImageDraw.Draw(model)
    for k in cons_now:
        col = BLUE if k.startswith('checks') else RED
        CFN[k](dp,col); CFN[k](dm,col)
    if erase: dp.rectangle([2,2,W-3,H-3], outline=(60,60,60), width=4)
    return model, paper

def compose(model, paper, title, out):
    w,h=620,948
    m=model.resize((w,h),Image.LANCZOS); p=paper.resize((w,h),Image.LANCZOS)
    canvas=Image.new('RGB',(2*w+60,h+70),(245,243,238))
    d=ImageDraw.Draw(canvas); f=font(24)
    d.text((20,18),"Sur le modèle",fill=(60,60,60),font=f); d.text((w+40,18),"Sur ta feuille",fill=(60,60,60),font=f)
    canvas.paste(m,(20,55)); canvas.paste(p,(w+40,55))
    d.rectangle([20,55,20+w,55+h],outline=(120,120,120)); d.rectangle([w+40,55,2*w+40,55+h],outline=(120,120,120))
    canvas.save(out, quality=88)

STEPS=[
 ('01', [],[ 'frame'],[],[]),
 ('02', ['frame'],['masses'],[],[]),
 ('03', ['frame','masses'],['points'],[],[]),
 ('04', ['frame','masses','points'],['checks1'],[],[]),
 ('05', ['frame','masses','points'],['head'],[],[]),
 ('06', ['frame','masses','points','head'],['body'],[],[]),
 ('07', ['frame','masses','points','head','body'],['checks2'],[],[]),
 ('08', ['frame','points','head','body'],[],[],['formes']),
 ('09', ['frame','points','head','body'],[],['formes'],['face']),
 ('10', ['frame','points','head','body'],[],['formes','face'],['trait']),
 ('11', ['frame','points','head','body'],[],['formes','face','trait'],['aplats']),
 ('12', ['frame','points','head','body'],[],['formes','face','trait','aplats'],['hach']),
]
import os; os.makedirs('steps',exist_ok=True)
for sid,done,now,fdone,fnow in STEPS:
    model,paper=render(done,now,fdone,fnow)
    compose(model,paper,sid,f'steps/etape-{sid}.jpg')
# final : gommage
model,paper=render([],[],FIN,[],erase=True)
compose(base, paper, '13', 'steps/etape-13.jpg')
print('done')
