import cv2, numpy as np
im = cv2.imread('../cadrage/exemples/02-dbz-goku-ssj-freeza.jpg', cv2.IMREAD_GRAYSCALE)
H, W = im.shape
ink = (im < 128).astype(np.uint8)
# masque texte (à ne pas dessiner)
text = np.zeros_like(ink)
cv2.rectangle(text, (0,0), (262,695), 1, -1)
cv2.rectangle(text, (925,0), (1215,560), 1, -1)
ink[text==1] = 0
# aplats = zones noires épaisses
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13,13))
ap = cv2.morphologyEx(ink, cv2.MORPH_OPEN, k)
n, lab, st, _ = cv2.connectedComponentsWithStats(ap, 8)
aplats = np.zeros_like(ink)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] >= 600:
        aplats[lab==i] = 1
aplats = cv2.dilate(aplats, np.ones((3,3),np.uint8)) & ink
lines = ink.copy(); lines[aplats==1] = 0
# composantes de trait
n, lab, st, _ = cv2.connectedComponentsWithStats(lines, 8)
diag = np.hypot(st[:,2], st[:,3])
small = np.isin(lab, np.where(diag < 45)[0][1:]) & (lines==1)
big = np.isin(lab, np.where(diag >= 220)[0]) & (lines==1)
big[lab==0]=False
np.savez_compressed('layers.npz', ink=ink, aplats=aplats, lines=lines, small=small.astype(np.uint8), big=big.astype(np.uint8))
for name, arr in [('L_aplats',aplats),('L_lines',lines),('L_small',small),('L_big',big)]:
    cv2.imwrite(name+'.png', 255 - arr.astype(np.uint8)*255)
print(H, W, aplats.sum(), lines.sum(), small.sum(), big.sum())
