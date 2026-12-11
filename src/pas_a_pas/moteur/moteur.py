"""Moteur commun : charger et charger_couches lisent analyse.json et couches.npz ; Moteur, sans lire de fichier, calcule l'échelle, les masques des parties, et dessine la construction."""
import io, json, math, sys, numpy as np, cv2
from importlib.resources import files
from analyse import AnalyseInvalide, echelle, lire_analyse
from separations import decouper_aplats
from PIL import Image, ImageDraw, ImageFont
# DejaVu Sans Bold 2.37, livrée à côté du moteur avec sa licence (DejaVuSans-Bold.LICENSE) : Pyodide n'a pas /usr/share/fonts.
FONT=files(__spec__.parent or __name__).joinpath('DejaVuSans-Bold.ttf').read_bytes()
# Mise en page BASIC : le Pillow de Pyodide n'a pas raqm ; sans elle, le texte des images diffère entre le poste et le navigateur (REQ-50).
def font(s): return ImageFont.truetype(io.BytesIO(FONT),s,layout_engine=ImageFont.Layout.BASIC)
def charger(path='analyse.json'):
    A=json.load(open(path,encoding='utf8'))
    try: lire_analyse(A)
    except AnalyseInvalide as e: sys.exit(str(e))
    return A
def charger_couches(path='couches.npz'):
    with np.load(path) as L: return {k:L[k] for k in L.files}
class Moteur:
    def __init__(self,A,L):
        self.A=A
        self.ink=L['ink'].astype(bool); self.ap=L['aplats'].astype(bool); self.lines=L['lines'].astype(bool); self.small=L['small'].astype(bool)
        self.H,self.W=self.ink.shape
        c=A['cadre']; self.x0,self.y0,self.x1,self.y1=c['x0'],c['y0'],c['x1'],c['y1']
        self.cmw,self.cmh=c['largeur_cm'],c['hauteur_cm']
        self.ppc=echelle(lire_analyse(A).cadre)
        self.perso=self.poly_mask(A['personnage']['polygones'])
        om=self.poly_mask(A.get('a_omettre',[]))
        self.garde=self.perso&~om
        self.cadre=np.zeros_like(self.ink); self.cadre[self.y0:self.y1,self.x0:self.x1]=True
        self._parts()
    def poly_mask(self,polys):
        m=np.zeros((self.H,self.W),np.uint8)
        for p in polys:
            if len(p)>=3: cv2.fillPoly(m,[np.array(p,np.int32)],1)
        return m.astype(bool)
    def cm(self,x,y): return ((x-self.x0)/self.ppc,(y-self.y0)/self.ppc)
    def etiquettes(self,P):
        """Rang, pour chaque pixel, de la première partie de `P` dont la zone le contient, sinon de la plus proche."""
        lab=np.full((self.H,self.W),-1,np.int16)
        for i,p in reversed(list(enumerate(P))):
            lab[self.poly_mask(p['polygones'])]=i
        from scipy import ndimage
        if (lab<0).any() and (lab>=0).any():
            _,(iy,ix)=ndimage.distance_transform_edt(lab<0,return_indices=True); lab=lab[iy,ix]
        return lab
    def _parts(self):
        P=self.A['parties']; lab=self.etiquettes(P)
        self.lab=lab; self.M={}
        g=self.garde; ap=self.ap&g
        self.morceaux=decouper_aplats(ap,[s.points for s in lire_analyse(self.A).separations])
        self.AP={}
        for morceau in self.morceaux:
            k=P[int(np.bincount(lab[morceau],minlength=len(P)).argmax())]['id']
            self.AP.setdefault(k,np.zeros_like(ap)); self.AP[k]|=morceau
        allp=np.zeros_like(g)
        for i,p in enumerate(P):
            z=(lab==i)&g; m=self.lines&z
            if not p.get('garder_petits_traits',False): m&=~self.small
            if p['id'] in self.AP:
                a=self.AP[p['id']]; m|=a&~(cv2.erode(a.astype(np.uint8),np.ones((5,5),np.uint8))>0)
            self.M[p['id']]=m; allp|=m
        self.M['_hachures']=self.small&g&~allp
        for k,a in self.AP.items(): self.M['_aplat_'+k]=a
        self._elements()
        self.couverture=self.encre_non_dessinee(self.M)
    def _elements(self):
        """Masques des éléments (technical.md §4.7) : l'encre du cadre hors du personnage va au premier
        élément dont la zone la contient. Comme pour une partie : trait et contour des aplats sous son id,
        aplats sous `_aplat_<id>`, petits traits sous `_petits_<id>` et dans `_hachures`. Un élément qui a des
        parties (REQ-147) partage son trait et ses petits traits entre elles, sous leurs ids, par la règle des parties
        du personnage ; ses aplats restent sous `_aplat_<id de l'élément>`."""
        pris=self.perso.copy()
        for e in self.A.get('elements',[]):
            z=self.poly_mask(e['polygones'])&self.cadre&~pris; pris|=z
            a=self.ap&z; small=self.small&z
            trait=(self.lines&z&~small)|(a&~(cv2.erode(a.astype(np.uint8),np.ones((5,5),np.uint8))>0))
            parties=e.get('parties') or [e]
            lab=self.etiquettes(parties) if len(parties)>1 else np.zeros((self.H,self.W),np.int16)
            for i,p in enumerate(parties):
                self.M[p['id']]=trait&(lab==i); self.M['_petits_'+p['id']]=small&(lab==i)
            if a.any(): self.M['_aplat_'+e['id']]=a
            self.M['_hachures']=self.M['_hachures']|small
    def encre_non_dessinee(self,cles):
        """Pixels d'encre qu'aucun des masques nommés ne dessine : celle du personnage hors `a_omettre`
        (REQ-14) ; avec `elements`, toute celle du cadre, `a_omettre` compris (REQ-61)."""
        dessine=np.zeros_like(self.garde)
        for k in cles: dessine|=self.M[k]
        compte=self.cadre if 'elements' in self.A else self.garde
        return int((self.ink&compte&~dessine).sum())
    # --- dessin de la construction (coordonnées pixels de la case)
    def dessiner(self,d,quoi,col,w=3,labels=True):
        A=self.A
        if quoi=='cadre':
            d.rectangle([self.x0,self.y0,self.x1,self.y1],outline=col,width=w+1)
            for t in (1/3,2/3):
                X=self.x0+(self.x1-self.x0)*t; Y=self.y0+(self.y1-self.y0)*t
                d.line([(X,self.y0),(X,self.y1)],fill=col,width=1); d.line([(self.x0,Y),(self.x1,Y)],fill=col,width=1)
        elif quoi=='masses':
            for m in A['masses']: d.line([tuple(p) for p in m['polygone']]+[tuple(m['polygone'][0])],fill=col,width=w)
            for a in A.get('axes',[]): d.line([tuple(p) for p in a['points']],fill=col,width=w+1)
        elif quoi=='reperes':
            f=font(14)
            for r in A['reperes']:
                x,y=r['x'],r['y']; d.ellipse([x-4,y-4,x+4,y+4],fill=col)
                if labels: d.text((x+5,y-16),r['id'],fill=col,font=f)
        elif quoi in ('tete','corps'):
            B=A[quoi]
            for c in B.get('cercles',[]): d.ellipse([c['cx']-c['r'],c['cy']-c['r'],c['cx']+c['r'],c['cy']+c['r']],outline=col,width=w)
            for e in B.get('ellipses',[]):
                pts=[]
                for i in range(73):
                    t=2*math.pi*i/72; a=math.radians(e.get('angle',0)); x=e['rx']*math.cos(t); y=e['ry']*math.sin(t)
                    pts.append((e['cx']+x*math.cos(a)-y*math.sin(a),e['cy']+x*math.sin(a)+y*math.cos(a)))
                d.line(pts,fill=col,width=w)
            for l in B.get('lignes',[]): d.line([tuple(p) for p in l['points']],fill=col,width=w)
            for cy in B.get('cylindres',[]):
                (ax,ay),(bx,by),hw=cy['a'],cy['b'],cy['demi_largeur']; L=math.hypot(bx-ax,by-ay) or 1; nx,ny=-(by-ay)/L*hw,(bx-ax)/L*hw
                hb=cy.get('demi_largeur_fin',hw)/hw
                d.line([(ax+nx,ay+ny),(bx+nx*hb,by+ny*hb)],fill=col,width=w); d.line([(ax-nx,ay-ny),(bx-nx*hb,by-ny*hb)],fill=col,width=w)
            for b in B.get('boites',[]): d.line([tuple(p) for p in b['points']]+[tuple(b['points'][0])],fill=col,width=w)
        elif quoi.startswith('controle:'):
            k=quoi.split(':',1)[1]
            for c in A['controles'][k]['mesures']:
                pts=c['lignes']
                for i in range(0,len(pts)-1,2): tirets(d,pts[i],pts[i+1],col,2)
def tirets(d,p,q,col,w=2,dash=8):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(1,int(L//dash))
    for i in range(0,n,2):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*min(i+1,n)/n,p[1]+(q[1]-p[1])*min(i+1,n)/n); d.line([a,b],fill=col,width=w)
