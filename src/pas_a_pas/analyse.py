"""Lire et valider une analyse : cadre, échelle (px → cm), repères, lignes de séparation, éléments.

La règle d'échelle n'existe qu'ici (technical.md §2). Ce module n'importe rien du paquet : il est
copié tel quel à côté du moteur dans un dossier d'analyse, où le moteur l'importe à plat.
"""

import re
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from html.parser import HTMLParser
from typing import Any


class AnalyseInvalide(ValueError):
    """Analyse refusée ; le message, en français, dit quoi corriger."""


@dataclass(frozen=True)
class Cadre:
    """Rectangle de la case reproduit sur la feuille, en pixels de la case, avec sa taille en cm."""

    x0: float
    y0: float
    x1: float
    y1: float
    largeur_cm: float
    hauteur_cm: float


def echelle(cadre: Cadre) -> float:
    """Pixels de la case par cm de feuille : moyenne des échelles en largeur et en hauteur."""
    return ((cadre.x1 - cadre.x0) / cadre.largeur_cm + (cadre.y1 - cadre.y0) / cadre.hauteur_cm) / 2


@dataclass(frozen=True)
class Separation:
    """Ligne de séparation : polyligne ouverte, en pixels de la case, qui coupe un aplat."""

    nom: str
    points: tuple[tuple[float, float], ...]


@dataclass(frozen=True)
class Repere:
    """Point de la pose, en pixels de la case, avec un identifiant et un nom."""

    id: str
    nom: str
    x: float
    y: float


Polygone = tuple[tuple[float, float], ...]


@dataclass(frozen=True)
class Partie:
    """Partie d'un élément : un geste de son croquis, avec son étape (REQ-147)."""

    id: str
    titre: str
    polygones: tuple[Polygone, ...]
    outil: str | None = None
    texte: str | None = None
    pourquoi: str | None = None


@dataclass(frozen=True)
class Element:
    """Partie de la case à dessiner en plus du personnage principal (technical.md §4.7)."""

    id: str
    type: str
    titre: str
    polygones: tuple[Polygone, ...]
    outil: str | None = None
    texte: str | None = None
    pourquoi: str | None = None
    parties: tuple[Partie, ...] = ()


@dataclass(frozen=True)
class Analyse:
    """Ce que le moteur et le script de stabilité lisent d'une analyse, au-delà du JSON brut."""

    cadre: Cadre
    reperes: tuple[Repere, ...]
    separations: tuple[Separation, ...]
    elements: tuple[Element, ...]
    sequence_croquis: tuple[str, ...]


_LIGNE = {"nom": None, "points": None}
_ELLIPSE = {"cx": None, "cy": None, "rx": None, "ry": None, "angle": None}
_CONTROLE = {"titre": None, "mesures": [{"texte": None, "lignes": None}]}
_CONSIGNES = {"outil": None, "texte": None, "pourquoi": None}

# Les champs du format d'analyse (`SCHEMA.md`, technical.md §4.7) : un dictionnaire décrit un
# objet, une liste d'un seul schéma une liste de tels objets, `None` une valeur sans champs lus.
_FORMAT: dict[str, Any] = {
    "personnage": {"nom": None, "polygones": None},
    "a_omettre": None,
    "separations": [_LIGNE],
    "cadre": dict.fromkeys(("x0", "y0", "x1", "y1", "largeur_cm", "hauteur_cm", "feuille")),
    "preparation": None,
    "masses": [{"nom": None, "polygone": None}],
    "axes": [_LIGNE],
    "texte_masses": None,
    "reperes": [dict.fromkeys(("id", "nom", "x", "y"))],
    "tete": {
        "cercles": [dict.fromkeys(("cx", "cy", "r"))],
        "ellipses": [_ELLIPSE],
        "lignes": [_LIGNE],
        "texte": None,
    },
    "corps": {
        "lignes": [_LIGNE],
        "ellipses": [_ELLIPSE],
        "cylindres": [dict.fromkeys(("nom", "a", "b", "demi_largeur", "demi_largeur_fin"))],
        "boites": [_LIGNE],
        "texte": None,
    },
    "parties": [
        {
            **dict.fromkeys(("id", "titre", "groupe", "polygones", "garder_petits_traits")),
            **_CONSIGNES,
        }
    ],
    "sequence_croquis": None,
    "elements": [
        {
            **dict.fromkeys(("id", "type", "titre", "polygones")),
            **_CONSIGNES,
            "parties": [{**dict.fromkeys(("id", "titre", "polygones")), **_CONSIGNES}],
        }
    ],
}


def _champs_inconnus(valeur: Any, schema: Any, chemin: str) -> Iterator[str]:
    """Le chemin de chaque champ de `valeur` que `schema` ne prévoit pas ; là où le schéma n'attend
    pas d'objet (une valeur `None`, une liste), tous les champs d'un objet sont inconnus."""
    if isinstance(valeur, Mapping):
        for cle, sous_valeur in valeur.items():
            sous_chemin = f"{chemin}.{cle}" if chemin else str(cle)
            if not isinstance(schema, dict) or cle not in schema:
                yield sous_chemin
            else:
                yield from _champs_inconnus(sous_valeur, schema[cle], sous_chemin)
    elif isinstance(valeur, list):
        schema_des_items = schema[0] if isinstance(schema, list) else None
        for i, sous_valeur in enumerate(valeur):
            yield from _champs_inconnus(sous_valeur, schema_des_items, f"{chemin}[{i}]")


def _chaines(valeur: Any, chemin: str) -> Iterator[tuple[str, str]]:
    """Chaque chaîne de `valeur`, à toute profondeur, avec son chemin."""
    if isinstance(valeur, str):
        yield chemin, valeur
    elif isinstance(valeur, Mapping):
        for cle, sous_valeur in valeur.items():
            yield from _chaines(sous_valeur, f"{chemin}.{cle}" if chemin else str(cle))
    elif isinstance(valeur, list):
        for i, sous_valeur in enumerate(valeur):
            yield from _chaines(sous_valeur, f"{chemin}[{i}]")


def _refuser_masques(donnees: Mapping[str, Any]) -> None:
    """REQ-64 : une analyse qui déclare des éléments n'a que les champs du format, et aucune chaîne
    `data:` ; c'est ainsi qu'un masque au pixel ou une image est refusé."""
    controles = donnees.get("controles", {})
    ids_controles = tuple(controles) if isinstance(controles, Mapping) else ()
    schema = {
        **_FORMAT,
        "controles": dict.fromkeys(ids_controles, _CONTROLE),
        "pourquoi": dict.fromkeys(("masses", "reperes", "tete", "corps", *ids_controles)),
    }
    for chemin in _champs_inconnus(donnees, schema, ""):
        raise AnalyseInvalide(
            f"Le champ « {chemin} » n'existe pas dans le format d'analyse : retire-le. Les zones "
            "sont des polygones grossiers, jamais un masque au pixel."
        )
    for chemin, chaine in _chaines(donnees, ""):
        if chaine.startswith("data:"):
            raise AnalyseInvalide(
                f"Le champ « {chemin} » commence par « data: » : une analyse ne contient ni image "
                "ni fichier encodé, seulement des nombres, du texte et des points."
            )


BALISES_PERMISES = ("p", "ul", "li", "b")


class _LecteurDeBalises(HTMLParser):
    """Relève chaque balise d'un texte, et ses attributs, comme le navigateur les lirait."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.balises: list[tuple[str, list[str]]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.balises.append((tag, [nom for nom, _ in attrs]))

    def handle_endtag(self, tag: str) -> None:
        self.balises.append((tag, []))


def _refuser_balises(chemin: str, chaine: str) -> None:
    """REQ-144 : une chaîne de l'analyse ne contient que `p`, `ul`, `li` et `b`, sans attribut."""
    lecteur = _LecteurDeBalises()
    lecteur.feed(chaine)
    # Une balise inachevée reste en attente dans `rawdata` et `close()` la jetterait ; dans la page,
    # le HTML qui la suit la fermerait.
    inachevee = re.match(r"</?([a-zA-Z][^\s/>]*)", lecteur.rawdata)
    if inachevee:
        raise AnalyseInvalide(
            f"Le champ « {chemin} » finit par une balise « {inachevee[1].lower()} » sans « > » : "
            "ferme-la ou retire-la."
        )
    for balise, attributs in lecteur.balises:
        if balise not in BALISES_PERMISES:
            raise AnalyseInvalide(
                f"Le champ « {chemin} » contient la balise « {balise} » : un texte ne contient que "
                f"les balises {', '.join(BALISES_PERMISES)}."
            )
        if attributs:
            raise AnalyseInvalide(
                f"Le champ « {chemin} » donne l'attribut « {attributs[0]} » à la balise "
                f"« {balise} » : une balise de texte ne porte aucun attribut."
            )


def _polygones(polygones: Any) -> tuple[Polygone, ...]:
    return tuple(tuple((x, y) for x, y in polygone) for polygone in polygones)


def _lire_partie(p: Mapping[str, Any], element: str, rang: int) -> Partie:
    """Lit la partie `parties[rang]` de l'élément `element` ; refuse un champ obligatoire absent."""
    for champ in ("id", "titre", "polygones"):
        if champ not in p:
            raise AnalyseInvalide(
                f"La partie parties[{rang}] de l'élément « {element} » n'a pas de champ "
                f"« {champ} »."
            )
    return Partie(
        id=p["id"],
        titre=p["titre"],
        polygones=_polygones(p["polygones"]),
        outil=p.get("outil"),
        texte=p.get("texte"),
        pourquoi=p.get("pourquoi"),
    )


TYPES_D_ELEMENT = ("personnage", "bulle", "texte", "onomatopee", "decor", "trame", "effet")


def _lire_element(e: Mapping[str, Any], rang: int) -> Element:
    """Lit l'élément `elements[rang]` ; refuse un champ obligatoire absent ou un type inconnu."""
    for champ in ("id", "type", "titre", "polygones"):
        if champ not in e:
            raise AnalyseInvalide(f"L'élément elements[{rang}] n'a pas de champ « {champ} ».")
    if e["type"] not in TYPES_D_ELEMENT:
        raise AnalyseInvalide(
            f"L'élément « {e['id']} » a le type « {e['type']} » : choisis parmi "
            f"{', '.join(TYPES_D_ELEMENT)}."
        )
    return Element(
        id=e["id"],
        type=e["type"],
        titre=e["titre"],
        polygones=_polygones(e["polygones"]),
        outil=e.get("outil"),
        texte=e.get("texte"),
        pourquoi=e.get("pourquoi"),
        parties=tuple(_lire_partie(p, e["id"], i) for i, p in enumerate(e.get("parties", []))),
    )


def lire_analyse(donnees: Mapping[str, Any]) -> Analyse:
    """Lit une analyse décodée du JSON ; un champ `reperes`, `separations`, `elements` ou
    `sequence_croquis` absent vaut aucun. Une analyse qui déclare des éléments est refusée si elle
    a un champ hors du format ou une chaîne `data:` (REQ-64) ; toute analyse est refusée si une de
    ses chaînes porte une balise hors du format (REQ-144)."""
    if "elements" in donnees:
        _refuser_masques(donnees)
    for chemin, chaine in _chaines(donnees, ""):
        _refuser_balises(chemin, chaine)
    c = donnees["cadre"]
    cadre = Cadre(
        x0=c["x0"],
        y0=c["y0"],
        x1=c["x1"],
        y1=c["y1"],
        largeur_cm=c["largeur_cm"],
        hauteur_cm=c["hauteur_cm"],
    )
    reperes = tuple(
        Repere(id=r["id"], nom=r["nom"], x=r["x"], y=r["y"]) for r in donnees.get("reperes", [])
    )
    separations = tuple(
        Separation(nom=s["nom"], points=tuple((x, y) for x, y in s["points"]))
        for s in donnees.get("separations", [])
    )
    for separation in separations:
        if len(separation.points) < 2:
            raise AnalyseInvalide(
                f"La ligne de séparation « {separation.nom} » compte "
                f"{len(separation.points)} point(s) : il en faut au moins deux."
            )
    elements = tuple(_lire_element(e, i) for i, e in enumerate(donnees.get("elements", [])))
    sequence_croquis = tuple(donnees.get("sequence_croquis", []))
    for element in elements:
        if element.parties and element.id in sequence_croquis:
            raise AnalyseInvalide(
                f"L'élément « {element.id} » a des parties : retire-le de « sequence_croquis » et "
                "place-y chacune de ses parties."
            )
        if element.id not in sequence_croquis and not element.parties:
            raise AnalyseInvalide(
                f"L'élément « {element.id} » manque à « sequence_croquis » : place-le dans la "
                "séquence, à l'endroit où il se dessine."
            )
        for partie in element.parties:
            if partie.id not in sequence_croquis:
                raise AnalyseInvalide(
                    f"La partie « {partie.id} » de l'élément « {element.id} » manque à "
                    "« sequence_croquis » : place-la dans la séquence, à l'endroit où elle se "
                    "dessine."
                )
    return Analyse(
        cadre=cadre,
        reperes=reperes,
        separations=separations,
        elements=elements,
        sequence_croquis=sequence_croquis,
    )
