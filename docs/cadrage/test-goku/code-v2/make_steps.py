import os, render_v2 as R, steps_v2 as S
os.makedirs('steps',exist_ok=True)
for st in S.S:
    if not st['img']: continue
    model,paper,zm=R.render(st['cons_done'],st['cons_now'],st['sketch'],st['ink'],st['now'],erase=st['erase'])
    if st['erase']: model=R.base.copy()
    R.compose(model,paper,f"steps/etape-{st['sid']}.jpg",zoom_keys=st['zoom'],zoom_box=st['zbox'],zm=zm)
    print(st['sid'],end=' ',flush=True)
