// Page livrée : compose les étapes de la case sur l'appareil, avec le moteur Python dans Pyodide
// (REQ-50, ADR-0009). La case et l'analyse arrivent par l'adresse : ?case=…&analyse=….
import { loadPyodide } from "/pyodide/pyodide.mjs";

const ROUE = "/roue/pas_a_pas-0.0.0-py3-none-any.whl";

// Le moteur s'importe à plat (`from moteur import …`), comme dans un dossier d'analyse.
const COMPOSER = `
import io, json, os, sys
import numpy as np
from PIL import Image
import pas_a_pas
racine = os.path.dirname(pas_a_pas.__file__)
sys.path[:0] = [os.path.join(racine, "moteur"), racine]
from analyse import AnalyseInvalide
from composer import composer_pas_a_pas

def png(image):
    tampon = io.BytesIO()
    image.save(tampon, format="PNG")
    return tampon.getvalue()

def composer(case, analyse):
    tableau = np.asarray(Image.open(io.BytesIO(case.to_bytes())).convert("RGB"))
    try:
        pas_a_pas = composer_pas_a_pas(tableau, json.loads(analyse))
    except AnalyseInvalide as erreur:
        return {"refus": str(erreur)}
    return {"etapes": [
        {"numero": e.numero, "titre": e.titre, "png": None if e.image is None else png(e.image)}
        for e in pas_a_pas.etapes
    ]}

composer
`;

async function lire(adresse) {
  const reponse = await fetch(adresse);
  if (!reponse.ok) throw new Error(`${adresse} : ${reponse.status}`);
  return reponse;
}

function afficher(etapes) {
  const conteneur = document.getElementById("etapes");
  for (const { numero, titre, png } of etapes) {
    const section = document.createElement("section");
    section.className = "etape";
    section.dataset.numero = numero;
    const h2 = document.createElement("h2");
    h2.textContent = titre;
    section.append(h2);
    if (png) {
      const image = document.createElement("img");
      image.src = URL.createObjectURL(new Blob([png], { type: "image/png" }));
      image.alt = `Étape ${numero} : ${titre}`;
      section.append(image);
    }
    conteneur.append(section);
  }
}

async function principal() {
  const parametres = new URLSearchParams(location.search);
  const [pyodide, case_, analyse] = await Promise.all([
    loadPyodide({ indexURL: "/pyodide/" }),
    lire(parametres.get("case")).then((r) => r.arrayBuffer()),
    lire(parametres.get("analyse")).then((r) => r.text()),
  ]);
  await pyodide.loadPackage(["numpy", "scipy", "pillow", "opencv-python", ROUE]);
  const composer = pyodide.runPython(COMPOSER);

  const resultat = composer(new Uint8Array(case_), analyse).toJs({
    dict_converter: Object.fromEntries,
  });
  document.getElementById("etat").hidden = true;
  if (resultat.refus) {
    const refus = document.getElementById("refus");
    refus.textContent = `Analyse refusée : ${resultat.refus}`;
    refus.hidden = false;
    return;
  }
  afficher(resultat.etapes);
  // performance.now() compte depuis l'ouverture de la page (REQ-52).
  const secondes = (performance.now() / 1000).toFixed(1).replace(".", ",");
  const temps = document.getElementById("temps");
  temps.textContent = `Dernière étape composée ${secondes} s après l'ouverture de la page`;
  temps.hidden = false;
}

principal().catch((erreur) => {
  document.getElementById("etat").hidden = true;
  const refus = document.getElementById("refus");
  refus.textContent = `La composition a échoué : ${erreur.message}`;
  refus.hidden = false;
});
