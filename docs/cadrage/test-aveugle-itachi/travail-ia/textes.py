import json
T={}
T['preparation']=("<ul><li>Pose une feuille A4 en <b>paysage</b>. Prépare un crayon HB, un B ou 2B, un 4B à 6B, une gomme mie de pain et une règle graduée.</li>"
"<li>Au HB très léger, trace un rectangle de {D:320,40,1200,40} de large sur {D:320,40,320,573} de haut, bien centré sur la feuille : c'est le cadre de la case.</li>"
"<li>Partage-le en tiers : deux verticales à {X:613} et {X:907} du bord gauche, deux horizontales à {Y:218} et {Y:395} du bord haut.</li>"
"<li>Toutes les positions données ensuite se mesurent depuis le <b>coin haut-gauche</b> du cadre : (distance au bord gauche ; distance au bord haut).</li>"
"<li>Tu dessines seulement Itachi : laisse Sasuke, les rochers, la pluie, la bulle et les bruitages.</li></ul>")
T['texte_masses']=("<ul><li><b>Tête et chevelure</b> : une grosse masse ronde dans le tiers droit, du sommet {P:940,60} jusqu'aux mèches qui pendent sous le menton, vers {Y:482}.</li>"
"<li><b>Buste</b> : le cou et le haut noir remplissent le coin en bas à droite, du bas de la case jusqu'à la queue de cheval, vers {P:1198,330}.</li>"
"<li><b>Bras et main</b> : une longue bande qui entre par le bas, entre {X:552} et {X:688}, et monte en diagonale jusqu'au bord gauche, où la main touche le front de Sasuke vers {P:337,243}.</li>"
"<li>Trace l'<b>axe du bras</b> d'un seul geste : du bas ({P:618,571}) au poignet ({P:513,398}), puis il se casse un peu pour aller au bout des doigts.</li>"
"<li>Trace la <b>médiane du visage</b>, en biais : du milieu du bandeau ({P:820,272}) au menton ({P:964,469}). La tête est très penchée vers la gauche, vers Sasuke.</li></ul>")
T['tete_texte']=("<ul><li><b>Cercle du crâne</b> : centre {P:935,214}, il touche le sommet A ({P:940,60}). Le bas du cercle passe sous l'œil : le visage déborde du cercle en bas à gauche, parce que la tête plonge.</li>"
"<li><b>Médiane</b> (courbe légère) : du milieu du bandeau {P:820,272}, entre les deux yeux {P:880,342}, au milieu de la bouche {P:940,430}, jusqu'au menton E.</li>"
"<li><b>Ligne des yeux</b> : de {P:838,356} à {P:935,326}, elle monte vers la droite et passe par C.</li>"
"<li><b>Bas du nez</b> : de {P:885,426} à {P:945,408}, elle passe par D. <b>Bouche</b> : de {P:918,437} à {P:968,427}.</li>"
"<li><b>Oreille</b> : une ellipse étroite et debout, centrée en {P:1024,240}, de F ({P:1022,198}) jusqu'à {Y:286}.</li></ul>")
T['corps_texte']=("<ul><li><b>Avant-bras</b> : un cylindre qui s'affine, de {P:618,571} (largeur L–M) au poignet {P:513,398} (largeur K–{P:548,385}).</li>"
"<li><b>Dos de la main</b> : une boîte en biais, coins {P:425,293} (jointures), {P:548,385} (poignet en haut), K ({P:477,412}) et {P:405,378}.</li>"
"<li><b>Doigts tendus</b> : une boîte longue et fine des jointures {P:425,293} jusqu'au front de Sasuke ({P:335,240}).</li>"
"<li><b>Cou</b> : un cylindre presque vertical, bords à {X:1004} et {X:1184}, de {Y:290} à {Y:480}.</li>"
"<li><b>Encolure</b> : la courbe du haut noir sous le cou, de {P:1003,440} par {P:1100,515} jusqu'à {P:1185,400}.</li></ul>")
def m(t,l): return {"texte":t,"lignes":l}
T['controles']={
 "c1":{"titre":"Contrôle n° 1 : les repères","mesures":[
   m("Le bout des doigts I et le coin du bandeau B sont presque à la même hauteur ({Y:243} et {Y:250}) : une règle posée à plat touche les deux.",[[337,243],[792,250]]),
   m("Le menton E et l'anneau du collier H sont à la même hauteur ({Y:469} et {Y:466}).",[[964,469],[1062,466]]),
   m("L'œil C est à mi-chemin entre B et E : BC = CE = {D:792,250,912,333}.",[[792,250],[912,333],[912,333],[964,469]]),
   m("L'ongle du pouce J est presque sous I (à peine {D:337,397,344,397} à droite) et il tombe sur l'horizontale du tiers bas ({Y:395}).",[[337,243],[344,397],[320,395],[480,395]]),
   m("C et D collent à la verticale du 2e tiers ({X:907}) : C juste à droite, D juste à gauche.",[[907,300],[907,450]])]},
 "c2":{"titre":"Contrôle n° 2 : les volumes","mesures":[
   m("Rayon du crâne = {D:935,214,940,60} (du centre au sommet A). Le cercle frôle le bord gauche des cheveux, vers {P:773,221}.",[[935,214],[940,60],[935,214],[781,214]]),
   m("Le bord haut de la boîte de la main, des jointures {P:425,293} au poignet {P:548,385}, mesure lui aussi environ ce rayon : {D:425,293,548,385}.",[[425,293],[548,385]]),
   m("Au poignet, l'avant-bras ne fait plus qu'un peu plus de la moitié de sa largeur du bas : K–{P:548,385} = {D:477,412,548,385} contre L–M = {D:552,571,688,571}.",[[477,412],[548,385],[552,571],[688,571]]),
   m("La médiane croise la ligne des yeux en {P:880,342}, entre les deux yeux mais un peu plus près de l'œil du fond.",[[820,272],[964,469],[838,356],[935,326]])]},
 "c3":{"titre":"Contrôle n° 3 : le visage","mesures":[
   m("Œil C → pointe du nez D = {D:912,333,903,421} : c'est la hauteur de l'oreille, de F au début des hachures sous l'oreille {P:1044,284} ({D:1022,198,1044,284}).",[[912,333],[903,421],[1022,198],[1044,284]]),
   m("La pointe du nez D est presque sous l'œil C, décalée de {D:903,421,912,421} vers la gauche.",[[912,333],[912,421],[912,421],[903,421]]),
   m("Le milieu de la bouche, {P:942,431}, est sur la médiane.",[[880,342],[964,469]])]},
 "c4":{"titre":"Contrôle n° 4 : le bras et la main","mesures":[
   m("Du bout des doigts I à l'ongle du pouce J ({D:337,243,344,397}) = longueur du dos de la main, des jointures {P:425,293} au poignet {P:548,385} ({D:425,293,548,385}).",[[337,243],[344,397],[425,293],[548,385]]),
   m("Le pouce, de l'ongle J au dessous du poignet K ({D:344,397,477,412}), est presque aussi long que le bas du bras L–M ({D:552,571,688,571}).",[[344,397],[477,412],[552,571],[688,571]]),
   m("La coulure de sang sous la main ({P:430,438}) tombe juste à la verticale du point le plus à droite des doigts repliés ({P:429,327}).",[[429,327],[430,438]])]}}
P={}
def part(i,titre,texte,pq,outil="HB, léger"): P[i]={"titre":titre,"texte":texte,"pourquoi":pq,"outil":outil}
part("yeux","Les yeux et le sourcil",
 "<ul><li>Commence par l'œil le plus proche, posé sur C et sur la ligne des yeux : la paupière du haut est un trait épais de {P:893,331} à {P:930,326}, qui monte à peine.</li>"
 "<li>Juste dessous, l'œil mi-clos : une petite amande sombre de {P:900,333} à {P:925,338}, les cils vers le bas.</li>"
 "<li>Au-dessus, le sourcil froncé : deux traits courts et obliques, entre {P:892,320} et {P:918,306}.</li>"
 "<li>Puis l'autre œil, plus bas à gauche sur la même ligne et presque caché : une petite tache sombre en pointe, de {P:838,336} à {P:862,352}.</li></ul>",
 "Les yeux donnent l'expression et l'inclinaison de la tête : tout le visage se cale ensuite sur eux.")
part("nez","Le nez",
 "<ul><li>Sur la ligne du bas du nez, l'aile du nez : un trait court et courbe de {P:899,418} à {P:910,409}.</li>"
 "<li>Puis la pointe du nez, au repère D : une petite bosse du contour qui va de {P:889,425} à {P:916,430} en passant par {P:904,419}.</li></ul>",
 "Le nez pointe vers le bas et vers Sasuke : c'est lui qui dit où regarde la tête penchée.")
part("bouche","La bouche",
 "<ul><li>Sur la ligne de la bouche, la lèvre du haut : un trait de {P:920,431} à {P:962,422}.</li>"
 "<li>Dessous, presque parallèle, le bord de la lèvre du bas, de {P:926,437} à {P:952,433} : laisse une bande blanche entre les deux, la bouche est entrouverte.</li>"
 "<li>Au coin droit, le sang qui sort : un petit triangle hachuré de {P:950,425} à {P:967,422}, qui descend en pointe vers {P:960,445}.</li></ul>",
 "La bouche entrouverte et le sang racontent la scène ; on la pose avant le menton pour construire le menton autour.")
part("joue_menton","La joue, la mâchoire et le menton",
 "<ul><li>Pars du bandeau et descends le long de la pointe de mèche posée sur la joue : de {P:912,286} jusqu'à sa pointe {P:946,392}, puis remonte de l'autre côté jusqu'à {P:953,318}.</li><li>La joue droite, contre la grande mèche : un long trait de {P:953,318} jusqu'à la mâchoire, en {P:994,477}.</li>"
 "<li>Le dessous du visage : depuis le coin de la bouche {P:920,432}, le contour descend en s'arrondissant jusqu'au menton E ({P:964,469}), qui fait une petite pointe.</li>"
 ""
 "<li>Ajoute la cicatrice, un trait fin et droit de {P:888,345} à {P:940,372}, puis les coulées d'eau sur la joue (traits doubles, arrondis en bas).</li></ul>",
 "Le contour du bas du visage est aussi le bord des mèches noires : en le posant maintenant, tu sais exactement où le noir s'arrêtera.")
part("oreille","L'oreille",
 "<ul><li>Sur l'ellipse, trace le bord extérieur en partant du haut (F, {P:1022,198}) : à gauche il descend presque droit jusqu'à {P:1000,278}, à droite il s'arrondit jusqu'à {P:1059,278}.</li>"
 "<li>Dedans, le grand pli : un trait qui part de {P:1009,225}, file à droite, puis descend jusqu'à {P:1035,268} où il finit par un petit trait couché.</li>"
 "<li>En haut, le petit pli de {P:1008,214} à {P:1030,203}, avec un triangle de hachures.</li></ul>",
 "L'oreille est la charnière entre le visage et la nuque : sa place verrouille l'inclinaison de toute la tête.")
part("bandeau","Le bandeau frontal",
 "<ul><li>Le bord haut de la plaque, de B ({P:792,250}) à {P:849,217} ; il passe derrière la mèche et ressort à la pointe {P:882,209}.</li>"
 "<li>Le bord gauche, de B à {P:818,322}, puis le bas de la plaque jusqu'à {P:873,302}.</li>"
 "<li>À droite de la mèche, le morceau de bandeau en pointe : de {P:882,209} à {P:908,282}.</li>"
 "<li>Sous la plaque, la bande de tissu : un ruban étroit de {P:825,322} à {P:873,309}, et son petit bout à droite de la mèche ({P:889,292} à {P:912,293}).</li>"
 "<li>Enfin le symbole de Konoha (la feuille en spirale) vers {P:826,282}, et la rayure qui le barre de {P:805,295} à {P:858,271}.</li></ul>",
 "Le bandeau est posé sur le front et les mèches passent par-dessus : il doit être en place avant elles.")
part("meche_centrale","La mèche du front",
 "<ul><li>Elle naît en haut, vers {P:876,205}. Trace ses deux bords en descendant : à gauche contre la plaque, à droite contre la pointe du bandeau.</li>"
 "<li>Elle traverse la bande de tissu et finit en pointe fine vers {P:886,345}, entre les deux yeux.</li>"
 "<li>Plus bas à gauche, la petite mèche sur l'œil du fond : de {P:849,349} jusqu'à sa pointe {P:868,408}.</li></ul>",
 "C'est la frange : on commence les cheveux par l'avant, chaque mèche de sa base vers sa pointe.")
part("meches_gauches","Les mèches de gauche",
 "<ul><li>À gauche du bandeau, le bord des cheveux part de {P:774,261} : trace la première mèche jusqu'à sa pointe {P:804,404}.</li>"
 "<li>Puis la deuxième, qui part sous le coin de la plaque ({P:803,318}) et file jusqu'à sa pointe {P:853,459}.</li>"
 "<li>Les pointes s'affinent jusqu'à un simple trait : lève le crayon en fin de geste.</li></ul>",
 "Ces mèches encadrent le visage côté gauche ; elles prolongent la masse du crâne vers le bas.")
part("meche_joue","La grande mèche de la joue",
 "<ul><li>Elle part du haut de la tête, sous la ligne du bandeau, vers {P:950,194}.</li>"
 "<li>Son bord gauche suit la pointe du bandeau puis la joue ; une pointe fine se détache et descend sur la joue jusqu'à {P:944,363} : ses bords sont déjà tracés avec la joue.</li>"
 "<li>Son bord droit longe l'oreille ({P:997,293}) puis le cou, et la mèche finit en pointe vers {P:999,503}.</li></ul>",
 "Cette mèche sépare le visage du cou : elle donne la profondeur entre l'avant et l'arrière de la tête.")
part("meches_menton","Les mèches sous le menton",
 "<ul><li>Leur bord haut est le dessous du visage, déjà posé.</li>"
 "<li>Trace les fins traits blancs qui séparent les mèches (deux traits très rapprochés qui se rejoignent en pointe) : de {P:880,438} à {P:895,497}, de {P:892,433} à {P:943,528}, et de {P:932,450} à {P:943,522}.</li>"
 "<li>Ferme la masse en bas d'un trait très léger, de {P:849,500} à {P:1001,514} : c'est la limite avec le haut noir, elle disparaîtra sous le noir.</li></ul>",
 "Sous le menton tout sera noir : les traits blancs sont les seuls repères des mèches, il faut les réserver dès le croquis.")
part("crane","Le crâne et la nuque",
 "<ul><li>Le grand contour : pars de la gauche du bandeau ({P:773,257}), monte en suivant le cercle jusqu'au sommet A ({P:939,61}), et redescends derrière jusqu'à {P:1103,210}.</li>"
 "<li>Très léger, la ligne du bandeau qui fait le tour de la tête : de {P:880,203} jusqu'au-dessus de l'oreille, puis de {P:1045,203} vers l'arrière ({P:1126,226}). Le noir la cachera.</li>"
 "<li>Derrière l'oreille, les mèches de la nuque descendent en pointes jusqu'à {P:1093,318}.</li></ul>",
 "Le contour du crâne suit le cercle posé au début : c'est lui qui donne le volume de la tête sous les cheveux.")
part("queue","Le nœud et la queue de cheval",
 "<ul><li>Le nœud, au repère G : un anneau à bords doubles entre {P:1149,262} et {P:1137,310}.</li>"
 "<li>La queue de cheval part du nœud et sort du cadre à droite, vers {P:1198,335}.</li></ul>",
 "Le nœud termine l'arrière de la tête et marque où commence la nuque.")
part("cou","Le cou",
 "<ul><li>Le bord gauche du cou longe la grande mèche : un trait presque vertical de {P:1000,291} à {P:1004,464}.</li>"
 "<li>En haut à droite, sous les mèches de la nuque, le bord du cou va de {P:1063,288} à {P:1105,343}.</li>"
 "<li>Sous l'oreille, la bande d'ombre : un ruban hachuré qui part de {P:1051,288} et descend en s'élargissant vers le bas du cou.</li>"
 "<li>Puis les lignes de la gorge : le long trait presque vertical au milieu du cou et les plis au-dessus du collier.</li></ul>",
 "Le cou relie la tête penchée au buste : son bord gauche, bien vertical, montre que la tête bascule et pas le cou.")
part("avant_bras","L'avant-bras",
 "<ul><li>Le bord droit d'abord, d'un seul trait : du poignet {P:547,385} jusqu'au bas du cadre en M ({P:688,571}).</li>"
 "<li>Puis le bord gauche, de K ({P:480,415}) jusqu'à L ({P:550,571}). Les deux bords s'écartent en descendant.</li>"
 "<li>Laisse les petites taches et hachures pour la fin.</li></ul>",
 "Le bras vient vers nous : il est plus large en bas qu'au poignet, c'est ce qui le fait avancer.")
part("dos_main","Le dos de la main",
 "<ul><li>Le bord haut de la main prolonge celui du bras : de {P:547,385} remonte jusqu'aux jointures {P:430,290}.</li>"
 "<li>Le dessous du poignet : un trait de {P:436,402} à K ({P:481,411}), avec quelques hachures serrées au-dessus.</li></ul>",
 "Le dos de la main est le socle des doigts : on le pose avant eux, comme on pose le buste avant les bras.")
part("doigts_tendus","Les doigts sur le front",
 "<ul><li>Les deux doigts tendus partent des jointures ({P:429,289}) et vont toucher le front de Sasuke : bord haut jusqu'à {P:341,235}.</li>"
 "<li>Le bord du dessous revient du bout des doigts ({P:331,250}) vers {P:405,304}.</li>"
 "<li>Au bout, l'ongle sombre et les hachures d'ombre sous les doigts.</li></ul>",
 "C'est le geste de la scène (la pichenette sur le front) : place-le avec soin, le bout des doigts est sur le repère I.")
part("doigts_replies","Les doigts repliés et la bague",
 "<ul><li>Sous les doigts tendus, les autres doigts se replient en crochet : le crochet part de {P:375,300}, descend à gauche jusqu'à {P:337,332} et revient jusqu'à {P:360,380}.</li>"
 "<li>Le doigt le plus à droite forme un « ? » qui monte jusqu'à {P:429,327}.</li>"
 "<li>La petite bague sur le doigt du haut, vers {P:385,315}, puis les grandes taches de sang (contours d'abord, hachures dedans).</li></ul>",
 "Les doigts repliés donnent le volume de la main ; la bague et le sang sont des détails qu'on accroche sur eux.")
part("pouce","Le pouce et l'auriculaire",
 "<ul><li>Le pouce part du poignet et file à gauche : bord haut vers {P:389,380}, bord bas vers {P:437,406}.</li>"
 "<li>Au bout, l'ongle noir en J, un petit ovale vers {P:336,396}.</li>"
 "<li>Sous le pouce, le petit doigt replié qui pend, puis la coulure de sang qui tombe jusqu'à {P:428,439}.</li></ul>",
 "Le pouce ferme la forme de la main par le bas ; son ongle J est le point le plus bas de la main.")
part("haut_gauche","Le haut noir : l'épaule gauche",
 "<ul><li>Le contour de l'épaule : du bas de la case ({P:721,571}) il remonte vers la droite jusqu'aux pointes des mèches, vers {P:849,506}.</li>"
 "<li>Le petit cercle blanc (un bouton), vers {P:968,547}.</li>"
 "<li>Les reflets blancs du tissu : trace les deux bords de chaque fine bande blanche, à garder en réserve.</li></ul>",
 "Le vêtement vient après le corps qu'il couvre : il habille le buste déjà placé.")
part("haut_droit","Le col et le côté droit",
 "<ul><li>Le col : sa limite avec le cou suit la courbe de l'encolure, de {P:1016,487} jusqu'à {P:1185,344}.</li>"
 "<li>Sous le col, la bande noire qui encadre le filet, puis le côté droit qui descend jusqu'au bas de la case ({P:1078,571}).</li>"
 "<li>Les longs reflets blancs à droite : deux bords fins pour chacun.</li></ul>",
 "Le col dessine le bas du cou : c'est lui qui assoit la tête sur les épaules.")
part("filet","Le filet sous le col",
 "<ul><li>Le contour du triangle de filet : de {P:1019,520} en haut à gauche, jusqu'au bas de la case vers {P:1033,571}.</li>"
 "<li>Dedans, un quadrillage en diagonale : d'abord toutes les lignes dans un sens, puis toutes dans l'autre.</li></ul>",
 "Le filet est un motif : on pose le contour puis on remplit, ligne après ligne, sans compter les trous.")
part("collier","Le collier",
 "<ul><li>Les trois anneaux : à gauche vers {P:1021,432}, au milieu sur H ({P:1062,466}), à droite vers {P:1130,418}.</li>"
 "<li>Le cordon qui les relie : de l'anneau de gauche il descend vers H, puis remonte vers l'anneau de droite, et file derrière le cou jusqu'à {P:1154,318}.</li></ul>",
 "Le collier est posé sur le cou : il vient après lui et en suit la courbe.")
T['parties']=P
T['pourquoi']={
 "masses":"Avant tout détail, il faut que les trois grandes formes (tête, buste, bras) soient bien placées dans le cadre : une erreur ici se retrouverait partout.",
 "reperes":"Les repères sont des points précis de la case (nez, menton, oreille, doigts, poignet…) : tout le dessin viendra s'accrocher à eux.",
 "tete":"Le cercle, la médiane et les lignes guides donnent l'orientation de la tête penchée : les yeux, le nez et la bouche n'ont plus qu'à se poser dessus.",
 "corps":"Des volumes simples (cylindres, boîtes) font comprendre le raccourci du bras et de la main avant d'en dessiner les contours.",
 "c1":"Mesurer maintenant coûte une minute ; corriger un repère faux après avoir dessiné coûte tout le dessin.",
 "c2":"On vérifie que les volumes s'accordent entre eux avant de poser le moindre trait du dessin."}
json.dump(T,open('travail/textes.json','w'),ensure_ascii=False,indent=1)
print('ok')
