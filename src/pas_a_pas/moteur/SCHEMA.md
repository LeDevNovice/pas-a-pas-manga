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
  "sequence_croquis": ["oeil", "nez", "controle:c3", "…"],
  "pourquoi": {"masses": "…", "reperes": "…", "tete": "…", "corps": "…", "c1": "…", "c2": "…"}
}
```

Règles du moteur (à connaître, pas à coder) :
- **Personnage** : seule l'encre à l'intérieur de `personnage.polygones` et hors de `a_omettre` est dessinée. Le reste de la case est montré estompé.
- **Lignes de séparation** (`separations`, facultatif ; absent = aucune ligne) : chaque ligne est une polyligne ouverte d'au moins deux points, en pixels de `case.jpg` comme le reste de l'analyse. Elle sert à couper un aplat noir d'un seul tenant qui s'étend sur deux parties (des cheveux qui touchent le col, par exemple). Le moteur la trace sur 1 px de large : l'aplat est coupé en morceaux, l'encre sous la ligne va au morceau voisin le plus proche (au plus grand à égalité), puis chaque morceau est dessiné avec la partie qui en contient la plus grande part, quelle que soit sa taille. Une ligne qui traverse l'aplat sans le couper en deux le laisse entier : fais-la aller d'un bord de l'aplat à l'autre. Une ligne de moins de deux points fait refuser l'analyse. Pour séparer, n'utilise plus de petits polygones dans `a_omettre` : cette ancienne façon retire en silence leur encre du personnage, qui n'est alors dessinée dans aucune étape. Exemple :

  ```json
  {"separations": [{"nom": "nuque", "points": [[612, 188], [640, 201], [655, 230]]}]}
  ```
- **Cadre** : rectangle de la case qui sera reproduit sur la feuille. Son rapport largeur/hauteur doit être le même que `largeur_cm / hauteur_cm` (à 1 % près) ; il doit tenir sur un A4 avec des marges (au plus 27,5 × 18 cm en paysage, 18 × 27,5 cm en portrait).
- **Contrôles** : `lignes` est une liste de points pris deux par deux ; chaque paire est tracée en pointillés bleus.
- **Parties** : chaque pixel d'encre du personnage appartient à la première partie dont un polygone le contient (ordre de la liste). Un pixel hors de tout polygone va à la partie la plus proche. Les petits traits (hachures) d'une partie ne sont gardés dans son étape que si `garder_petits_traits` vaut `true` ; sinon ils vont à l'étape « hachures ». Le contour d'un aplat noir (ou de chaque morceau, s'il est coupé par des lignes de séparation) est dessiné avec la partie qui contient la plus grande part de cet aplat.
- **Ordre des étapes produit** : 00 préparation · 01 cadre et tiers · 02 masses et axes · 03 repères · 04 contrôle c1 · 05 tête en volume · 06 corps en volume · 07 contrôle c2 · puis `sequence_croquis` (une étape par partie ou par contrôle) · repasser la tête (parties du groupe `tete`) · repasser le corps · aplats · hachures · gommer et contrôle final.
