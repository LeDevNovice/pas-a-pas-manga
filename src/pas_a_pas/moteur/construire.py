"""Construit le pas-à-pas (images + HTML) à partir d'un analyse.json produit à l'aveugle.
Usage : cd <dossier de la case> && python3 /home/claude/blind/rendu/construire.py sortie.html"""
import sys, os, re, math, base64, html
sys.path.insert(0,'outils')
import numpy as np
from PIL import Image, ImageDraw
from moteur import Moteur, charger, charger_couches, font
A=charger(); E=Moteur(A,charger_couches()); OUT=sys.argv[1]
os.makedirs('etapes',exist_ok=True)
RED=(225,40,25); BLUE=(20,110,230); HB=(95,95,95); BLACK=(0,0,0); GRAY=(190,190,190)
def cmtxt(v): return f"{v:.1f}".replace('.',',')
def sub(t):
    if not t: return ""
    t=re.sub(r"\{P:\s*([\d.]+)\s*,\s*([\d.]+)\s*\}",lambda m:"(%s ; %s)"%tuple(map(cmtxt,E.cm(float(m[1]),float(m[2])))),t)
    t=re.sub(r"\{X:\s*([\d.]+)\s*\}",lambda m:cmtxt(E.cm(float(m[1]),E.y0)[0]),t)
    t=re.sub(r"\{Y:\s*([\d.]+)\s*\}",lambda m:cmtxt(E.cm(E.x0,float(m[1]))[1]),t)
    t=re.sub(r"\{D:\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*\}",lambda m:cmtxt(math.hypot(float(m[3])-float(m[1]),float(m[4])-float(m[2]))/E.ppc),t)
    return t
base=Image.open('case.jpg').convert('RGB')
FADE_IN=Image.blend(Image.new('RGB',base.size,'white'),base,0.35)
FADE_OUT=Image.blend(Image.new('RGB',base.size,'white'),base,0.10)
g=np.array(E.garde)
# les aplats se remplissent en entier : on rebouche les fines coupes de découpage à l'intérieur du noir
import cv2
_full=E.ap&E.perso
for k in [k for k in E.M if k.startswith('_aplat_')]:
    E.M[k]=E.M[k]|(_full&(cv2.dilate(E.M[k].astype(np.uint8),np.ones((7,7),np.uint8))>0))
MODEL=Image.fromarray(np.where(np.array(E.perso)[...,None],np.array(FADE_IN),np.array(FADE_OUT)))
def paint(im,m,col):
    a=np.array(im); a[m]=col; return Image.fromarray(a)
def render(cons_done,cons_now,sketch,ink,now,erase=False):
    model=MODEL.copy(); paper=Image.new('RGB',base.size,'white')
    dm,dp=ImageDraw.Draw(model),ImageDraw.Draw(paper)
    if not erase:
        for q in cons_done: E.dessiner(dm,q,(160,160,160),2,False); E.dessiner(dp,q,(205,205,205),2,False)
    for k in sketch: paper=paint(paper,E.M[k],HB)
    for k in ink: paper=paint(paper,E.M[k],BLACK)
    for k in now: paper=paint(paper,E.M[k],RED); model=paint(model,E.M[k],RED)
    dm,dp=ImageDraw.Draw(model),ImageDraw.Draw(paper)
    for q in cons_now:
        c=BLUE if q.startswith('controle') else RED
        E.dessiner(dm,q,c,2); E.dessiner(dp,q,c,2)
    E.dessiner(dp,'cadre',(120,120,120) if erase else (205,205,205),1,False)
    zm=MODEL.copy()
    for k in now: zm=paint(zm,E.M[k],RED)
    dz=ImageDraw.Draw(zm); E.dessiner(dz,'reperes',(240,130,0),1)
    for q in cons_now: E.dessiner(dz,q,BLUE if q.startswith('controle') else RED,1)
    box=(E.x0,E.y0,E.x1,E.y1)
    return model.crop(box),paper.crop(box),zm
def zoom(zm,keys,box=None,W=760,H=500):
    if box is None:
        m=np.zeros_like(E.garde)
        for k in keys: m|=E.M[k]
        ys,xs=np.where(m)
        if len(xs)==0: return None
        box=[xs.min()-25,ys.min()-25,xs.max()+25,ys.max()+25]
    x0,y0,x1,y1=box; r=W/H
    if (x1-x0)/(y1-y0)>r: nh=(x1-x0)/r; cy=(y0+y1)/2; y0,y1=cy-nh/2,cy+nh/2
    else: nw=(y1-y0)*r; cx=(x0+x1)/2; x0,x1=cx-nw/2,cx+nw/2
    IW,IH=zm.size
    if x1>IW: x0-=x1-IW; x1=IW
    if y1>IH: y0-=y1-IH; y1=IH
    if x0<0: x1-=x0; x0=0
    if y0<0: y1-=y0; y0=0
    x1=min(x1,IW); y1=min(y1,IH)
    if (x1-x0)/(y1-y0)>r: nw=(y1-y0)*r; cx=(x0+x1)/2; x0,x1=cx-nw/2,cx+nw/2
    else: nh=(x1-x0)/r; cy=(y0+y1)/2; y0,y1=cy-nh/2,cy+nh/2
    z=zm.crop((int(x0),int(y0),int(x1),int(y1))).resize((W,H),Image.LANCZOS); d=ImageDraw.Draw(z); s=W/(x1-x0); f=font(13)
    for c in range(math.ceil((x0-E.x0)/E.ppc),math.floor((x1-E.x0)/E.ppc)+1):
        X=(E.x0+c*E.ppc-x0)*s; d.line([(X,0),(X,H)],fill=(60,150,60)); d.text((X+3,3),str(c),fill=(30,120,30),font=f)
    for c in range(math.ceil((y0-E.y0)/E.ppc),math.floor((y1-E.y0)/E.ppc)+1):
        Y=(E.y0+c*E.ppc-y0)*s; d.line([(0,Y),(W,Y)],fill=(60,150,60)); d.text((3,Y+2),str(c),fill=(30,120,30),font=f)
    return z
def compose(model,paper,z,out):
    w=760; h=int(model.size[1]*w/model.size[0])
    rows=h+60+((500+50) if z else 0)
    cv=Image.new('RGB',(2*w+60,rows),(245,243,238)); d=ImageDraw.Draw(cv); f=font(20)
    for j,(t,im) in enumerate([("Sur le modèle",model),("Sur ta feuille",paper)]):
        x=20+j*(w+20); d.text((x,14),t,fill=(60,60,60),font=f); cv.paste(im.resize((w,h),Image.LANCZOS),(x,45)); d.rectangle([x,45,x+w,45+h],outline=(120,120,120))
    if z:
        y=45+h+40; d.text((20,y-28),"Zoom · grille de 1 cm, repères en orange",fill=(60,60,60),font=f); cv.paste(z,(20,y)); d.rectangle([20,y,20+760,y+500],outline=(120,120,120))
    cv.save(out,quality=82)
PW=A.get('pourquoi',{})
P={p['id']:p for p in A['parties']}
S=[]
def st(sid,title,tool,body,why,cd=(),cn=(),sk=(),ik=(),nw=(),zk=None,zb=None,erase=False,img=True,group=None):
    S.append(dict(sid=sid,title=title,tool=tool,body=sub(body),why=sub(why),cd=list(cd),cn=list(cn),sk=list(sk),ik=list(ik),nw=list(nw),zk=zk,zb=zb,erase=erase,img=img,group=group))
c=A['cadre']
def checks(k): return "<ol>"+"".join(f"<li>{m['texte']}</li>" for m in A['controles'][k]['mesures'])+"</ol><p class='warn'>Si une mesure ne tombe pas juste, <b>corrige maintenant</b>, tant que tout est encore léger.</p>"
headbox=None
if A.get('tete',{}).get('cercles'):
    cc=A['tete']['cercles'][0]; headbox=[cc['cx']-2.2*cc['r'],cc['cy']-2*cc['r'],cc['cx']+2.2*cc['r'],cc['cy']+2.2*cc['r']]
rows="".join(f"<tr><td><b>{r['id']}</b></td><td>{html.escape(r['nom'])}</td><td>{cmtxt(E.cm(r['x'],r['y'])[0])}</td><td>{cmtxt(E.cm(r['x'],r['y'])[1])}</td></tr>" for r in A['reperes'])
st("00","Préparer et cadrer","—",A.get('preparation',''),"Choisir ce qu'on dessine avant de commencer.",img=False,group="La construction")
st("01","Le cadre et les tiers","2H, à la règle, très léger",f"<ul><li>Trace un cadre de <b>{cmtxt(c['largeur_cm'])} × {cmtxt(c['hauteur_cm'])} cm</b> sur ta feuille ({html.escape(c.get('feuille',''))}), centré. Il a exactement les proportions de la partie de la case que tu dessines.</li><li>Divise-le en tiers : verticales à {cmtxt(c['largeur_cm']/3)} et {cmtxt(2*c['largeur_cm']/3)} cm, horizontales à {cmtxt(c['hauteur_cm']/3)} et {cmtxt(2*c['hauteur_cm']/3)} cm.</li><li>Toutes les mesures partent du <b>coin haut-gauche du cadre</b> : x vers la droite, y vers le bas.</li></ul>","Des rapports simples, et le même découpage sur le modèle et sur la feuille.",cn=['cadre'])
st("02","Les grandes masses et les axes","2H, traits longs, aucun détail",A.get('texte_masses',''),PW.get('masses','Du global au local.'),cd=['cadre'],cn=['masses'])
st("03","Les repères clés","2H : un petit point et sa lettre","<p>Place chaque point à la règle depuis le coin haut-gauche du cadre :</p><table class='pts'><tr><th></th><th>Repère</th><th>x (cm)</th><th>y (cm)</th></tr>"+rows+"</table>",PW.get('reperes','La structure avant les contours.'),cd=['cadre','masses'],cn=['reperes'])
CT=A.get('controles',{})
if 'c1' in CT: st("04","✔ "+A['controles']['c1']['titre'],"œil + règle",checks('c1'),PW.get('c1','Vérifier avant de continuer.'),cd=['cadre','masses','reperes'],cn=['controle:c1'])
st("05","La tête en volume","2H",A['tete'].get('texte',''),PW.get('tete','Une couche 3D légère pour comprendre l\'orientation de la tête.'),cd=['cadre','masses','reperes'],cn=['tete'],zb=headbox)
st("06","Le corps en volume","2H",A['corps'].get('texte',''),PW.get('corps','Des volumes là où ils expliquent la forme.'),cd=['cadre','masses','reperes','tete'],cn=['corps'])
if 'c2' in CT: st("07","✔ "+A['controles']['c2']['titre'],"œil + règle",checks('c2'),PW.get('c2','Vérifier avant les traits.'),cd=['cadre','masses','reperes','tete','corps'],cn=['controle:c2'])
CD=['cadre','reperes','tete','corps']; done=[]; n=8; first=True
for item in A['sequence_croquis']:
    sid=f"{n:02d}"
    if item.startswith('controle:'):
        k=item.split(':')[1]; st(sid,"✔ "+A['controles'][k]['titre'],"œil + règle",checks(k),PW.get(k,"Vérifier avant d'aller plus loin."),cd=CD,cn=[item],sk=list(done))
    else:
        p=P[item]; st(sid,p['titre'],p.get('outil','HB, léger'),p.get('texte',''),p.get('pourquoi',''),cd=CD,sk=list(done),nw=[item],zk=[item],group="Le croquis, partie par partie" if first else None)
        done.append(item); first=False
    n+=1
head=[k for k in done if P[k].get('groupe')=='tete']; body=[k for k in done if k not in head]
apk=[k for k in E.M if k.startswith('_aplat_')]
ap_head=[k for k in apk if P[k[7:]].get('groupe')=='tete']; ap_body=[k for k in apk if k not in ap_head]
def nxt():
    global n; s=f"{n:02d}"; n+=1; return s
st(nxt(),"Repasser le trait : la tête","B à 2B","<ul><li>Tapote la construction à la mie de pain : il n'en reste qu'un fantôme.</li><li>Repasse chaque trait <b>une seule fois</b>, d'un trait décidé : contours extérieurs plus appuyés (2B), lignes intérieures plus fines (B). Pour les mèches, appuie à la base et relâche vers la pointe.</li></ul>","L'équivalent au crayon de l'encrage.",cd=['cadre'],sk=body,nw=head,group="Le trait final, les noirs et les finitions")
st(nxt(),"Repasser le trait : le corps","B à 2B","<ul><li>Même règle : un seul passage, plus appuyé sur les contours extérieurs, plus fin à l'intérieur.</li></ul>","Même principe.",cd=['cadre'],ik=head,nw=body)
if ap_head: st(nxt(),"Les aplats : la tête","4B à 6B","<ul><li>Repasse le bord de chaque zone noire avec une pointe bien taillée, puis remplis par couches croisées légères.</li></ul>","Les aplats viennent après le trait dans la chaîne du manga.",cd=['cadre'],ik=done,nw=ap_head)
if ap_body: st(nxt(),"Les aplats : le corps","4B à 6B","<ul><li>Même méthode, en commençant par la plus grande zone. Garde une feuille de brouillon sous ta main.</li></ul>","Du plus grand au plus petit.",cd=['cadre'],ik=done+ap_head,nw=ap_body)
if E.M['_hachures'].sum()>0: st(nxt(),"Les hachures","HB ou B, très bien taillé","<ul><li>Des petits traits parallèles qui suivent la forme ; même direction dans une même zone.</li></ul>","Les hachures au crayon remplacent les trames.",cd=['cadre'],ik=done+apk,nw=['_hachures'])
st(nxt(),"Gommer et contrôle final","gomme plastique taillée","<ul><li>Gomme les repères et la construction encore visibles, puis retouche les traits affaiblis.</li><li>Compare ta feuille au modèle affiché à la même taille : la silhouette d'abord, puis la tête.</li></ul>","La vérification finale par comparaison.",ik=done+apk+['_hachures'],erase=True)
for s in S:
    if not s['img']: continue
    m,p,zm=render(s['cd'],s['cn'],s['sk'],s['ik'],s['nw'],s['erase'])
    if s['erase']: m=base.crop((E.x0,E.y0,E.x1,E.y1))
    z=zoom(zm,s['zk'],s['zb']) if (s['zk'] or s['zb']) else None
    compose(m,p,z,f"etapes/etape-{s['sid']}.jpg")
def img(p): return "data:image/jpeg;base64,"+base64.b64encode(open(p,'rb').read()).decode()
nav=""; body_html=""
for s in S:
    if s['group']: body_html+=f"<h2 class='group'>{html.escape(s['group'])}</h2>"; nav+=f"<span class='sep'>{html.escape(s['group'].split(',')[0])}</span>"
    nav+=f"<a href='#s{s['sid']}'{' class=chk' if '✔' in s['title'] else ''}>{s['sid']}</a>"
    body_html+=f"<section class='step' id='s{s['sid']}'><h3><span class='num'>{s['sid']}</span>{html.escape(s['title'])}</h3><p class='tool'>Outil : {html.escape(s['tool'])}</p>{s['body']}<p class='why'><b>Pourquoi :</b> {s['why']}</p>"
    if s['img']: body_html+=f"<img loading='lazy' src='{img('etapes/etape-'+s['sid']+'.jpg')}'>"
    body_html+="</section>\n"
nctl=sum('✔' in s['title'] for s in S)
page=f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pas-à-pas à l'aveugle — {html.escape(A['personnage']['nom'])}</title><style>
body{{font-family:Georgia,serif;background:#f5f3ee;color:#222;margin:0;line-height:1.55}} header{{background:#1d1d1d;color:#f5f3ee;padding:26px 6vw}} header h1{{margin:0 0 6px;font-size:1.6em}} header p{{margin:4px 0;opacity:.85}}
nav{{position:sticky;top:0;background:#2b2b2b;padding:8px 4vw;display:flex;gap:5px;flex-wrap:wrap;align-items:center;z-index:2}} nav a{{color:#fff;text-decoration:none;font-family:system-ui;font-size:.8em;padding:3px 7px;border-radius:4px;background:#444}} nav a.chk{{background:#1f5fbf}} nav .sep{{color:#bbb;font-family:system-ui;font-size:.75em;margin:0 4px 0 10px}}
main{{max-width:1600px;margin:0 auto;padding:10px 3vw 60px}} h2.group{{font-family:system-ui;margin:36px 0 0;padding:8px 0;border-bottom:3px solid #222}}
.step{{background:#fff;margin:20px 0;padding:18px 22px;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.08)}} .step h3{{margin:0 0 6px}} .num{{display:inline-block;background:#e0301e;color:#fff;font-family:system-ui;font-size:.8em;padding:2px 9px;border-radius:4px;margin-right:10px}}
.tool{{font-family:system-ui;font-size:.85em;color:#666}} .why{{font-size:.92em;background:#f2f6fb;border-left:3px solid #1f6fe0;padding:8px 12px}} .warn{{background:#fff4e5;border-left:3px solid #e08a00;padding:8px 12px}}
.step img{{width:100%;margin-top:12px;border:1px solid #ddd}} table{{border-collapse:collapse;font-family:system-ui;font-size:.9em}} td,th{{border:1px solid #ddd;padding:4px 8px}} .legend{{font-family:system-ui;font-size:.9em;background:#fff;border-left:4px solid #e0301e;padding:10px 14px;margin:18px 0}}
</style></head><body><header><h1>Pas-à-pas : {html.escape(A['personnage']['nom'])}</h1>
<p><b>Produit à l'aveugle</b> : toute l'analyse (cadre, repères, volumes, contrôles, découpage en parties, consignes) a été faite par une IA seule, sans voir le travail sur Goku. Le moteur n'a fait que la mise en page.</p>
<p>Cadre de {cmtxt(c['largeur_cm'])} × {cmtxt(c['hauteur_cm'])} cm · {len(S)} écrans dont {nctl} contrôles.</p></header>
<nav>{nav}</nav><main><div class="legend"><span style="color:#999">Gris clair</span> = construction · <span style="color:#555">gris foncé</span> = croquis déjà fait · <b>noir</b> = repassé ou aplat · <span style="color:#e0301e">rouge</span> = cette étape · <span style="color:#1f6fe0">bleu pointillé</span> = contrôle. Ce qui n'est pas dessiné (l'autre personnage, le décor) est très estompé.</div>
{body_html}</main></body></html>"""
open(OUT,'w').write(page); print(OUT,len(page)//1024,'Ko,',len(S),'écrans, couverture non couverte =',E.encre_non_dessinee({k for s in S for k in s['sk']+s['ik']+s['nw']}))
