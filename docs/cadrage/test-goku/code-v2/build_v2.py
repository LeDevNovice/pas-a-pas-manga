import base64, html, sys
sys.path.insert(0,'.')
import steps_v2 as S
E=html.escape
def img(path): return "data:image/jpeg;base64,"+base64.b64encode(open(path,'rb').read()).decode()
CONF=[
("Du global au local","Construction (01 → 07), puis chaque partie : contour d'abord, détails ensuite"),
("L'échafaudage avant les contours","Étapes 01 à 07 : aucun trait de dessin avant l'étape 08"),
("Ancrer chaque élément sur ce qui est déjà posé","Le visage sur la croix et les repères ; les cheveux sur le crâne ; les bras sur E, F, G"),
("Des rapports simples et explicites","Tiers, fils à plomb, comparaisons (poing = carré de 5 cm, lobe = hauteur du nez), coordonnées en cm"),
("Des points de contrôle","Étapes 04, 07, 13 (visage), 22 (bras et poings) et 32"),
("Découper en segments courts et cohérents (principe de segmentation)","18 étapes de croquis au lieu de 3 dans la v1 : une partie du corps par étape"),
("L'ordre du visage : cercle, ligne médiane, lignes guides, puis les parties","05 (volumes), puis 08 œil → 09 nez → 10 bouche → 11 joue → 12 oreille"),
("Les cheveux après le visage, en grosses mèches, de l'avant vers l'arrière","14 front → 15 gauche → 16 sommet et droite"),
("Une couche 2D de justesse, mesurée sur l'image (H12)","Tous les repères, positions et contrôles viennent de mesures faites sur ta case"),
("Rien n'est inventé (H4)","Chaque trait des étapes 08 à 31 est un morceau du trait de l'original : la recomposition finale redonne la case, moins le texte"),
("L'ordre du manga, adapté au crayon","Croquis HB (08-25) → trait B-2B (26-27) → aplats (28-29) → hachures (30) → effets (31)"),
("Des images fixes cumulatives avec un code couleur","Gris clair = construction, gris foncé = croquis déjà fait, noir = repassé, rouge = cette étape, bleu = contrôle"),
("Le guidage maximal (ton choix : réussir chaque modèle)","Tous les repères sont donnés ; un zoom avec une grille de 1 cm pour chaque partie"),
]
SOURCES=[
("Mayer, Segmenting Principle (Cambridge Handbook of Multimedia Learning)","https://www.cambridge.org/core/books/multimedia-learning/segmenting-principle/37240877DDA0362355ADB39936027982"),
("Rey et al. (2019), A meta-analysis of the segmenting effect","https://is.tuebingen.mpg.de/publications/rey2018segmenting"),
("Clip Studio, 横顔・斜め顔の描き方 (アタリ du visage)","https://www.clipstudio.net/oekaki/archives/176083"),
("Clip Studio, 髪の基本的な描き方 (ordre frange, côtés, arrière)","https://www.clipstudio.net/oekaki/archives/152318"),
("Clip Studio, tracer un trait long depuis le coude","https://www.clipstudio.net/oekaki/archives/151677"),
("Clip Studio, Anime Hair Tutorial for Beginners (Laovaan)","https://clipstudio.net/how-to-draw/archives/171638"),
("Skyrye Design, How to Draw Anime Guy Hair","https://skyryedesign.com/art/drawing/how-to-draw-anime-guy-hair/"),
("Synthèse pédagogique complète : 02-recherche.md, recherche 2 (How2Sketch, Hertzmann & Fan, Ostrofsky et al., 模写…)",None),
]
nav=""; body=""
for st in S.S:
    if st['group']:
        body+=f"<h2 class='group'>{E(st['group'])}</h2>"
        nav+=f"<span class='sep'>{E(st['group'].split(',')[0])}</span>"
    nav+=f"<a href='#s{st['sid']}'{' class=chk' if '✔' in st['title'] else ''}>{st['sid']}</a>"
    body+=f"""<section class="step" id="s{st['sid']}"><h3><span class="num">{st['sid']}</span>{E(st['title'])}</h3>
<p class="tool">Outil : {E(st['tool'])}</p>{st['body']}<p class="why"><b>Pourquoi :</b> {E(st['why'])}</p>"""
    if st['img']: body+=f"""<img loading="lazy" src="{img(f"steps/etape-{st['sid']}.jpg")}" alt="Étape {st['sid']}">"""
    body+="</section>\n"
conf="".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a,b in CONF)
src="".join(f"<li>{E(t)}" + (f" — <a href='{u}'>{E(u)}</a>" if u else "") + "</li>" for t,u in SOURCES)
page=f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pas-à-pas détaillé — Goku Super Saiyan, « Freeza, it's over »</title>
<style>
body{{font-family:Georgia,'Times New Roman',serif;background:#f5f3ee;color:#222;margin:0;line-height:1.55}}
header{{background:#1d1d1d;color:#f5f3ee;padding:28px 6vw}} header h1{{margin:0 0 6px;font-size:1.7em}} header p{{margin:4px 0;opacity:.85}}
nav{{position:sticky;top:0;background:#2b2b2b;padding:8px 4vw;display:flex;gap:5px;flex-wrap:wrap;align-items:center;z-index:2}}
nav a{{color:#fff;text-decoration:none;font-family:system-ui,sans-serif;font-size:.8em;padding:3px 7px;border-radius:4px;background:#444}}
nav a.chk{{background:#1f5fbf}} nav .sep{{color:#bbb;font-family:system-ui,sans-serif;font-size:.75em;margin:0 4px 0 10px}}
main{{max-width:1640px;margin:0 auto;padding:10px 3vw 60px}}
.legend{{font-family:system-ui,sans-serif;font-size:.9em;background:#fff;border-left:4px solid #e0301e;padding:10px 14px;margin:18px 0}}
h2.group{{font-family:system-ui,sans-serif;margin:40px 0 0;padding:10px 0;border-bottom:3px solid #222}}
.step{{background:#fff;margin:22px 0;padding:18px 22px;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.step h3{{margin:0 0 6px;font-size:1.3em}} .num{{display:inline-block;background:#e0301e;color:#fff;font-family:system-ui,sans-serif;font-size:.8em;padding:2px 9px;border-radius:4px;margin-right:10px}}
.tool{{font-family:system-ui,sans-serif;font-size:.85em;color:#666;margin:0 0 10px}}
.why{{font-size:.92em;color:#3a3a3a;background:#f2f6fb;border-left:3px solid #1f6fe0;padding:8px 12px}}
.warn{{background:#fff4e5;border-left:3px solid #e08a00;padding:8px 12px}}
.step img{{width:100%;height:auto;margin-top:12px;border:1px solid #ddd}}
table{{border-collapse:collapse;font-family:system-ui,sans-serif;font-size:.9em}} td,th{{border:1px solid #ddd;padding:5px 9px;text-align:left}}
.pts td:nth-child(3),.pts td:nth-child(4){{text-align:right;font-variant-numeric:tabular-nums}}
.checks li{{margin:6px 0}} .ref img{{max-width:520px;width:100%}}
</style></head><body>
<header><h1>Pas-à-pas détaillé : Goku Super Saiyan, « Freeza… it's over »</h1>
<p>Version 2 : la construction est la même que dans la v1 ; à partir de l'étape 8, le dessin est découpé <b>partie par partie</b>, avec un zoom quadrillé pour chaque partie.</p>
<p>Format : cadre de 18 × 27,5 cm sur A4 · crayon · 33 écrans (00 à 32), dont 5 contrôles.</p></header>
<nav>{nav}<span class='sep'>Annexes</span><a href="#conf">Conformité</a><a href="#ref">Modèle</a></nav>
<main>
<div class="legend"><b>Lecture des images</b> — à gauche, la case d'origine estompée avec l'étape en surimpression ; au milieu, l'état de <b>ta feuille</b> ; à droite (à partir de l'étape 5), un <b>zoom</b> sur la partie, avec une grille de 1 cm numérotée depuis le coin haut-gauche du cadre et les repères A à K en orange.<br>
<span style="color:#999">Gris clair</span> = construction · <span style="color:#555">gris foncé</span> = croquis HB déjà fait · <b>noir</b> = trait repassé ou aplat · <span style="color:#e0301e">rouge</span> = ce que tu fais à cette étape · <span style="color:#1f6fe0">bleu pointillé</span> = mesure de contrôle.</div>
{body}
<section class="step" id="conf"><h2>Conformité avec la recherche</h2>
<p>Chaque principe retenu, et où il s'applique dans ce pas-à-pas :</p>
<table><tr><th>Principe</th><th>Où il s'applique</th></tr>{conf}</table>
<h3>Ce qui change par rapport à la v1</h3>
<ul><li>Les anciennes étapes 8 à 10 (formes principales, visage, trait complet) deviennent 18 étapes de croquis, une par partie, plus deux contrôles (13 et 22).</li>
<li>Le visage passe <b>avant</b> les cheveux, comme dans la méthode japonaise de la アタリ ; les cheveux suivent l'ordre frange, côtés, sommet.</li>
<li>Chaque partie a un zoom avec une grille de 1 cm, pour lire les positions sans deviner.</li>
<li>Le croquis se fait en HB léger (gris foncé sur ta feuille), puis on repasse tout en B-2B en deux étapes (tête, puis corps).</li></ul>
<h3>Ce que ce prototype ne fait pas encore</h3>
<p>Les zones de chaque partie ont été tracées par une IA de vision pendant la session, puis vérifiées en surimpression et corrigées. Les traits viennent tous de l'original. C'est exactement ce que l'appli devrait refaire seule (H18, H20). Restent absents : les courtes animations de geste (sens des mèches, direction des hachures), et une estimation du temps par étape.</p>
<h3>Sources de cette version</h3><ul>{src}</ul></section>
<section class="step ref" id="ref"><h2>Le modèle avec repères (à afficher sur ton téléphone)</h2>
<img src="{img('../steps/modele-reperes.jpg')}" alt="Modèle avec tiers et repères"></section>
</main></body></html>"""
open('pas-a-pas-goku-ssj-v2.html','w').write(page)
print(len(page)//1024,'KB')
