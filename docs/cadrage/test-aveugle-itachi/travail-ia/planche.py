import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
# usage: planche.py out.jpg id:x0,y0,x1,y1 ...
out=sys.argv[1]; ims=[]
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",16)
for a in sys.argv[2:]:
    pid,box=a.split(':',1) if a.count(':')==1 else (a.rsplit(':',1)[0],a.rsplit(':',1)[1])
    b=box.split(',')
    subprocess.run(['python3','outils/verifier.py',pid]+b,capture_output=True)
    im=Image.open('verif_'+pid.replace(':','_')+'.jpg'); im.thumbnail((560,560))
    d=ImageDraw.Draw(im); d.text((5,5),pid,fill=(255,0,0),font=f); ims.append(im)
W=sum(i.size[0] for i in ims[:3]); 
rows=[ims[i:i+3] for i in range(0,len(ims),3)]
Wt=max(sum(i.size[0] for i in r) for r in rows); Ht=sum(max(i.size[1] for i in r) for r in rows)
P=Image.new('RGB',(Wt,Ht),'white'); y=0
for r in rows:
    x=0
    for i in r: P.paste(i,(x,y)); x+=i.size[0]
    y+=max(i.size[1] for i in r)
P.save(out); print(out,P.size)
