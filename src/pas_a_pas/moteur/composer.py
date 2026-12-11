"""Compose le pas-à-pas d'une case : ses étapes (titre, consignes, image) et l'encre non dessinée.

Cœur pur, tiré de construire.py : il reçoit la case en tableau et l'analyse décodée du JSON, et ne
lit ni n'écrit de fichier, pour tourner tel quel dans Pyodide (technical.md §2.1, ADR-0009).
construire.py en est l'enveloppe, qui lit les fichiers et écrit les images et la page.
Comme les outils, il s'importe à plat depuis le dossier d'analyse (`from moteur import …`).
"""

import html
import math
import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import Any

import cv2
import numpy as np
import numpy.typing as npt
from couches import calculer_couches, noirceur  # type: ignore[import-not-found]
from moteur import Moteur, font  # type: ignore[import-not-found]
from PIL import Image, ImageDraw

RED = (225, 40, 25)
BLUE = (20, 110, 230)
HB = (95, 95, 95)
BLACK = (0, 0, 0)

Couleur = tuple[int, int, int]

# L'outil et le texte d'une étape de croquis d'élément qui ne les donne pas, par type (REQ-149 ;
# technical.md §4.7 « Consigne par défaut »).
CONSIGNES_PAR_DEFAUT = {
    "personnage": (
        "HB, léger",
        "<ul><li>Le contour d'abord, d'un trait léger, puis les lignes intérieures.</li></ul>",
    ),
    "bulle": (
        "HB, léger",
        "<ul><li>Trace le contour d'un seul geste souple, puis ferme-le.</li>"
        "<li>La pointe va vers celui qui parle.</li></ul>",
    ),
    "texte": (
        "HB, léger",
        "<ul><li>Trace deux lignes guides très légères pour chaque ligne de texte, à la hauteur"
        " des lettres.</li><li>Écris d'abord le squelette de chaque lettre, puis épaissis-la.</li>"
        "</ul>",
    ),
    "onomatopee": (
        "HB, léger",
        "<ul><li>Pose le squelette de chaque lettre d'un trait, puis dessine son épaisseur"
        " autour.</li></ul>",
    ),
    "decor": ("HB, léger", "<ul><li>Les grandes lignes d'abord, les détails ensuite.</li></ul>"),
    "trame": (
        "HB, mine couchée",
        "<ul><li>Ne dessine pas les points un par un : ombre la zone d'un gris léger et régulier,"
        " mine couchée.</li><li>Garde une limite nette avec le blanc.</li></ul>",
    ),
    "effet": (
        "HB puis B",
        "<ul><li>Chaque trait d'un seul geste rapide, du départ vers la pointe, en relâchant la"
        " pression.</li></ul>",
    ),
}


@dataclass(frozen=True)
class Etape:
    """Un écran du pas-à-pas ; `texte` et `pourquoi` sont du HTML, `image` manque à l'étape 00.

    `dessin` : les pixels de la case que l'étape dessine en cours (en rouge), hauteur × largeur.
    """

    numero: str
    titre: str
    outil: str
    texte: str
    pourquoi: str
    groupe: str | None
    image: Image.Image | None
    dessin: npt.NDArray[np.bool_]


@dataclass(frozen=True)
class PasAPas:
    """Les étapes dans l'ordre, et les pixels d'encre du personnage qu'aucune ne dessine."""

    etapes: list[Etape]
    encre_non_dessinee: int


@dataclass(frozen=True)
class _Plan:
    """Ce que dessine une étape : construction faite, en cours, croquis, encre, partie en cours."""

    numero: str
    titre: str
    outil: str
    texte: str
    pourquoi: str
    cd: list[str]
    cn: list[str]
    sk: list[str]
    ik: list[str]
    nw: list[str]
    zk: list[str] | None
    zb: list[float] | None
    erase: bool
    img: bool
    groupe: str | None


def cmtxt(v: float) -> str:
    return f"{v:.1f}".replace(".", ",")


def composer_pas_a_pas(case: npt.NDArray[np.uint8], analyse: dict[str, Any]) -> PasAPas:
    """Le pas-à-pas de `case` (RGB, hauteur × largeur × 3) selon `analyse`.

    Lève `AnalyseInvalide` si l'analyse est refusée.
    """
    A = analyse
    gris = cv2.cvtColor(case, cv2.COLOR_RGB2GRAY)
    couches = calculer_couches(gris)
    E = Moteur(A, couches)
    alpha = noirceur(gris, couches["ink"])[..., None]

    def sub(t: str) -> str:
        if not t:
            return ""
        t = re.sub(
            r"\{P:\s*([\d.]+)\s*,\s*([\d.]+)\s*\}",
            lambda m: "({} ; {})".format(*map(cmtxt, E.cm(float(m[1]), float(m[2])))),
            t,
        )
        t = re.sub(r"\{X:\s*([\d.]+)\s*\}", lambda m: cmtxt(E.cm(float(m[1]), E.y0)[0]), t)
        t = re.sub(r"\{Y:\s*([\d.]+)\s*\}", lambda m: cmtxt(E.cm(E.x0, float(m[1]))[1]), t)
        t = re.sub(
            r"\{D:\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*\}",
            lambda m: cmtxt(
                math.hypot(float(m[3]) - float(m[1]), float(m[4]) - float(m[2])) / E.ppc
            ),
            t,
        )
        return t

    base = Image.fromarray(case)
    FADE_IN = Image.blend(Image.new("RGB", base.size, "white"), base, 0.35)
    FADE_OUT = Image.blend(Image.new("RGB", base.size, "white"), base, 0.10)
    # les aplats se remplissent en entier : on rebouche les fines coupes de découpage à l'intérieur
    # du noir
    _full = E.ap & E.perso
    for k in [k for k in E.M if k.startswith("_aplat_")]:
        E.M[k] = E.M[k] | (
            _full & (cv2.dilate(E.M[k].astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
        )
    MODEL = Image.fromarray(
        np.where(np.array(E.perso)[..., None], np.array(FADE_IN), np.array(FADE_OUT))
    )

    def paint(im: Image.Image, m: Any, col: Couleur) -> Image.Image:
        a = np.array(im)
        a[m] = col
        return Image.fromarray(a)

    def ink_paint(im: Image.Image, m: Any, col: Couleur) -> Image.Image:
        """Peint `m` de la couleur `col` sur blanc, avec la noirceur du modèle (REQ-146)."""
        a = np.array(im)
        a[m] = np.rint(255 - alpha[m] * (255 - np.array(col, np.float64))).astype(np.uint8)
        return Image.fromarray(a)

    def render(
        cons_done: Sequence[str],
        cons_now: Sequence[str],
        sketch: Sequence[str],
        ink: Sequence[str],
        now: Sequence[str],
        erase: bool = False,
    ) -> tuple[Image.Image, Image.Image, Image.Image]:
        model = MODEL.copy()
        paper = Image.new("RGB", base.size, "white")
        dm, dp = ImageDraw.Draw(model), ImageDraw.Draw(paper)
        if not erase:
            for q in cons_done:
                E.dessiner(dm, q, (160, 160, 160), 2, False)
                E.dessiner(dp, q, (205, 205, 205), 2, False)
        for k in sketch:
            paper = ink_paint(paper, E.M[k], HB)
        for k in ink:
            paper = ink_paint(paper, E.M[k], BLACK)
        for k in now:
            paper = ink_paint(paper, E.M[k], RED)
            model = paint(model, E.M[k], RED)
        dm, dp = ImageDraw.Draw(model), ImageDraw.Draw(paper)
        for q in cons_now:
            c = BLUE if q.startswith("controle") else RED
            E.dessiner(dm, q, c, 2)
            E.dessiner(dp, q, c, 2)
        E.dessiner(dp, "cadre", (120, 120, 120) if erase else (205, 205, 205), 1, False)
        zm = MODEL.copy()
        for k in now:
            zm = ink_paint(zm, E.M[k], RED)
        dz = ImageDraw.Draw(zm)
        E.dessiner(dz, "reperes", (240, 130, 0), 1)
        for q in cons_now:
            E.dessiner(dz, q, BLUE if q.startswith("controle") else RED, 1)
        box = (E.x0, E.y0, E.x1, E.y1)
        return model.crop(box), paper.crop(box), zm

    def zoom(
        zm: Image.Image,
        keys: Sequence[str] | None,
        box: Sequence[float] | None = None,
        W: int = 760,
        H: int = 500,
    ) -> Image.Image | None:
        if box is None:
            m = np.zeros_like(E.garde)
            for k in keys or ():
                m |= E.M[k]
            ys, xs = np.where(m)
            if len(xs) == 0:
                return None
            box = [xs.min() - 25, ys.min() - 25, xs.max() + 25, ys.max() + 25]
        x0, y0, x1, y1 = box
        r = W / H
        if (x1 - x0) / (y1 - y0) > r:
            nh = (x1 - x0) / r
            cy = (y0 + y1) / 2
            y0, y1 = cy - nh / 2, cy + nh / 2
        else:
            nw = (y1 - y0) * r
            cx = (x0 + x1) / 2
            x0, x1 = cx - nw / 2, cx + nw / 2
        IW, IH = zm.size
        if x1 > IW:
            x0 -= x1 - IW
            x1 = IW
        if y1 > IH:
            y0 -= y1 - IH
            y1 = IH
        if x0 < 0:
            x1 -= x0
            x0 = 0
        if y0 < 0:
            y1 -= y0
            y0 = 0
        x1 = min(x1, IW)
        y1 = min(y1, IH)
        if (x1 - x0) / (y1 - y0) > r:
            nw = (y1 - y0) * r
            cx = (x0 + x1) / 2
            x0, x1 = cx - nw / 2, cx + nw / 2
        else:
            nh = (x1 - x0) / r
            cy = (y0 + y1) / 2
            y0, y1 = cy - nh / 2, cy + nh / 2
        z = zm.crop((int(x0), int(y0), int(x1), int(y1))).resize((W, H), Image.Resampling.LANCZOS)
        d = ImageDraw.Draw(z)
        s = W / (x1 - x0)
        f = font(13)
        for c in range(math.ceil((x0 - E.x0) / E.ppc), math.floor((x1 - E.x0) / E.ppc) + 1):
            X = (E.x0 + c * E.ppc - x0) * s
            d.line([(X, 0), (X, H)], fill=(60, 150, 60))
            d.text((X + 3, 3), str(c), fill=(30, 120, 30), font=f)
        for c in range(math.ceil((y0 - E.y0) / E.ppc), math.floor((y1 - E.y0) / E.ppc) + 1):
            Y = (E.y0 + c * E.ppc - y0) * s
            d.line([(0, Y), (W, Y)], fill=(60, 150, 60))
            d.text((3, Y + 2), str(c), fill=(30, 120, 30), font=f)
        return z

    def compose(model: Image.Image, paper: Image.Image, z: Image.Image | None) -> Image.Image:
        w = 760
        h = int(model.size[1] * w / model.size[0])
        rows = h + 60 + ((500 + 50) if z else 0)
        cv = Image.new("RGB", (2 * w + 60, rows), (245, 243, 238))
        d = ImageDraw.Draw(cv)
        f = font(20)
        for j, (t, im) in enumerate([("Sur le modèle", model), ("Sur ta feuille", paper)]):
            x = 20 + j * (w + 20)
            d.text((x, 14), t, fill=(60, 60, 60), font=f)
            cv.paste(im.resize((w, h), Image.Resampling.LANCZOS), (x, 45))
            d.rectangle([x, 45, x + w, 45 + h], outline=(120, 120, 120))
        if z:
            y = 45 + h + 40
            d.text(
                (20, y - 28), "Zoom · grille de 1 cm, repères en orange", fill=(60, 60, 60), font=f
            )
            cv.paste(z, (20, y))
            d.rectangle([20, y, 20 + 760, y + 500], outline=(120, 120, 120))
        return cv

    PW = A.get("pourquoi", {})
    P = {p["id"]: p for p in A["parties"]}
    # Les étapes de croquis des éléments : l'élément, ou chacune de ses parties (REQ-147).
    EL = {p["id"]: p for e in A.get("elements", []) for p in e.get("parties") or [e]}
    # La consigne par défaut de chaque étape d'élément : celle du type de l'élément (REQ-149).
    DEFAUT = {
        p["id"]: CONSIGNES_PAR_DEFAUT[e["type"]]
        for e in A.get("elements", [])
        for p in e.get("parties") or [e]
    }

    def croquis(k: str) -> list[str]:
        """Les masques du croquis de `k` : un élément y montre aussi ses petits traits."""
        return [k, "_petits_" + k] if k in EL else [k]

    S: list[_Plan] = []

    def st(
        sid: str,
        title: str,
        tool: str,
        body: str,
        why: str,
        cd: Iterable[str] = (),
        cn: Iterable[str] = (),
        sk: Iterable[str] = (),
        ik: Iterable[str] = (),
        nw: Iterable[str] = (),
        zk: list[str] | None = None,
        zb: list[float] | None = None,
        erase: bool = False,
        img: bool = True,
        group: str | None = None,
    ) -> None:
        S.append(
            _Plan(
                sid,
                title,
                tool,
                sub(body),
                sub(why),
                list(cd),
                list(cn),
                list(sk),
                list(ik),
                list(nw),
                zk,
                zb,
                erase,
                img,
                group,
            )
        )

    c = A["cadre"]

    def checks(k: str) -> str:
        return (
            "<ol>"
            + "".join(f"<li>{m['texte']}</li>" for m in A["controles"][k]["mesures"])
            + "</ol><p class='warn'>Si une mesure ne tombe pas juste, <b>corrige maintenant</b>,"
            " tant que tout est encore léger.</p>"
        )

    headbox = None
    if A.get("tete", {}).get("cercles"):
        cc = A["tete"]["cercles"][0]
        headbox = [
            cc["cx"] - 2.2 * cc["r"],
            cc["cy"] - 2 * cc["r"],
            cc["cx"] + 2.2 * cc["r"],
            cc["cy"] + 2.2 * cc["r"],
        ]
    rows = "".join(
        f"<tr><td><b>{r['id']}</b></td><td>{html.escape(r['nom'])}</td>"
        f"<td>{cmtxt(E.cm(r['x'], r['y'])[0])}</td><td>{cmtxt(E.cm(r['x'], r['y'])[1])}</td></tr>"
        for r in A["reperes"]
    )
    st(
        "00",
        "Préparer et cadrer",
        "—",
        A.get("preparation", ""),
        "Choisir ce qu'on dessine avant de commencer.",
        img=False,
        group="La construction",
    )
    st(
        "01",
        "Le cadre et les tiers",
        "2H, à la règle, très léger",
        f"<ul><li>Trace un cadre de <b>{cmtxt(c['largeur_cm'])} × {cmtxt(c['hauteur_cm'])} cm</b>"
        f" sur ta feuille ({html.escape(c.get('feuille', ''))}), centré. Il a exactement les"
        " proportions de la partie de la case que tu dessines.</li><li>Divise-le en tiers :"
        f" verticales à {cmtxt(c['largeur_cm'] / 3)} et {cmtxt(2 * c['largeur_cm'] / 3)} cm,"
        f" horizontales à {cmtxt(c['hauteur_cm'] / 3)} et {cmtxt(2 * c['hauteur_cm'] / 3)} cm."
        "</li><li>Toutes les mesures partent du <b>coin haut-gauche du cadre</b> : x vers la"
        " droite, y vers le bas.</li></ul>",
        "Des rapports simples, et le même découpage sur le modèle et sur la feuille.",
        cn=["cadre"],
    )
    st(
        "02",
        "Les grandes masses et les axes",
        "2H, traits longs, aucun détail",
        A.get("texte_masses", ""),
        PW.get("masses", "Du global au local."),
        cd=["cadre"],
        cn=["masses"],
    )
    st(
        "03",
        "Les repères clés",
        "2H : un petit point et sa lettre",
        "<p>Place chaque point à la règle depuis le coin haut-gauche du cadre :</p>"
        "<table class='pts'><tr><th></th><th>Repère</th><th>x (cm)</th><th>y (cm)</th></tr>"
        + rows
        + "</table>",
        PW.get("reperes", "La structure avant les contours."),
        cd=["cadre", "masses"],
        cn=["reperes"],
    )
    CT = A.get("controles", {})
    if "c1" in CT:
        st(
            "04",
            "✔ " + A["controles"]["c1"]["titre"],
            "œil + règle",
            checks("c1"),
            PW.get("c1", "Vérifier avant de continuer."),
            cd=["cadre", "masses", "reperes"],
            cn=["controle:c1"],
        )
    st(
        "05",
        "La tête en volume",
        "2H",
        A["tete"].get("texte", ""),
        PW.get("tete", "Une couche 3D légère pour comprendre l'orientation de la tête."),
        cd=["cadre", "masses", "reperes"],
        cn=["tete"],
        zb=headbox,
    )
    st(
        "06",
        "Le corps en volume",
        "2H",
        A["corps"].get("texte", ""),
        PW.get("corps", "Des volumes là où ils expliquent la forme."),
        cd=["cadre", "masses", "reperes", "tete"],
        cn=["corps"],
    )
    if "c2" in CT:
        st(
            "07",
            "✔ " + A["controles"]["c2"]["titre"],
            "œil + règle",
            checks("c2"),
            PW.get("c2", "Vérifier avant les traits."),
            cd=["cadre", "masses", "reperes", "tete", "corps"],
            cn=["controle:c2"],
        )
    CD = ["cadre", "reperes", "tete", "corps"]
    done: list[str] = []
    n = 8
    first = True
    for item in A["sequence_croquis"]:
        sid = f"{n:02d}"
        if item.startswith("controle:"):
            k = item.split(":")[1]
            st(
                sid,
                "✔ " + A["controles"][k]["titre"],
                "œil + règle",
                checks(k),
                PW.get(k, "Vérifier avant d'aller plus loin."),
                cd=CD,
                cn=[item],
                sk=list(done),
            )
        else:
            p = P[item] if item in P else EL[item]
            outil, texte = DEFAUT.get(item, ("HB, léger", ""))
            st(
                sid,
                p["titre"],
                p.get("outil", outil),
                p.get("texte", texte),
                p.get("pourquoi", ""),
                cd=CD,
                sk=[m for k in done for m in croquis(k)],
                nw=croquis(item),
                zk=croquis(item),
                group="Le croquis, partie par partie" if first else None,
            )
            done.append(item)
            first = False
        n += 1
    reste = [k for k in done if k in EL]
    croquis_reste = [m for k in reste for m in croquis(k)]
    head = [k for k in done if k in P and P[k].get("groupe") == "tete"]
    body = [k for k in done if k in P and k not in head]
    apk = [k for k in E.M if k.startswith("_aplat_")]
    ap_head = [k for k in apk if k[7:] in P and P[k[7:]].get("groupe") == "tete"]
    ap_body = [k for k in apk if k[7:] in P and k not in ap_head]
    perso = head + body
    # Les éléments dans l'ordre de la séquence : celui de leur première étape de croquis (REQ-148).
    elements = sorted(
        A.get("elements", []),
        key=lambda e: min(done.index(p["id"]) for p in e.get("parties") or [e]),
    )

    def nxt() -> str:
        nonlocal n
        s = f"{n:02d}"
        n += 1
        return s

    st(
        nxt(),
        "Repasser le trait : la tête",
        "B à 2B",
        "<ul><li>Tapote la construction à la mie de pain : il n'en reste qu'un fantôme.</li>"
        "<li>Repasse chaque trait <b>une seule fois</b>, d'un trait décidé : contours extérieurs"
        " plus appuyés (2B), lignes intérieures plus fines (B). Pour les mèches, appuie à la base"
        " et relâche vers la pointe.</li></ul>",
        "L'équivalent au crayon de l'encrage.",
        cd=["cadre"],
        sk=body + croquis_reste,
        nw=head,
        group="Le trait final, les noirs et les finitions",
    )
    st(
        nxt(),
        "Repasser le trait : le corps",
        "B à 2B",
        "<ul><li>Même règle : un seul passage, plus appuyé sur les contours extérieurs, plus fin à"
        " l'intérieur.</li></ul>",
        "Même principe.",
        cd=["cadre"],
        sk=croquis_reste,
        ik=head,
        nw=body,
    )
    if ap_head:
        st(
            nxt(),
            "Les aplats : la tête",
            "4B à 6B",
            "<ul><li>Repasse le bord de chaque zone noire avec une pointe bien taillée, puis"
            " remplis par couches croisées légères.</li></ul>",
            "Les aplats viennent après le trait dans la chaîne du manga.",
            cd=["cadre"],
            sk=croquis_reste,
            ik=perso,
            nw=ap_head,
        )
    if ap_body:
        st(
            nxt(),
            "Les aplats : le corps",
            "4B à 6B",
            "<ul><li>Même méthode, en commençant par la plus grande zone. Garde une feuille de"
            " brouillon sous ta main.</li></ul>",
            "Du plus grand au plus petit.",
            cd=["cadre"],
            sk=croquis_reste,
            ik=perso + ap_head,
            nw=ap_body,
        )
    # La finition de chaque élément : son trait repassé, puis ses aplats (REQ-148) ; aucune pour
    # un élément fait seulement de hachures. Ses hachures restent au croquis jusqu'aux hachures.
    fini = perso + ap_head + ap_body
    for i, e in enumerate(elements):
        trait = [p["id"] for p in e.get("parties") or [e]]
        aplat = [k for k in ["_aplat_" + e["id"]] if k in E.M]
        if not any(E.M[k].any() for k in trait + aplat):
            continue
        a_venir = [p["id"] for f in elements[i + 1 :] for p in f.get("parties") or [f]]
        st(
            nxt(),
            "Repasser et noircir : " + e["titre"],
            "B à 2B" + (", puis 4B à 6B" if aplat else ""),
            "<ul><li>Repasse son trait <b>une seule fois</b>, d'un trait décidé.</li>"
            + (
                "<li>Puis remplis ses zones noires : le bord avec une pointe bien taillée, puis"
                " des couches croisées légères.</li>"
                if aplat
                else ""
            )
            + "</ul>",
            "Un élément à la fois : chaque finition se fait d'une traite.",
            cd=["cadre"],
            sk=[m for k in a_venir for m in croquis(k)]
            + ["_petits_" + k for k in reste if k not in a_venir],
            ik=fini,
            nw=trait + aplat,
        )
        fini = fini + trait + aplat
    if E.M["_hachures"].sum() > 0:
        st(
            nxt(),
            "Les hachures",
            "HB ou B, très bien taillé",
            "<ul><li>Des petits traits parallèles qui suivent la forme ; même direction dans une"
            " même zone.</li></ul>",
            "Les hachures au crayon remplacent les trames.",
            cd=["cadre"],
            ik=done + apk,
            nw=["_hachures"],
        )
    st(
        nxt(),
        "Gommer et contrôle final",
        "gomme plastique taillée",
        "<ul><li>Gomme les repères et la construction encore visibles, puis retouche les traits"
        " affaiblis.</li><li>Compare ta feuille au modèle affiché à la même taille : la"
        " silhouette d'abord, puis la tête.</li></ul>",
        "La vérification finale par comparaison.",
        ik=done + apk + ["_hachures"],
        erase=True,
    )
    etapes = []
    for s in S:
        image = None
        if s.img:
            m, p_, zm = render(s.cd, s.cn, s.sk, s.ik, s.nw, s.erase)
            if s.erase:
                m = base.crop((E.x0, E.y0, E.x1, E.y1))
            z = zoom(zm, s.zk, s.zb) if (s.zk or s.zb) else None
            image = compose(m, p_, z)
        dessin = np.zeros_like(E.ink)
        for k in s.nw:
            dessin |= E.M[k]
        etapes.append(
            Etape(s.numero, s.titre, s.outil, s.texte, s.pourquoi, s.groupe, image, dessin)
        )
    encre = E.encre_non_dessinee({k for s in S for k in s.sk + s.ik + s.nw})
    return PasAPas(etapes, int(encre))
