"""Calcule les couches de la case (une fois) : encre, aplats noirs, traits, petits traits (hachures).
python3 outils/couches.py  -> couches.npz + couche_*.png"""
import cv2, numpy as np
import numpy.typing as npt
def calculer_couches(case: npt.NDArray[np.uint8]) -> dict[str, npt.NDArray[np.uint8]]:
    """Les couches de la case en niveaux de gris, sans lire ni écrire de fichier."""
    ink=(case<128).astype(np.uint8)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))
    ap=cv2.morphologyEx(ink,cv2.MORPH_OPEN,k)
    n,lab,st,_=cv2.connectedComponentsWithStats(ap,8); aplats=np.zeros_like(ink)
    for i in range(1,n):
        if st[i,4]>=250: aplats[lab==i]=1
    aplats=(cv2.dilate(aplats,np.ones((3,3),np.uint8))&ink)
    lines=ink.copy(); lines[aplats==1]=0
    n,lab,st,_=cv2.connectedComponentsWithStats(lines,8)
    diag=np.hypot(st[:,2],st[:,3]); small=(np.isin(lab,np.where(diag<22)[0][1:])&(lines==1)).astype(np.uint8)
    return {'ink':ink,'aplats':aplats,'lines':lines,'small':small}
if __name__=='__main__':
    im=cv2.imread('case.jpg',cv2.IMREAD_GRAYSCALE); H,W=im.shape
    C=calculer_couches(im); ink,aplats,lines,small=C['ink'],C['aplats'],C['lines'],C['small']
    np.savez_compressed('couches.npz',ink=ink,aplats=aplats,lines=lines,small=small)
    for nm,a in [('aplats',aplats),('traits',lines),('petits',small)]: cv2.imwrite(f'couche_{nm}.png',255-a*255)
    print('taille',W,H,'encre',int(ink.sum()),'aplats',int(aplats.sum()),'traits',int(lines.sum()),'petits',int(small.sum()))
