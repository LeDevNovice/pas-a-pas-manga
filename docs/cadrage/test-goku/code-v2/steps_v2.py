# Définition des étapes du pas-à-pas v2 (découpage fin à partir de l'étape 8)
from geom import PX_PER_CM, PTS
def c(x,y): return f"({x/PX_PER_CM:.1f} ; {y/PX_PER_CM:.1f})".replace('.',',')
def cx(x): return f"{x/PX_PER_CM:.1f}".replace('.',',')
C_ALL=['frame','points','head','body']
FACE_BOX=(340,400,800,860)
S=[]
def step(sid,title,tool,body,why,cons_done=(),cons_now=(),sketch=(),ink=(),now=(),zoom=None,zbox=None,erase=False,img=True,group=None):
    S.append(dict(sid=sid,title=title,tool=tool,body=body,why=why,cons_done=list(cons_done),cons_now=list(cons_now),
                  sketch=list(sketch),ink=list(ink),now=list(now),zoom=zoom,zbox=zbox,erase=erase,img=img,group=group))
from geom import CHECKS_1, CHECKS_2, cm
from checks_v2 import CHECKS_3, CHECKS_4
import html
E=html.escape
def checks(lst): return "<ol class='checks'>"+"".join(f"<li>{E(t)}</li>" for t,_ in lst)+"</ol>"
pts_rows="".join(f"<tr><td><b>{k}</b></td><td>{E(n)}</td><td>{cm(p)[0]:.1f}</td><td>{cm(p)[1]:.1f}</td></tr>".replace('.',',') for k,(p,n) in PTS.items())
WARN="""<p class="warn">Si un contrôle ne tombe pas juste, <b>corrige maintenant</b>. Déplacer un trait léger coûte quelques secondes ; découvrir le décalage une fois le dessin repassé, c'est ce qui fait abandonner.</p>"""

# ───────────── Partie 1 : la construction (inchangée depuis la v1) ─────────────
step("00","Préparer et cadrer","—","""
<ul>
<li><b>Matériel</b> : feuille A4 en portrait ; crayon <b>2H ou H</b> (construction très légère), <b>HB</b> (croquis des parties), <b>B–2B</b> (trait final), <b>4B à 6B</b> (aplats noirs) ; gomme mie de pain et gomme plastique ; règle ; une feuille de brouillon à glisser sous ta main.</li>
<li><b>Ce qu'on dessine</b> : Goku, sa ceinture et le bas du vêtement. On laisse de côté les textes « FREEZA !!!!! » et « IT'S OVER !!!!! ». Les rochers hachurés et les lignes d'effet sont <b>en option</b> (étape 31).</li>
<li>Affiche sur ton téléphone l'image <i>« modèle avec repères »</i> (en bas de cette page).</li>
<li><b>Comment lire les zooms</b> : à partir de l'étape 8, une troisième image agrandit la partie du moment avec une <b>grille de 1 cm</b> numérotée depuis le coin haut-gauche du cadre. Elle sert à lire les positions, pas à tracer une grille sur ta feuille.</li>
</ul>""","Choisir ce qu'on dessine avant de commencer (synthèse de la recherche 2, étape 1).",img=False,group="La construction")
step("01","Le cadre et les tiers","2H, à la règle, très léger","""
<ul>
<li>Trace un cadre de <b>18 × 27,5 cm</b>, centré sur l'A4 : 1,5 cm de marge à gauche et à droite, 1,1 cm en haut et en bas. Il a <b>exactement les proportions de la case</b>.</li>
<li>Lignes verticales à <b>6 cm</b> et <b>12 cm</b> du bord gauche du cadre ; lignes horizontales à <b>9,2 cm</b> et <b>18,3 cm</b> du haut.</li>
<li>Toutes les mesures de ce guide partent du <b>coin haut-gauche du cadre</b> : x vers la droite, y vers le bas.</li>
</ul>""","Des rapports simples, et le même découpage sur le modèle et sur la feuille (模写 ; How2Sketch, principe 4).",cons_now=['frame'])
step("02","Les grandes masses et les axes","2H, traits longs, aucun détail","""
<ul>
<li><b>Masse tête + cheveux</b> : un grand bloc qui <b>sort par le haut du cadre</b> entre 3,9 et 12,7 cm, s'élargit jusqu'à 13 cm sur la droite et descend jusqu'au menton, vers 11,7 cm.</li>
<li><b>Axe du corps</b> (ligne d'action) : une courbe depuis le centre de la tête (8,6 ; 8,0), par la base du cou (11,3 ; 12,4), jusqu'au nœud de ceinture (13,6 ; 17,8).</li>
<li><b>Axe du bras</b> : de l'épaule vers le coude, puis presque à l'horizontale vers la gauche jusqu'au poing, coupé par le bord du cadre.</li>
<li><b>Bloc du poing au premier plan</b> : un rectangle de 13 à 18 cm en largeur et de 11,3 à 16,3 cm en hauteur. Il est <b>énorme</b> parce qu'il est tout près de nous : ne le réduis pas.</li>
<li>Bloc du torse, bande de la ceinture (le pan gauche s'arrête à 4,0 ; 20,8, le pan vertical descend jusqu'à 11,9 ; 26,4) et bloc de la jambe à droite.</li>
</ul>""","Du global au local (Hertzmann & Fan ; How2Sketch, principe 2 ; 模写 : les positions et les proportions avant tout le reste).",cons_done=['frame'],cons_now=['masses'])
step("03","Les repères clés A à K","2H : un petit point et sa lettre","""
<p>Place chaque point <b>à la règle</b>, en mesurant depuis le coin haut-gauche du cadre :</p>
<table class="pts"><tr><th></th><th>Repère</th><th>x (cm)</th><th>y (cm)</th></tr>"""+pts_rows+"""</table>""","On pose la structure avant les contours, et chaque élément s'ancre sur ce qui est déjà en place (How2Sketch, principes 1 et 3).",cons_done=['frame','masses'],cons_now=['points'])
step("04","✔ Contrôle n° 1, avant d'aller plus loin","œil + règle",checks(CHECKS_1)+WARN,
"Les débutants font des erreurs systématiques sur le placement relatif des éléments du visage, et repèrent mal leurs propres erreurs (Ostrofsky et al. ; Cohen & Bennett). Les points de contrôle sont là pour ça (H13).",cons_done=['frame','masses','points'],cons_now=['checks1'])
step("05","La tête en volume","2H","""
<ul>
<li><b>Cercle du crâne</b> : centre (8,6 ; 8,0), diamètre <b>4,7 cm</b>. Il se perd sous les cheveux : c'est normal.</li>
<li><b>Ligne des sourcils</b> : une légère courbe qui <b>monte vers la droite</b>, de (5,8 ; 8,8) en passant par l'œil (6,9 ; 8,3), jusqu'au haut de l'oreille (9,3 ; 7,0). La tête est vue de trois quarts, tournée vers la gauche et penchée en avant.</li>
<li><b>Ligne avant du visage</b> : du front (6,7 ; 6,7) au nez A, puis à la bouche (7,2 ; 10,2), puis au menton B.</li>
<li><b>Mâchoire</b> : du bas de l'oreille (9,6 ; 9,2), en descendant vers (9,2 ; 10,8), jusqu'au menton B.</li>
<li><b>Oreille</b> : un ovale légèrement penché autour de C, haut d'environ 2,5 cm et large de 1,4 cm. Son haut est à la hauteur des sourcils.</li>
</ul>""","Une couche 3D légère pour comprendre l'orientation de la tête : le cercle, puis la ligne médiane qui donne la direction du visage, puis les lignes guides des yeux, du nez et de la bouche (Clip Studio, アタリ du visage de trois quarts). Les repères 2D gardent le dernier mot.",cons_done=['frame','masses','points'],cons_now=['head'],zbox=FACE_BOX)
step("06","Le corps en volume","2H","""
<ul>
<li><b>Cou</b> : deux lignes en V qui se referment en D, l'une depuis (9,9 ; 9,2) sous l'oreille, l'autre depuis (12,8 ; 9,9).</li>
<li><b>Ligne des épaules</b> E→K, qui monte fortement vers la droite : le bras gauche de Goku est armé en arrière.</li>
<li><b>Cage thoracique</b> : un ovale penché d'environ 20°, centré en (10,7 ; 14,5), d'à peu près 8,3 × 6,2 cm. Presque entièrement caché par le maillot noir, il donne le volume.</li>
<li><b>Ligne de ceinture</b> : de (4,7 ; 20,8) à (14,3 ; 17,6).</li>
<li><b>Bras</b> : un cylindre de l'épaule E au coude F, d'environ 3 cm de large ; puis l'avant-bras, presque horizontal, de (6,7 ; 18,3) au poignet G, qui s'affine de 3 à 2,6 cm.</li>
<li><b>Poing tendu</b> : une boîte coupée par le bord gauche. <b>Poing au premier plan</b> : une boîte en perspective, avec en haut la courbe des jointures et en bas celle des doigts repliés.</li>
</ul>""","Des volumes seulement là où ils expliquent la forme : le raccourci du poing, la torsion du buste (recherche 2, §4, couche 3D).",cons_done=['frame','masses','points','head'],cons_now=['body'])
step("07","✔ Contrôle n° 2","œil + règle",checks(CHECKS_2)+WARN,
"On vérifie les angles et les rapports avant de poser des traits qui coûtent plus cher à corriger (H13).",cons_done=['frame','masses','points','head','body'],cons_now=['checks2'])

# ───────────── Partie 2 : le croquis, partie par partie (HB, léger) ─────────────
done=[]
def part(sid,key,title,body,why,tool="HB, léger, encore modifiable",group=None,zoom=None):
    step(sid,title,tool,body,why,cons_done=C_ALL,sketch=list(done),now=[key],zoom=zoom or [key],group=group)
    done.append(key)
HAIR_WHY="Les cheveux de manga se dessinent en quelques grosses mèches, pas en brins : chaque mèche a une base près du crâne et une pointe (Skyrye Design ; Clip Studio)."
part("08","oeil","L'œil et le sourcil froncé","""
<p>Estompe d'abord les <b>grandes masses</b> de l'étape 2 à la mie de pain : elles ont fait leur travail. Garde les repères, le crâne et les volumes.</p>
<ul>
<li><b>La grande ligne du sourcil</b>, de (5,7 ; 8,7) à (8,4 ; 7,5), en deux ou trois morceaux qui se suivent. Elle suit la ligne des sourcils de l'étape 5, en montant vers la droite.</li>
<li><b>L'œil</b> : un petit ovale presque vertical, haut d'environ 0,7 cm, juste sous cette ligne, puis la <b>pupille</b>, un petit rond centré en """+c(480,582)+""".</li>
<li><b>Les plis de colère</b> entre l'œil et l'arête du nez : 3 ou 4 traits courts et obliques, entre """+c(410,530)+""" et """+c(455,600)+""".</li>
</ul>""","On commence le visage par les yeux, posés sur leur ligne guide : c'est la partie qui donne l'expression et sur laquelle tout le reste du visage s'aligne (Clip Studio : cercle, ligne médiane, lignes guides, puis les parties ; 模写 : les yeux après la mise en place).",group="Le croquis, partie par partie")
part("09","nez","Le nez","""
<ul>
<li>Un petit <b>triangle pointé vers la gauche</b>, avec sa pointe exactement sur A (5,9 ; 9,5) et sa base vers (6,5 ; 9,5).</li>
<li>À gauche du nez, le petit trait du <b>bord du visage</b>, de (5,6 ; 8,7) à (5,5 ; 9,6).</li>
<li>Sous le nez, le trait presque horizontal de (5,4 ; 9,9) à (6,5 ; 10,0), qui sépare le nez de la bouche.</li>
</ul>""","Le nez se place sur la ligne médiane du visage, entre la ligne des yeux et celle de la bouche (Clip Studio, lignes guides du visage).")
part("10","bouche","La bouche grande ouverte","""
<ul>
<li><b>Le contour extérieur d'abord</b> : il part de la gauche vers (6,7 ; 9,6), monte jusqu'à (7,3 ; 9,0), redescend sur la droite jusqu'à (8,6 ; 10,3), et le bas de la bouche arrive vers (7,8 ; 11,2). Elle tient dans un rectangle d'environ 1,9 cm de large et 2,2 cm de haut.</li>
<li><b>Les dents du haut</b>, une rangée de petits rectangles entre """+c(500,665)+""" et """+c(545,690)+""" ; puis <b>les dents du bas</b>, entre """+c(520,725)+""" et """+c(550,750)+""".</li>
<li><b>La langue</b>, une courbe dans le bas de la bouche, puis le contour de la zone noire du fond de la bouche, <b>sans la remplir</b> (étape 29).</li>
</ul>""","Du contour vers l'intérieur : la forme générale de la bouche fixe la place des dents et de la langue (du global au local, recherche 2).")
part("11","joue","La joue, la mâchoire et le menton","""
<ul>
<li><b>La ligne de la mâchoire</b> : elle part sous l'oreille, vers """+c(665,660)+""", et descend jusqu'à """+c(650,760)+""".</li>
<li><b>Le menton</b> : il rejoint la bouche en passant par B """+c(545,800)+""".</li>
<li>Les petites marques de la <b>pommette</b>, vers (8,7 ; 8,4).</li>
<li>Les <b>hachures sous la mâchoire</b>, entre (9,0 ; 10,2) et (9,6 ; 11,0) : des traits courts, serrés, tous dans le même sens.</li>
</ul>""","On ferme la forme du visage autour des éléments déjà placés : chaque nouveau trait s'ancre sur ce qui existe (How2Sketch, principe 3).")
part("12","oreille","L'oreille","""
<ul>
<li>Le <b>contour</b> d'abord, dans l'ovale de l'étape 5 : le haut vers """+c(668,478)+""", le bord extérieur vers """+cx(720)+""" cm, le bas du lobe vers """+c(680,655)+""".</li>
<li>Puis la <b>courbe intérieure</b> qui suit le bord, et le petit creux au centre, autour de C.</li>
<li>Les deux ou trois <b>mèches courtes</b> devant l'oreille (les favoris), vers """+c(615,525)+""".</li>
</ul>""","L'oreille se place entre la ligne des sourcils et celle du nez : son lobe tombe à la hauteur de la pointe du nez (contrôle 3).")
step("13","✔ Contrôle n° 3 : le visage","œil + règle",checks(CHECKS_3)+WARN,
"Le visage est exactement là où Grégory a décroché la dernière fois : on vérifie la position relative de l'œil, du nez, de la bouche et de l'oreille avant de dessiner les cheveux par-dessus (Ostrofsky et al. sur les erreurs de placement du visage).",
cons_done=C_ALL,sketch=list(done),cons_now=['checks3'],zbox=FACE_BOX)
part("14","front","Les mèches du front","""
<ul>
<li>Quatre ou cinq <b>mèches pointues qui descendent sur le front</b>, entre """+cx(380)+""" et """+cx(610)+""" cm de large, depuis environ """+cx(420)+""" cm du haut.</li>
<li>Elles passent <b>par-dessus</b> le haut du crâne et s'arrêtent sur la ligne du sourcil : la plus longue touche presque l'œil.</li>
<li>Trace chaque mèche en <b>deux courbes qui se rejoignent en pointe</b>, de la base vers la pointe, d'un geste du coude plutôt que du poignet.</li>
</ul>""","On commence les cheveux par le devant, la frange, puis les côtés, puis l'arrière (Clip Studio : 前髪 → サイド → 後ろ髪). Un trait long se trace en bougeant le bras depuis le coude (Clip Studio).",tool="HB, traits longs")
part("15","meches_g","Les mèches de gauche","""
<ul>
<li>Le <b>contour extérieur</b> du côté gauche, de haut en bas : il part de """+c(300,95)+""", descend en dents de scie et forme trois pointes vers la gauche, en """+c(315,455)+""", """+c(270,630)+""" et """+c(305,750)+""".</li>
<li>Puis les <b>lignes intérieures</b> de ces mèches : de longues courbes qui partent du crâne et rayonnent vers le haut et vers la gauche.</li>
</ul>""",HAIR_WHY,tool="HB, traits longs")
part("16","meches_d","Les mèches du sommet et de droite","""
<ul>
<li>Trois longues mèches <b>sortent par le haut du cadre</b>, vers """+cx(430)+""", """+cx(560)+""" et """+cx(670)+""" cm du bord gauche.</li>
<li>La grande mèche du sommet : une pointe en """+c(750,165)+""", avec un côté qui redescend vers """+c(640,340)+""" et l'autre vers """+c(800,380)+""".</li>
<li>Le <b>contour de droite</b> : il part de """+c(870,100)+""" et descend presque à la verticale jusque vers """+c(850,600)+""", au-dessus de l'épaule.</li>
<li>Termine par les lignes intérieures des mèches, toujours de la base vers la pointe.</li>
</ul>""",HAIR_WHY+" Les mèches suivent un même mouvement d'ensemble, avec quelques exceptions pour éviter un effet figé (Clip Studio).",tool="HB, traits longs")
S[-1]['zoom']=None; S[-1]['zbox']=(420,0,1010,720)
part("17","cou","Le cou, la poitrine et l'épaule arrière","""
<ul>
<li>Les deux <b>muscles du cou</b> en V, sur les lignes de l'étape 6 : de """+c(690,640)+""" et de """+c(895,690)+""" jusqu'à D """+c(790,868)+""".</li>
<li>Les lignes de la <b>poitrine</b> visibles au-dessus du maillot.</li>
<li>Le contour de l'<b>épaule arrière</b>, autour de K """+c(1090,630)+""", jusqu'au bord droit du cadre.</li>
</ul>""","On descend de la tête vers le corps en s'appuyant sur le V du cou, déjà vérifié au contrôle 2 (ancrage, How2Sketch, principe 3).",group=None)
part("18","bras_haut","L'épaule et le haut du bras","""
<ul>
<li>Le <b>contour extérieur</b> de l'épaule et du bras, à gauche : la bosse de l'épaule vers """+c(330,800)+""", puis la descente jusque vers """+c(360,1100)+""" et vers le coude F """+c(520,1330)+""".</li>
<li>Le <b>contour intérieur</b>, contre le maillot, de """+c(560,900)+""" vers """+c(600,1150)+""".</li>
<li>Les lignes des <b>muscles</b> : la courbe de l'épaule (deltoïde) entre """+c(380,880)+""" et """+c(470,1000)+""", puis le biceps.</li>
</ul>""","Le contour d'abord, les muscles ensuite : du global au local, à l'intérieur de chaque partie.")
part("19","avant_bras","L'avant-bras","""
<ul>
<li>Le <b>contour du haut</b>, du bracelet """+c(264,1190)+""" vers """+c(450,1200)+""", puis jusqu'au coude.</li>
<li>Le <b>contour du bas</b>, de """+c(260,1350)+""" vers """+c(400,1390)+""" puis """+c(520,1360)+""".</li>
<li>Les lignes de muscles de l'avant-bras, peu nombreuses.</li>
</ul>""","L'avant-bras s'ancre sur le coude F et sur le poignet G, déjà posés (ancrage).")
part("20","poing_tendu","Le bracelet et le poing tendu","""
<ul>
<li>Le <b>contour du bracelet noir</b>, entre """+cx(82)+""" et """+cx(264)+""" cm de large et entre """+cx(1176)+""" et """+cx(1361)+""" cm de haut, avec ses bords irréguliers. <b>Ne le remplis pas</b> (étape 29).</li>
<li>Le <b>poing</b>, coupé par le bord gauche du cadre : les doigts repliés empilés, et l'ongle du pouce vers (1,2 ; 15,9).</li>
</ul>""","Un aplat noir se dessine d'abord comme une forme, par son contour, puis se remplit à la fin (ordre du manga : crayonné, encrage, aplats).")
part("21","poing_av","Le poing au premier plan","""
<ul>
<li>Le <b>contour</b> du poing, dans la boîte de l'étape 6 (de 13 à 18 cm en largeur, de 11,3 à 16,3 cm en hauteur).</li>
<li>La <b>courbe des jointures</b> en haut : """+c(930,900)+""", """+c(1040,850)+""", """+c(1200,880)+""".</li>
<li>La <b>courbe des doigts repliés</b> en bas : """+c(950,1030)+""", """+c(1100,1080)+""", """+c(1235,1010)+""".</li>
<li>Puis les séparations entre les doigts et les plis des articulations.</li>
</ul>""","Le raccourci se règle par la boîte en perspective de l'étape 6 : on dessine le poing dans la boîte, pas de mémoire (recherche 2, §4, couche 3D).")
step("22","✔ Contrôle n° 4 : les bras et les poings","œil + règle",checks(CHECKS_4)+WARN,
"Un deuxième point de contrôle avant le vêtement : le raccourci du bras et la taille du poing sont les deux erreurs les plus probables sur cette case (H13).",
cons_done=C_ALL,sketch=list(done),cons_now=['checks4'])
part("23","maillot","Le maillot déchiré","""
<ul>
<li>Le <b>grand contour du maillot</b>, de l'épaule E jusqu'à l'épaule arrière K : c'est lui qui sépare la peau du tissu noir.</li>
<li>Le <b>contour des zones noires</b> : le bord déchiré du haut, près du cou, de """+c(620,860)+""" à """+c(950,900)+""" ; le bord déchiré du bas, de """+c(640,1150)+""" à """+c(1000,1230)+""".</li>
<li>Les déchirures sont des <b>zigzags irréguliers</b> : regarde d'abord les grandes pointes, ajoute les petites ensuite.</li>
<li><b>Ne remplis pas</b> : le noir vient à l'étape 28.</li>
</ul>""","En manga, un aplat noir est une forme à part entière : on dessine son contour comme celui d'un objet, et on le remplit après l'encrage.")
part("24","ceinture","La ceinture et ses pans","""
<ul>
<li>La <b>bande de la ceinture</b>, qui monte de la gauche vers la droite, de """+c(280,1450)+""" à """+c(1000,1205)+""".</li>
<li>Le <b>pan gauche</b>, qui s'arrête en pointe vers """+c(410,1660)+""", et le <b>pan vertical</b>, qui descend jusqu'à """+c(830,1842)+""".</li>
<li>Les <b>plis</b> du tissu, en traits souples.</li>
</ul>""","On finit par les grandes formes du vêtement, de haut en bas.")
part("25","pantalon","Le pantalon et la jambe","""
<ul>
<li>Les <b>bords déchirés</b> du pantalon en bas à gauche, puis les grands plis.</li>
<li>La <b>jambe à droite</b>, entre """+cx(1000)+""" et 18 cm de large, à partir de """+cx(1200)+""" cm du haut, avec ses longs traits.</li>
</ul>""","Les parties les moins importantes en dernier : si le temps manque, c'est là qu'on simplifie.")
PART_KEYS=list(done)
HEAD_KEYS=['oeil','nez','bouche','joue','oreille','front','meches_g','meches_d']
BODY_KEYS=[k for k in PART_KEYS if k not in HEAD_KEYS]

# ───────────── Partie 3 : l'encrage au crayon, les noirs et les finitions ─────────────
step("26","Repasser le trait : la tête","B à 2B","""
<ul>
<li><b>Tapote toute la construction à la mie de pain</b> : il doit n'en rester qu'un fantôme. Garde seulement le cadre.</li>
<li>Repasse chaque trait du visage et des cheveux <b>une seule fois</b>, d'un trait décidé. Les <b>contours extérieurs plus appuyés</b> (2B), les lignes intérieures plus fines (B).</li>
<li>Pour les mèches, appuie à la base et <b>relâche vers la pointe</b> : le trait s'affine tout seul.</li>
</ul>""","L'équivalent au crayon de l'encrage (ペン入れ) : c'est l'étape où l'on choisit chaque trait une fois pour toutes (recherche 2, §5).",
cons_done=['frame'],sketch=BODY_KEYS,now=HEAD_KEYS,zbox=(230,0,1000,860),group="Le trait final, les noirs et les finitions")
step("27","Repasser le trait : le corps","B à 2B","""
<ul>
<li>Même règle : un seul passage, plus appuyé sur les contours extérieurs (bras, poings, ceinture), plus fin à l'intérieur (muscles, plis, doigts).</li>
<li>Si tu es droitier, travaille de haut en bas et de gauche à droite, pour ne pas frotter ce qui est déjà fait.</li>
</ul>""","Même principe que l'étape 26.",cons_done=['frame'],ink=HEAD_KEYS,now=BODY_KEYS)
step("28","Les aplats : le maillot","4B à 6B (ou 8B)","""
<ul>
<li>Repasse d'abord le <b>bord</b> de chaque zone noire avec la pointe bien taillée, puis remplis par <b>couches croisées</b>, sans tout appuyer d'un coup. Trois couches légères donnent un noir plus dense qu'une seule couche écrasée.</li>
<li>Le maillot est la plus grande zone noire : prends ton temps, et garde la feuille de brouillon sous ta main.</li>
</ul>""","Les aplats (ベタ) viennent après le trait dans la chaîne du manga (recherche 2, §5).",cons_done=['frame'],ink=PART_KEYS,now=['ap_maillot'])
step("29","Les aplats : ceinture, bracelet, bouche","4B à 6B","""
<ul>
<li>La <b>ceinture et ses deux pans</b>, puis le <b>bracelet</b>, puis le <b>fond de la bouche</b> (autour des dents et de la langue, avec une pointe bien taillée).</li>
</ul>""","Du plus grand au plus petit : les petites zones demandent une pointe fine et se font en dernier.",cons_done=['frame'],ink=PART_KEYS+['ap_maillot'],now=['ap_ceinture','ap_poing_tendu','ap_bouche'])
step("30","Les hachures du corps","HB ou B, très bien taillé","""
<ul>
<li>Des <b>petits traits parallèles</b> qui suivent la forme : sur l'épaule, l'avant-bras, le cou, le poing et les plis du pantalon.</li>
<li>Garde la même direction dans une même zone ; tourne la feuille plutôt que ta main.</li>
</ul>""","Les hachures au crayon remplacent les trames de l'original (recherche 2, §5, adaptation au crayon).",cons_done=['frame'],ink=PART_KEYS+['ap_maillot','ap_ceinture','ap_poing_tendu','ap_bouche'],now=['hach'])
step("31","Les effets (option)","HB ou B","""
<ul>
<li>Les <b>rochers hachurés</b> : des traits parallèles en diagonale, bien serrés, à gauche et en haut à gauche.</li>
<li>Les éclats et les lignes d'effet en bas de la case.</li>
</ul>""","Facultatif : ce n'est pas le personnage. Ta case est réussie sans.",cons_done=['frame'],ink=PART_KEYS+['ap_maillot','ap_ceinture','ap_poing_tendu','ap_bouche','hach'],now=['effets'])
step("32","Gommer et contrôle final","gomme plastique taillée","""
<ul>
<li>Gomme les repères et la construction qui restent visibles, puis retouche les traits que la gomme a affaiblis.</li>
<li><b>Contrôle final</b> : pose ta feuille à côté du modèle affiché à la même taille, ou prends-la en photo et compare les deux images côte à côte. Regarde d'abord la silhouette d'ensemble, puis la tête.</li>
</ul>""","La vérification finale par comparaison (ArtKrit, Sketchwise, recherche 2, §3).",ink=PART_KEYS+['ap_maillot','ap_ceinture','ap_poing_tendu','ap_bouche','hach','effets'],erase=True)
