import sys,pathlib
from playwright.sync_api import sync_playwright
d=pathlib.Path('ep/'+sys.argv[1]).resolve()
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else 0)
    pg.goto((d/'index.html').as_uri());pg.wait_for_timeout(1500)
    ok=pg.evaluate('typeof window.seek')
    if ok=='function':
        for t in [0.5,3,8,12,16,20,25,30,35,40]:
            try:pg.evaluate('window.seek(%s)'%t)
            except Exception as e:errs.append('t=%s %s'%(t,e))
    print(ok,errs[:4]);b.close()
