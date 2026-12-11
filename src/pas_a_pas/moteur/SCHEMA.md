# Format de `analyse.json`

Toutes les coordonnées sont en **pixels de `case.jpg`** (1200 × 573, origine en haut à gauche). Le moteur convertit en cm.

Dans les textes, n'écris **jamais** un nombre de cm à la main : utilise ces balises, que le moteur remplace par la valeur exacte en cm, mesurée depuis le coin haut-gauche du cadre.
- `{P:x,y}` → « (a ; b) » : position d'un point
- `{X:x}` → distance au bord gauche du cadre ; `{Y:y}` → distance au bord haut
- `{D:x1,y1,x2,y2}` → longueur du segment

Les textes peuvent contenir du HTML simple (`<ul><li>`, `<b>`, `<p>`). Langue : français, tutoiement, phrases courtes.

```json
{
  "personnage": {"nom": "…", "polygones": [[[x,y], …]]},
  "a_omettre": [[[x,y], …]],
  "separations": [{"nom": "nuque", "points": [[x,y], [x,y], …]}],
  "cadre": {"x0": 0, "y0": 0, "x1": 0, "y1": 0, "largeur_cm": 0, "hauteur_cm": 0, "feuille": "A4 paysage | A4 portrait"},
  "preparation": "<ul>…</ul>",

  "masses": [{"nom": "tête et cheveux", "polygone": [[x,y], …]}],
  "axes": [{"nom": "ligne d'action", "points": [[x,y], …]}],
  "texte_masses": "<ul>…</ul>",

  "reperes": [{"id": "A", "nom": "pointe du nez", "x": 0, "y": 0}],

  "tete":  {"cercles": [{"cx":0,"cy":0,"r":0}], "ellipses": [{"cx":0,"cy":0,"rx":0,"ry":0,"angle":0}],
            "lignes": [{"nom":"ligne des yeux","points":[[x,y], …]}], "texte": "<ul>…</ul>"},
  "corps": {"lignes": […], "ellipses": […], "cylindres": [{"nom":"avant-bras","a":[x,y],"b":[x,y],"demi_largeur":0,"demi_largeur_fin":0}],
            "boites": [{"nom":"main","points":[[x,y], …]}], "texte": "<ul>…</ul>"},

  "controles": {
    "c1": {"titre": "Contrôle n° 1", "mesures": [{"texte": "…", "lignes": [[x,y],[x,y], …]}]},
    "c2": {…}, "c3": {…}
  },

  "parties": [
    {"id": "oeil", "titre": "L'œil et le sourcil", "groupe": "tete", "polygones": [[[x,y], …]],
     "garder_petits_traits": true, "outil": "HB, léger", "texte": "<ul>…</ul>", "pourquoi": "…"}
  ],
  "elements": [
    {"id": "t1", "type": "texte", "titre": "Le texte de la bulle", "polygones": [[[x,y], …]]},
    {"id": "b1", "type": "bulle", "titre": "La bulle du haut", "polygones": [[[x,y], …]],
     "outil": "HB, léger", "texte": "<ul>…</ul>", "pourquoi": "…"},
    {"id": "p2", "type": "personnage", "titre": "Le second personnage", "polygones": [[[x,y], …]],
     "parties": [{"id": "p2t", "titre": "Sa tête", "polygones": [[[x,y], …]],
                  "outil": "HB, léger", "texte": "<ul>…</ul>", "pourquoi": "…"},
                 {"id": "p2c", "titre": "Son corps", "polygones": [[[x,y], …]]}]}
  ],
  "sequence_croquis": ["oeil", "nez", "controle:c3", "…", "b1", "t1", "p2t", "p2c"],
  "pourquoi": {"masses": "…", "reperes": "…", "tete": "…", "corps": "…", "c1": "…", "c2": "…"}
}
```

Règles du moteur (à connaître, pas à coder) :
- **Personnage** : seule l'encre à l'intérieur de `personnage.polygones` et hors de `a_omettre` est dessinée. Le reste de la case est montré estompé.
- **Lignes de séparation** (`separations`, facultatif ; absent = aucune ligne) : chaque ligne est une polyligne ouverte d'au moins deux points, en pixels de `case.jpg` comme le reste de l'analyse. Elle sert à couper un aplat noir d'un seul tenant qui s'étend sur deux parties (des cheveux qui touchent le col, par exemple). Le moteur la trace sur 1 px de large : l'aplat est coupé en morceaux, l'encre sous la ligne va au morceau voisin le plus proche (au plus grand à égalité), puis chaque morceau est dessiné avec la partie qui en contient la plus grande part, quelle que soit sa taille. Une ligne qui traverse l'aplat sans le couper en deux le laisse entier : fais-la aller d'un bord de l'aplat à l'autre. Une ligne de moins de deux points fait refuser l'analyse. Pour séparer, n'utilise plus de petits polygones dans `a_omettre` : cette ancienne façon retire en silence leur encre du personnage, qui n'est alors dessinée dans aucune étape. Exemple :

  ```json
  {"separations": [{"nom": "nuque", "points": [[612, 188], [640, 201], [655, 230]]}]}
  ```
- **Éléments de la case** (`elements`, facultatif ; absent = le personnage seul) : tout ce que la case contient d'autre que le personnage principal, pour que chaque pixel d'encre du cadre soit dessiné. `type` parmi `personnage`, `bulle`, `texte`, `onomatopee`, `decor`, `trame` et `effet`. `id`, `type`, `titre` et `polygones` sont obligatoires ; `outil`, `texte` et `pourquoi` sont facultatifs, comme pour une partie : ce sont les consignes de l'étape de l'élément.
  - **Ordre** : chaque `id` d'élément entre dans `sequence_croquis`, comme une partie ; sa place y fixe celle de son étape. Le moteur n'impose aucun ordre par type : une bulle qui cache un visage se place avant lui. Un élément qui manque à `sequence_croquis` fait refuser l'analyse.
  - **Étapes** : l'étape de croquis d'un élément porte son titre et montre toute son encre, petits traits compris ; ses petits traits sont repassés ensuite dans « Les hachures ». Les étapes 00 à 07 ne portent que sur le personnage principal.
  - **Parties d'un élément** (`parties`, facultatif ; absent = une seule étape de croquis pour l'élément) : un élément trop gros pour un geste de quelques minutes (un second personnage, un décor chargé, un texte de plusieurs lignes) se découpe comme le personnage principal. `parties` est une liste de `{"id", "titre", "polygones"}`, avec `outil`, `texte` et `pourquoi` facultatifs. Le moteur donne alors une étape de croquis par partie, à la place de son `id` dans `sequence_croquis` : ce sont les `id` des parties qui entrent dans la séquence, pas celui de l'élément. Une partie absente de `sequence_croquis`, l'élément lui-même dans `sequence_croquis`, ou une partie sans `id`, `titre` ou `polygones` fait refuser l'analyse. L'encre de l'élément va à ses parties par la règle des parties du personnage : la première partie dont un polygone contient le pixel, sinon la plus proche. Ses aplats restent à l'élément, pour sa finition.
  - **Finition** : après « Les aplats : le corps », chaque élément a son étape « Repasser et noircir : <titre> » (le titre de l'élément, même s'il a des parties) : son trait repassé, puis ses aplats remplis. Les finitions suivent l'ordre de la séquence (la place de la première étape de croquis de chaque élément). Un élément qui n'a ni trait ni aplat hors de ses petits traits (une trame de points, par exemple) n'a pas de finition. Jusqu'à sa finition, un élément reste au croquis sur la feuille.
  - **Consigne par défaut** : un élément, ou une partie d'élément, qui ne donne ni `outil` ni `texte` affiche ceux de son type ; une partie prend le type de son élément. Un `outil` ou un `texte` déclaré remplace seulement le champ qu'il donne. Outils par défaut (le texte par défaut est une consigne générale du type : écris le tien dès que la case demande mieux) :

    | Type | Outil par défaut |
    |---|---|
    | `personnage` | HB, léger |
    | `bulle` | HB, léger |
    | `texte` | HB, léger |
    | `onomatopee` | HB, léger |
    | `decor` | HB, léger |
    | `trame` | HB, mine couchée |
    | `effet` | HB puis B |
  - **Chevauchement** : un pixel d'encre contenu dans plusieurs zones va d'abord au personnage principal, puis au premier élément de la liste `elements` dont un polygone le contient. Déclare donc un texte avant sa bulle.
  - **Zones grossières** : un polygone entoure l'élément de loin, en quelques points ; jamais un masque au pixel près du trait. Avec `elements`, l'analyse ne contient que des nombres, des chaînes et des listes de points : un champ hors du format, ou une chaîne qui commence par `data:` (une image, un masque encodé), fait refuser l'analyse.
  - **Décompte** : avec `elements`, `a_omettre` ne retire plus rien du contrôle : toute l'encre du cadre doit être dessinée, et une zone oubliée fait échouer le contrôle automatique.

  Exemple :

  ```json
  {"elements": [
     {"id": "t1", "type": "texte", "titre": "Le texte de la bulle", "polygones": [[[130, 20], [170, 20], [170, 40], [130, 40]]]},
     {"id": "b1", "type": "bulle", "titre": "La bulle du haut", "polygones": [[[115, 5], [185, 5], [185, 55], [115, 55]]],
      "outil": "HB, léger"}
   ],
   "sequence_croquis": ["b1", "t1"]}
  ```

  Exemple d'un élément à parties (un texte de deux lignes, une partie par ligne) :

  ```json
  {"elements": [
     {"id": "t1", "type": "texte", "titre": "Le texte de la bulle", "polygones": [[[130, 20], [170, 20], [170, 60], [130, 60]]],
      "parties": [{"id": "t1a", "titre": "La première ligne du texte", "polygones": [[[130, 20], [170, 20], [170, 38], [130, 38]]]},
                  {"id": "t1b", "titre": "La seconde ligne du texte", "polygones": [[[130, 42], [170, 42], [170, 60], [130, 60]]]}]},
     {"id": "b1", "type": "bulle", "titre": "La bulle du haut", "polygones": [[[115, 5], [185, 5], [185, 75], [115, 75]]]}
   ],
   "sequence_croquis": ["b1", "t1a", "t1b"]}
  ```
- **Cadre** : rectangle de la case qui sera reproduit sur la feuille. Son rapport largeur/hauteur doit être le même que `largeur_cm / hauteur_cm` (à 1 % près) ; il doit tenir sur un A4 avec des marges (au plus 27,5 × 18 cm en paysage, 18 × 27,5 cm en portrait).
- **Contrôles** : `lignes` est une liste de points pris deux par deux ; chaque paire est tracée en pointillés bleus.
- **Parties** : chaque pixel d'encre du personnage appartient à la première partie dont un polygone le contient (ordre de la liste). Un pixel hors de tout polygone va à la partie la plus proche. Les petits traits (hachures) d'une partie ne sont gardés dans son étape que si `garder_petits_traits` vaut `true` ; sinon ils vont à l'étape « hachures ». Le contour d'un aplat noir (ou de chaque morceau, s'il est coupé par des lignes de séparation) est dessiné avec la partie qui contient la plus grande part de cet aplat.
- **Ordre des étapes produit** : 00 préparation · 01 cadre et tiers · 02 masses et axes · 03 repères · 04 contrôle c1 · 05 tête en volume · 06 corps en volume · 07 contrôle c2 · puis `sequence_croquis` (une étape par partie ou par contrôle) · repasser la tête (parties du groupe `tete`) · repasser le corps · aplats de la tête · aplats du corps · « Repasser et noircir : <titre> » pour chaque élément, dans l'ordre de la séquence · hachures · gommer et contrôle final.
