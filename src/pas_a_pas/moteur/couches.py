"""Calcule les couches de la case (une fois) : encre, aplats noirs, traits, petits traits (hachures).
python3 outils/couches.py  -> couches.npz + couche_*.png"""
import cv2, numpy as np
import numpy.typing as npt
# Encre (REQ-145, technical.md §4.7) : plus sombre que SEUIL_ENCRE, ou plus sombre de plus de
# ECART_FOND niveaux que le fond local du papier (fermeture par un disque de DISQUE_FOND px, qui
# efface les traits plus fins, puis flou gaussien d'écart type FLOU_FOND px).
SEUIL_ENCRE=128
ECART_FOND=40
DISQUE_FOND=31
FLOU_FOND=15
def fond_local(case: npt.NDArray[np.uint8]) -> npt.NDArray[np.uint8]:
    """Le fond local du papier de la case en niveaux de gris."""
    disque=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(DISQUE_FOND,DISQUE_FOND))
    # Fond en niveaux entiers (flou arrondi par OpenCV) : l'écart se compare exactement à ECART_FOND.
    return cv2.GaussianBlur(cv2.morphologyEx(case,cv2.MORPH_CLOSE,disque),(0,0),FLOU_FOND)
def encre(case: npt.NDArray[np.uint8]) -> npt.NDArray[np.uint8]:
    """Les pixels d'encre de la case en niveaux de gris (1 = encre)."""
    return ((case<SEUIL_ENCRE)|(fond_local(case).astype(np.int16)-case>ECART_FOND)).astype(np.uint8)
def noirceur(case: npt.NDArray[np.uint8], ink: npt.NDArray[np.uint8]) -> npt.NDArray[np.float64]:
    """L'opacité de chaque pixel de la case (REQ-146) : α = (fond − gris) / (fond − noir), bornée à
    [0, 1], où noir est le gris le plus sombre de la case. Le fond est le plus clair du fond local et
    du papier (médiane des pixels hors de l'encre) : dans un aplat plus large que DISQUE_FOND, le fond
    local reste sombre et l'aplat se peindrait pâle."""
    hors=case[ink==0]
    papier=float(np.median(hors)) if hors.size else 255.0
    fond=np.maximum(fond_local(case).astype(np.float64),papier)
    gris=case.astype(np.float64); noir=float(case.min())
    return np.clip((fond-gris)/np.maximum(fond-noir,1e-9),0,1)
def calculer_couches(case: npt.NDArray[np.uint8]) -> dict[str, npt.NDArray[np.uint8]]:
    """Les couches de la case en niveaux de gris, sans lire ni écrire de fichier."""
    ink=encre(case)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))
    ap=cv2.morphologyEx(ink,cv2.MORPH_OPEN,k)
    n,lab,st,_=cv2.connectedComponentsWithStats(ap,8); aplats=np.zeros_like(ink)
    for i in range(1,n):
        if st[i,4]>=250: aplats[lab==i]=1
    aplats=(cv2.dilate(aplats,np.ones((3,3),np.uint8))&ink)
    lines=ink.copy(); lines[aplats==1]=0
    n,lab,st,_=cv2.connectedComponentsWithStats(lines,8)
    diag=np.hypot(st[:,2],st[:,3]); diag[0]=np.inf  # label 0 : le fond, jamais une hachure
    small=(np.isin(lab,np.where(diag<22)[0])&(lines==1)).astype(np.uint8)
    return {'ink':ink,'aplats':aplats,'lines':lines,'small':small}
if __name__=='__main__':
    im=cv2.imread('case.jpg',cv2.IMREAD_GRAYSCALE); H,W=im.shape
    C=calculer_couches(im); ink,aplats,lines,small=C['ink'],C['aplats'],C['lines'],C['small']
    np.savez_compressed('couches.npz',ink=ink,aplats=aplats,lines=lines,small=small)
    for nm,a in [('aplats',aplats),('traits',lines),('petits',small)]: cv2.imwrite(f'couche_{nm}.png',255-a*255)
    print('taille',W,H,'encre',int(ink.sum()),'aplats',int(aplats.sum()),'traits',int(lines.sum()),'petits',int(small.sum()))
