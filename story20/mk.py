#!/usr/bin/env python3
"""mk.py <name> : ep20/<name>/index.html üretir (lib.js + sc/<name>.js + w/<name>.txt)"""
import sys,pathlib,shutil
n=sys.argv[1];b=pathlib.Path(__file__).parent;d=b/'ep'/n;d.mkdir(parents=True,exist_ok=True)
words=(b/'w'/(n+'.txt')).read_text().strip()
dur=float((b/'probe'/(n+'.dur')).read_text()) if (b/'probe'/(n+'.dur')).exists() else float(open(b/'w'/'dur.txt').read().split(n+' ')[1].split()[0])
shutil.copy(b.parent/'ep/rnd4_market/Anton-Regular.ttf',d/'Anton-Regular.ttf')
h='''<!doctype html><meta charset=utf-8><style>html,body{margin:0;background:#000}canvas{display:block}</style><canvas id=c width=1080 height=1920></canvas><script>
%s
const WORDS=%r;const DUR=%.2f+0.9;
%s
</script>'''%((b/'lib.js').read_text(),words,dur,(b/'sc'/(n+'.js')).read_text())
(d/'index.html').write_text(h);print(d/'index.html',dur)
