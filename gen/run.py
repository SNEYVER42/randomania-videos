import sys, json, importlib, time
sys.path.insert(0, '.')
kind, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
t0=time.time()
m = importlib.import_module(kind).make(seed, out)
m['seed']=seed; m['secs']=round(time.time()-t0)
print(json.dumps(m, ensure_ascii=False))
