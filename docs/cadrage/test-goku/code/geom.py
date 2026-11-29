# Géométrie de construction, en pixels de l'image source (1255 x 1920)
W, H = 1255, 1920
PX_PER_CM = (1255/18 + 1920/27.5) / 2   # cadre 18 x 27,5 cm
def cm(p): return (round(p[0]/PX_PER_CM, 1), round(p[1]/PX_PER_CM, 1))

THIRDS_X = [W/3, 2*W/3]
THIRDS_Y = [H/3, 2*H/3]

PTS = {  # repères clés
 'A': ((415, 660), "pointe du nez"),
 'B': ((545, 800), "menton"),
 'C': ((692, 560), "centre de l'oreille"),
 'D': ((790, 868), "base du cou (le V des muscles du cou)"),
 'E': ((430, 885), "épaule droite de Goku (articulation)"),
 'F': ((520, 1330), "coude"),
 'G': ((180, 1262), "poignet (milieu du bracelet noir)"),
 'H': ((60, 1180), "poing tendu (coupé par le bord)"),
 'I': ((1080, 960), "centre du poing au premier plan"),
 'J': ((950, 1240), "nœud de la ceinture"),
 'K': ((1090, 630), "épaule gauche de Goku (sous le maillot noir)"),
}

MASSES = {
 'tete': [(275,0),(885,0),(905,560),(770,700),(560,815),(400,705),(268,640)],
 'torse': [(405,845),(1095,615),(1190,1190),(560,1430)],
 'bras': [(330,830),(470,875),(610,1100),(605,1350),(540,1395),(200,1375),(0,1315),(0,1035),(130,1040),(250,1170),(350,1160),(345,1000)],
 'poing': [(905,790),(1255,790),(1255,1135),(905,1135)],
 'ceinture': [(280,1450),(1000,1205),(1010,1840),(830,1845),(720,1500),(330,1480)],
 'jambe': [(1000,1260),(1255,1220),(1255,1920),(1000,1920)],
}

SPINE = [(600,560),(790,868),(950,1240)]
ARM_AXIS = [(430,885),(520,1330),(470,1280),(180,1262),(60,1180)]

# Tête
CRANE = ((600,555), 165)
BROW = [(405,612),(478,582),(560,545),(650,490)]
FACE_AXIS = [(468,470),(445,585),(415,660),(505,715),(545,800)]
JAW = [(672,645),(640,752),(548,802)]
EAR = ((695,558), (48,86), -8)   # centre, demi-axes, angle

# Corps
NECK = [[(690,640),(790,868)], [(895,690),(790,868)]]
SHOULDERS = [(430,885),(1090,630)]
RIBCAGE = ((745,1010),(290,215),-20)
HIPS = [(330,1450),(1000,1225)]
UPPER_ARM = ((430,885),(520,1330),105)   # début, fin, demi-largeur
FOREARM = ((470,1280),(180,1262),105)
FIST_L = [(0,1040),(130,1050),(135,1305),(0,1310)]
FIST_R_BOX = [(905,850),(1010,790),(1240,805),(1255,1060),(1150,1130),(950,1130)]
KNUCKLES = [(930,900),(1040,850),(1200,880)]
PHALANGES = [(950,1030),(1100,1080),(1235,1010)]

# Zones d'effets (rochers hachurés, etc.) — optionnels
EFFECTS = [
 [(110,715),(290,715),(290,1085),(110,1085)],
 [(0,780),(145,780),(145,1015),(0,1015)],
 [(0,1385),(235,1385),(235,1920),(0,1920)],
 [(262,0),(345,0),(345,105),(262,105)],
 [(650,1820),(910,1820),(910,1920),(650,1920)],
]
FACE = [(395,470),(765,470),(765,822),(395,822)]

CHECKS_1 = [
 ("Le nez (A) tombe presque sur le croisement du tiers vertical gauche et du tiers horizontal haut (0,3 cm en dessous).", [(415,640),(415,660)]),
 ("Fil à plomb : l'épaule (E) est quasiment sous le nez (A) (≈ 6 cm du bord gauche, 0,3 cm d'écart).", [(415,660),(430,885)]),
 ("Fil à plomb : le coude (F) est presque sous le menton (B) (≈ 7,5–7,8 cm du bord gauche).", [(545,800),(520,1330)]),
 ("L'axe de l'avant-bras est posé sur le tiers horizontal bas (18,3 cm) : du poignet (G) jusqu'au départ du coude, il ne s'en écarte pas de plus de 0,3 cm.", [(180,1262),(470,1280)]),
 ("Le nœud de ceinture (J) est à la même hauteur que le poignet (G) (≈ 18 cm du haut).", [(180,1262),(950,1240)]),
 ("Le poing du premier plan est aussi large que la tête du nez à l'arrière du crâne (≈ 5 cm chacun).", [(415,560),(765,560),(905,1150),(1255,1150)]),
]

CHECKS_2 = [
 ("La ligne des épaules (E→K) et la ligne de ceinture sont presque parallèles : environ 21° et 19° au-dessus de l'horizontale, en montant vers la droite.", [(430,885),(1090,630),(330,1450),(1000,1225)]),
 ("Le V du cou se referme en D, 0,7 cm à gauche du tiers vertical droit (12 cm), et presque à la même hauteur que l'épaule E (0,2 cm plus haut).", [(790,868),(837,868)]),
 ("La largeur du bras au biceps (≈ 3 cm) est à peu près égale à la hauteur du bracelet noir (≈ 2,7 cm).", [(355,1100),(565,1100),(180,1170),(180,1360)]),
 ("Le cercle du crâne va de 6,2 à 11,0 cm en largeur : le nez (A) dépasse de 0,3 cm à gauche du cercle, et le menton (B) descend 1,2 cm sous le bas du cercle (10,3 cm du haut).", [(415,660),(435,660),(545,720),(545,800)]),
]
