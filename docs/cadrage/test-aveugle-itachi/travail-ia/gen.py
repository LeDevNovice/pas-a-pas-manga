import json
perso=json.load(open('travail/perso.json'))
coupes=json.load(open('travail/coupes_poly.json'))
T=json.load(open('travail/textes.json')) if __import__('os').path.exists('travail/textes.json') else {}
Z=json.load(open('travail/zones.json'))
C=json.load(open('travail/construction.json'))
bulle=[[355,140],[450,140],[450,228],[420,229],[390,235],[376,228],[368,236],[358,236],[355,200]]
wrble=[[655,120],[768,120],[768,236],[655,236]]
A={"personnage":{"nom":"Itachi Uchiwa","polygones":perso},
   "a_omettre":[bulle,wrble]+coupes,
   "cadre":{"x0":320,"y0":40,"x1":1200,"y1":573,"largeur_cm":27.0,"hauteur_cm":16.35,"feuille":"A4 paysage"},
   "preparation":T.get('preparation','<ul><li>…</li></ul>')}
A.update(C)
parties=[]
for p in Z['parties']:
    t=T.get('parties',{}).get(p['id'],{})
    parties.append({"id":p['id'],"titre":t.get('titre',p['id']),"groupe":p['groupe'],"polygones":p['polygones'],
                    "garder_petits_traits":p.get('petits',False),"outil":t.get('outil',"HB, léger"),
                    "texte":t.get('texte','<ul><li>…</li></ul>'),"pourquoi":t.get('pourquoi','…')})
A['parties']=parties
A['sequence_croquis']=Z['sequence']
for k in ['texte_masses']:
    A[k]=T.get(k,A.get(k,'<ul><li>…</li></ul>'))
if 'tete_texte' in T: A['tete']['texte']=T['tete_texte']
if 'corps_texte' in T: A['corps']['texte']=T['corps_texte']
if 'controles' in T:
    for k,v in T['controles'].items(): A['controles'][k]=v
A['pourquoi']=T.get('pourquoi',{"masses":"…","reperes":"…","tete":"…","corps":"…","c1":"…","c2":"…"})
json.dump(A,open('analyse.json','w'),ensure_ascii=False,indent=1)
print('ok',len(parties),'parties')
