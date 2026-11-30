import sys, re, json, numpy as np
sys.path.insert(0,'outils')
from moteur import Moteur, charger
from scipy import ndimage
A=charger(); E=Moteur(A)
ink=E.ink&E.garde
dt_all=ndimage.distance_transform_edt(~ink)
def cmv(t):
    def rep(mo):
        k,v=mo.group(1),[float(x) for x in mo.group(2).split(',')]
        if k=='P': return '(%.1f ; %.1f)'%E.cm(*v)
        if k=='X': return '%.1f'%((v[0]-E.x0)/E.ppc)
        if k=='Y': return '%.1f'%((v[0]-E.y0)/E.ppc)
        if k=='D': return '%.1f'%(np.hypot(v[2]-v[0],v[3]-v[1])/E.ppc)
    return re.sub(r'\{([PXYD]):([^}]*)\}',rep,t)
bad=0
for p in A['parties']:
    M=E.M[p['id']]
    dt=ndimage.distance_transform_edt(~M) if M.any() else None
    for mo in re.finditer(r'\{P:([^}]*)\}',p['texte']):
        x,y=[int(float(v)) for v in mo.group(1).split(',')]
        x=min(x,1199); y=min(y,572)
        d=dt[y,x]; da=dt_all[y,x]
        if d>4: bad+=1; print(f"{p['id']:<16} P({x},{y}) dist partie={d:.1f}px  dist encre={da:.1f}px")
print('points loin de leur partie:',bad)
if len(sys.argv)>1:
    for k,c in A['controles'].items():
        print('==',k)
        for m in c['mesures']: print('  -',cmv(m['texte']))
