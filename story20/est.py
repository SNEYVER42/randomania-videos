import json,re,sys
S=json.load(open('scripts.json'))
cred={"s01_sealand":304.97,"s02_ipek":263,"s03_saat1883":316.47,"s04_iskenderiye":282.47,"s05_cakarta":266.97,"s06_ordek":316,"s07_kare_bayrak":217,"s08_olu_deniz":253,"s09_roma_yol":267,"s10_ubih":244,"s11_tristan":269,"s12_kagit_para":296,"s13_takimyildiz":268,"s14_tambora":282,"s15_nil":270,"s16_hindistan_saat":237,"s17_atlantis":305,"s18_sinir":305,"s19_mors":305,"s20_yesil_duvar":269}
known={"s01_sealand":42.24,"s03_saat1883":42.64,"s04_iskenderiye":39.28,"s05_cakarta":36.88}
def est(k,dur):
    ws=S[k]['text'].split()
    w=[len(x)+1.6 for x in ws]
    pause=[0.45 if x[-1] in '.?' else 0.25 if x[-1] in ',;:' else 0 for x in ws]
    pause[-1]=0
    tot=sum(w)
    sp=(dur-0.15-sum(pause))/tot
    t=0;out=[]
    for x,a,p in zip(ws,w,pause):
        out.append((x,round(t,2),round(t+a*sp*0.85,2)));t+=a*sp+p
    return out
if __name__=="__main__":
    # validate vs s01
    ex=[l.split() for l in open('w/s01_sealand.txt').read().split('|')]
    e=est('s01_sealand',42.24)
    errs=[abs(float(a[1])-b[1]) for a,b in zip(ex,e)]
    print('s01 mean err',sum(errs)/len(errs),'max',max(errs))
    for k in S:
        d=known.get(k, cred[k]/7.25)
        if k=='s01_sealand': continue
        out=est(k,d)
        open('w/%s.txt'%k,'w').write('|'.join('%s %s %s'%o for o in out))
        print(k,round(d,2))
