"""Construit le pas-à-pas (images + HTML) à partir d'un analyse.json produit à l'aveugle.
Usage : cd <dossier de la case> && python3 outils/construire.py sortie.html
Enveloppe de composer.composer_pas_a_pas : lit case.jpg et analyse.json, écrit etapes/ et la page."""
import sys, os, base64, html
sys.path.insert(0,'outils')
import numpy as np
from PIL import Image
from moteur import charger
from composer import composer_pas_a_pas, cmtxt
A=charger(); OUT=sys.argv[1]
os.makedirs('etapes',exist_ok=True)
R=composer_pas_a_pas(np.asarray(Image.open('case.jpg').convert('RGB')),A)
c=A['cadre']
for e in R.etapes:
    if e.image is not None: e.image.save(f"etapes/etape-{e.numero}.jpg",quality=82)
S=[dict(sid=e.numero,title=e.titre,tool=e.outil,body=e.texte,why=e.pourquoi,img=e.image is not None,group=e.groupe) for e in R.etapes]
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
open(OUT,'w').write(page); print(OUT,len(page)//1024,'Ko,',len(S),'écrans, couverture non couverte =',R.encre_non_dessinee)
