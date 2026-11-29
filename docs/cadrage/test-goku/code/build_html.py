import base64, html, sys
sys.path.insert(0,'.')
from geom import PTS, CHECKS_1, CHECKS_2, cm
def img(path):
    return "data:image/jpeg;base64,"+base64.b64encode(open(path,'rb').read()).decode()
E=html.escape
pts_rows="".join(f"<tr><td><b>{k}</b></td><td>{E(n)}</td><td>{cm(p)[0]:.1f}</td><td>{cm(p)[1]:.1f}</td></tr>" for k,(p,n) in PTS.items())
def checks(lst): return "<ol class='checks'>"+"".join(f"<li>{E(t)}</li>" for t,_ in lst)+"</ol>"

STEPS = [
("00","Préparer et cadrer","—",None,"""
<ul>
<li><b>Matériel</b> : feuille A4 en portrait ; crayon <b>2H ou H</b> (construction très légère), <b>HB</b> (formes), <b>B–2B</b> (trait final), <b>4B à 6B</b> (aplats noirs) ; gomme mie de pain et gomme plastique ; règle ; une feuille de brouillon à glisser sous ta main pour ne pas étaler le graphite.</li>
<li><b>Ce qu'on dessine</b> : Goku, sa ceinture et le bas du vêtement. On laisse de côté les textes « FREEZA !!!!! » et « IT'S OVER !!!!! ». Les rochers hachurés et les lignes de vitesse sont <b>en option</b> (étape 12).</li>
<li>Affiche sur ton téléphone l'image <i>« modèle avec repères »</i> (en bas de cette page) : elle montre les tiers et les points A à K sur la case d'origine.</li>
</ul>""","Choisir ce qu'on dessine avant de commencer (§9, étape 1 de la synthèse)."),
("01","Le cadre et les tiers","2H, à la règle, très léger","steps/etape-01.jpg","""
<ul>
<li>Trace un cadre de <b>18 × 27,5 cm</b>, centré sur l'A4 : 1,5 cm de marge à gauche et à droite, 1,1 cm en haut et en bas. Il a <b>exactement les proportions de la case</b>.</li>
<li>Lignes verticales à <b>6 cm</b> et <b>12 cm</b> du bord gauche du cadre ; lignes horizontales à <b>9,2 cm</b> et <b>18,3 cm</b> du haut.</li>
<li>Toutes les mesures de ce guide partent du <b>coin haut-gauche du cadre</b>.</li>
</ul>""","Des rapports simples, et le même découpage sur le modèle et sur la feuille (模写 ; How2Sketch, principe 4)."),
("02","Les grandes masses et les axes","2H, traits longs, aucun détail","steps/etape-02.jpg","""
<ul>
<li><b>Masse tête + cheveux</b> : un grand bloc qui <b>sort par le haut du cadre</b> entre 3,9 et 12,7 cm, s'élargit jusqu'à 13 cm sur la droite et descend jusqu'au menton, vers 11,7 cm.</li>
<li><b>Axe du corps</b> (ligne d'action) : une courbe depuis le centre de la tête (8,6 ; 8,0), par la base du cou (11,3 ; 12,4), jusqu'au nœud de ceinture (13,6 ; 17,8). Tout le personnage plonge en diagonale vers le bas à droite, sauf le bras qui frappe à gauche.</li>
<li><b>Axe du bras</b> : de l'épaule vers le coude, puis presque à l'horizontale vers la gauche jusqu'au poing, coupé par le bord du cadre.</li>
<li><b>Bloc du poing au premier plan</b> : un rectangle de 13 à 18 cm en largeur et de 11,3 à 16,3 cm en hauteur. Il est <b>énorme</b> parce qu'il est tout près de nous : ne le réduis pas.</li>
<li>Bloc du torse, bande de la ceinture (le pan gauche s'arrête à 4,0 ; 20,8, le pan vertical descend jusqu'à 11,9 ; 26,4) et bloc de la jambe à droite.</li>
</ul>""","Du global au local (Hertzmann & Fan ; How2Sketch, principe 2 ; 模写 : les positions et les proportions avant tout le reste)."),
("03","Les repères clés A à K","2H : un petit point et sa lettre","steps/etape-03.jpg","""
<p>Place chaque point <b>à la règle</b>, en mesurant depuis le coin haut-gauche du cadre (x vers la droite, y vers le bas) :</p>
<table class="pts"><tr><th></th><th>Repère</th><th>x (cm)</th><th>y (cm)</th></tr>"""+pts_rows+"""</table>""","On pose la structure avant les contours, et chaque élément s'ancre sur ce qui est déjà en place (How2Sketch, principes 1 et 3)."),
("04","✔ Contrôle n° 1, avant d'aller plus loin","œil + règle","steps/etape-04.jpg",
checks(CHECKS_1)+"""<p class="warn">Si un contrôle ne tombe pas juste, <b>corrige maintenant</b>. Déplacer un point coûte 5 secondes ; découvrir le décalage une fois le visage fini, c'est exactement ce qui t'a fait abandonner la dernière fois.</p>""",
"Les débutants font des erreurs systématiques sur le placement relatif des éléments du visage, et repèrent mal leurs propres erreurs (Ostrofsky et al. ; Cohen & Bennett). Les points de contrôle sont là pour ça (H13)."),
("05","La tête en volume","2H","steps/etape-05.jpg","""
<ul>
<li><b>Cercle du crâne</b> : centre (8,6 ; 8,0), diamètre <b>4,7 cm</b>. Il se perd sous les cheveux : c'est normal.</li>
<li><b>Ligne des sourcils</b> : une légère courbe qui <b>monte vers la droite</b>, de (5,8 ; 8,8) en passant par l'œil (6,9 ; 8,3), jusqu'au haut de l'oreille (9,3 ; 7,0). La tête est vue de trois quarts, tournée vers la gauche et penchée en avant.</li>
<li><b>Ligne avant du visage</b> : du front (6,7 ; 6,7) au nez A, puis à la bouche (7,2 ; 10,2), puis au menton B.</li>
<li><b>Mâchoire</b> : du bas de l'oreille (9,6 ; 9,2), en descendant vers (9,2 ; 10,8), jusqu'au menton B.</li>
<li><b>Oreille</b> : un ovale légèrement penché autour de C, haut d'environ 2,5 cm et large de 1,4 cm. Son haut est à la hauteur des sourcils.</li>
</ul>""","Une couche 3D légère pour comprendre l'orientation de la tête : la construction « ovale + croix » (Hertzmann & Fan). Attention, ces schémas peuvent tirer vers le stéréotype : les repères 2D gardent le dernier mot (§4)."),
("06","Le corps en volume","2H","steps/etape-06.jpg","""
<ul>
<li><b>Cou</b> : deux lignes en V qui se referment en D, l'une depuis (9,9 ; 9,2) sous l'oreille, l'autre depuis (12,8 ; 9,9).</li>
<li><b>Ligne des épaules</b> E→K, qui monte fortement vers la droite : le bras gauche de Goku est armé en arrière.</li>
<li><b>Cage thoracique</b> : un ovale penché d'environ 20°, centré en (10,7 ; 14,5), d'à peu près 8,3 × 6,2 cm. Il est presque entièrement caché par le maillot noir, mais il te donne le volume.</li>
<li><b>Ligne de ceinture</b> : de (4,7 ; 20,8) à (14,3 ; 17,6).</li>
<li><b>Bras</b> : un cylindre de l'épaule E au coude F, d'environ 3 cm de large ; puis l'avant-bras, un cylindre presque horizontal de (6,7 ; 18,3) au poignet G, qui s'affine de 3 cm à 2,6 cm.</li>
<li><b>Poing tendu</b> : une boîte coupée par le bord gauche. <b>Poing au premier plan</b> : une boîte en perspective, avec en haut la courbe des jointures et en bas celle des doigts repliés.</li>
</ul>""","Des volumes seulement là où ils expliquent la forme : le raccourci du poing, la torsion du buste (§4, couche 3D)."),
("07","✔ Contrôle n° 2","œil + règle","steps/etape-07.jpg",checks(CHECKS_2),
"On vérifie les angles et les rapports avant de poser des traits qui coûtent plus cher à corriger (H13)."),
("08","Les formes principales","HB, léger, encore modifiable","steps/etape-08.jpg","""
<ul>
<li>Estompe d'abord les grandes masses à la mie de pain : elles ont fait leur travail.</li>
<li><b>Silhouette des cheveux</b> : commence par les 5 ou 6 plus grandes mèches, en triangles pointus qui partent du crâne et rayonnent vers le haut. Les petites mèches viendront après.</li>
<li><b>Bord des zones noires</b> : maillot déchiré, bracelet, ceinture et ses deux pans. Trace seulement leur <b>contour</b>, sans remplir. Les bords déchirés sont des zigzags irréguliers : regarde surtout les grandes pointes.</li>
<li>Contours du bras, du poing tendu et du poing au premier plan.</li>
</ul>""","Les formes intermédiaires (§9, étape 6). En manga, un aplat noir est une forme à part entière : on dessine son contour comme celui d'un objet."),
("09","Le visage","HB puis B","steps/etape-09.jpg","""
<ul>
<li><b>Œil et sourcil froncé</b>, posés sur la ligne des sourcils : l'œil est à 0,9 cm à droite et 1,1 cm au-dessus de la pointe du nez A.</li>
<li><b>Nez</b> pointu sur A.</li>
<li><b>Bouche grande ouverte</b> : d'abord son contour extérieur (de la lèvre du haut jusqu'au-dessus du menton B), puis les dents du haut et du bas, puis la langue.</li>
<li><b>Plis de colère</b> autour du nez et sur la joue, puis l'<b>oreille</b> dans son ovale.</li>
<li>Les mèches qui tombent sur le front se placent maintenant, par-dessus la ligne des sourcils.</li>
</ul>""","Les détails en dernier, placés sur la croix (§9, étape 8)."),
("10","Le trait complet","B à 2B","steps/etape-10.jpg","""
<ul>
<li>Avant de repasser, <b>tapote toute la construction à la mie de pain</b> : il doit n'en rester qu'un fantôme.</li>
<li>Repasse chaque contour <b>une seule fois</b>, d'un trait décidé. Les contours extérieurs sont <b>plus appuyés</b> (B/2B) ; les lignes intérieures (muscles, plis, doigts) <b>plus fines</b> (HB/B).</li>
<li>Ajoute ce qui manque : muscles du bras et de l'épaule, articulations du poing au premier plan, bords déchirés du pantalon, la jambe à droite.</li>
<li>Si tu es droitier, travaille de haut en bas et de gauche à droite, pour ne pas frotter ce qui est déjà fait.</li>
</ul>""","L'équivalent au crayon de l'encrage (ペン入れ) : c'est l'étape où l'on choisit chaque trait une fois pour toutes (§5)."),
("11","Les aplats noirs","4B à 6B (ou 8B)","steps/etape-11.jpg","""
<ul>
<li>Repasse d'abord le <b>bord</b> de chaque zone noire avec la pointe bien taillée, puis remplis par <b>couches croisées</b> sans tout appuyer d'un coup. Trois couches légères donnent un noir plus dense qu'une seule couche écrasée.</li>
<li>Les zones : le grand maillot déchiré, le bracelet, la ceinture et ses deux pans, le fond de la bouche.</li>
<li>Garde ta feuille de brouillon sous la main.</li>
</ul>""","Les aplats (ベタ) viennent après le trait dans la chaîne du manga (§5)."),
("12","Hachures et effets (option)","HB ou B, très bien taillé","steps/etape-12.jpg","""
<ul>
<li><b>Hachures fines</b> sur les muscles (épaule, avant-bras), le cou et le poing : des petits traits parallèles qui suivent la forme.</li>
<li><b>Option</b> : les rochers hachurés (traits parallèles en diagonale, bien serrés) et les lignes de vitesse en bas de la case.</li>
</ul>""","Les hachures au crayon remplacent les trames de l'original (§5, adaptation au crayon)."),
("13","Gommer et contrôle final","gomme plastique taillée","steps/etape-13.jpg","""
<ul>
<li>Gomme les repères et la construction qui restent visibles, puis retouche les traits que la gomme a affaiblis.</li>
<li><b>Contrôle final</b> : pose ta feuille à côté du modèle affiché à la même taille, ou prends-la en photo et compare les deux images côte à côte. Regarde d'abord la silhouette d'ensemble, puis la tête.</li>
</ul>""","La vérification finale par comparaison (ArtKrit, Sketchwise, §3)."),
]

CONF = [
("Du global au local","Étapes 1 → 2 → 3 → 5-6 → 8 → 9 → 10-12"),
("L'échafaudage avant les contours","Étapes 1 à 7 : aucun trait définitif avant l'étape 8"),
("Ancrer chaque élément sur ce qui est déjà posé","Les repères A à K s'appuient sur les tiers ; le visage s'appuie sur la croix"),
("Des rapports simples et explicites","Tiers, fils à plomb, comparaisons (poing = tête, biceps = bracelet), coordonnées en cm"),
("Des points de contrôle","Étapes 4, 7 et 13"),
("Une couche 2D de justesse, mesurée sur l'image (H12)","Tous les repères et contrôles viennent de mesures faites sur ta case, rien n'est inventé"),
("Une couche 3D légère, seulement là où elle explique","Tête (5), buste, bras et raccourci du poing (6)"),
("L'ordre du manga, adapté au crayon","Crayonné (1-9) → trait (10) → aplats (11) → hachures (12)"),
("Des images fixes cumulatives avec un code couleur","Gris = déjà posé, rouge = cette étape, bleu = contrôle"),
("Le guidage maximal (ton choix : réussir chaque modèle)","Tous les repères sont donnés ; aucun guidage n'est retiré"),
]

steps_html=""
for sid,title,tool,im,body,why in STEPS:
    steps_html+=f"""<section class="step" id="s{sid}"><h2><span class="num">{sid}</span>{E(title)}</h2>
<p class="tool">Outil : {E(tool)}</p>{body}<p class="why"><b>Pourquoi :</b> {E(why)}</p>"""
    if im: steps_html+=f"""<img src="{img(im)}" alt="Étape {sid}">"""
    steps_html+="</section>\n"
nav="".join(f"<a href='#s{s[0]}'>{s[0]}</a>" for s in STEPS)
conf="".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a,b in CONF)
page=f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pas-à-pas — Goku Super Saiyan, « Freeza, it's over »</title>
<style>
body{{font-family:Georgia,'Times New Roman',serif;background:#f5f3ee;color:#222;margin:0;line-height:1.55}}
header{{background:#1d1d1d;color:#f5f3ee;padding:28px 6vw}} header h1{{margin:0 0 6px;font-size:1.7em}} header p{{margin:4px 0;opacity:.85}}
nav{{position:sticky;top:0;background:#2b2b2b;padding:8px 6vw;display:flex;gap:6px;flex-wrap:wrap;z-index:2}}
nav a{{color:#fff;text-decoration:none;font-family:system-ui,sans-serif;font-size:.85em;padding:4px 9px;border-radius:4px;background:#444}}
main{{max-width:1340px;margin:0 auto;padding:10px 4vw 60px}}
.legend{{font-family:system-ui,sans-serif;font-size:.9em;background:#fff;border-left:4px solid #e0301e;padding:10px 14px;margin:18px 0}}
.step{{background:#fff;margin:26px 0;padding:20px 24px;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.step h2{{margin:0 0 6px;font-size:1.35em}} .num{{display:inline-block;background:#e0301e;color:#fff;font-family:system-ui,sans-serif;font-size:.8em;padding:2px 9px;border-radius:4px;margin-right:10px}}
.tool{{font-family:system-ui,sans-serif;font-size:.85em;color:#666;margin:0 0 10px}}
.why{{font-size:.92em;color:#3a3a3a;background:#f2f6fb;border-left:3px solid #1f6fe0;padding:8px 12px}}
.warn{{background:#fff4e5;border-left:3px solid #e08a00;padding:8px 12px}}
.step img{{width:100%;height:auto;margin-top:12px;border:1px solid #ddd}}
table{{border-collapse:collapse;font-family:system-ui,sans-serif;font-size:.9em}} td,th{{border:1px solid #ddd;padding:5px 9px;text-align:left}}
.pts td:nth-child(3),.pts td:nth-child(4){{text-align:right;font-variant-numeric:tabular-nums}}
.checks li{{margin:6px 0}} .ref img{{max-width:520px;width:100%}}
</style></head><body>
<header><h1>Pas-à-pas : Goku Super Saiyan, « Freeza… it's over »</h1>
<p>Prototype fait à la main pour le cadrage de l'appli, d'après la synthèse pédagogique de <i>02-recherche.md</i>.</p>
<p>Format : cadre de 18 × 27,5 cm sur A4 · crayon · 13 étapes, dont 3 contrôles.</p></header>
<nav>{nav}<a href="#conf">Conformité</a><a href="#ref">Modèle avec repères</a></nav>
<main>
<div class="legend"><b>Lecture des images</b> — à gauche, la case d'origine estompée avec l'étape en surimpression ; à droite, l'état de <b>ta feuille</b>. <span style="color:#999">Gris</span> = déjà posé · <span style="color:#e0301e">rouge</span> = ce que tu fais à cette étape · <span style="color:#1f6fe0">bleu pointillé</span> = mesure de contrôle. Les traits de construction restent très légers jusqu'à l'étape 10.</div>
{steps_html}
<section class="step" id="conf"><h2>Conformité avec la recherche</h2>
<p>Chaque principe retenu dans la synthèse, et où il s'applique dans ce pas-à-pas :</p>
<table><tr><th>Principe</th><th>Où il s'applique</th></tr>{conf}</table>
<p><b>Ce que ce prototype ne fait pas encore</b> : les courtes animations de geste (sens des mèches, direction des hachures), prévues dans la synthèse ; une phrase de « pourquoi » pour chaque mèche ou chaque pli. Et les étapes 8 à 12 reprennent les traits de l'original par couches : elles montrent <i>quoi</i> dessiner à chaque étape, pas encore <i>comment</i> tenir le crayon.</p></section>
<section class="step ref" id="ref"><h2>Le modèle avec repères (à afficher sur ton téléphone)</h2>
<img src="{img('steps/modele-reperes.jpg')}" alt="Modèle avec tiers et repères"></section>
</main></body></html>"""
open('pas-a-pas-goku-ssj.html','w').write(page)
print(len(page)//1024,'KB')
