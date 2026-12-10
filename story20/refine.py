import json,sys
from est import est,S
def load(n):
    dur=float(open('probe/%s.dur'%n).read())
    L=[l.split() for l in open('probe/%s.sil'%n).read().strip().split('\n') if l.strip()]
    sil=[];st=None
    for k,v in L:
        v=float(v)
        if k=='start': st=v
        elif st is not None: sil.append((st,v));st=None
    if st is not None: sil.append((st,dur))
    return dur,sil
def refine(n):
    dur,sil=load(n);ws=S[n]['text'].split()
    sp0=0.0
    if sil and sil[0][0]<0.05: sp0=sil[0][1];sil=sil[1:]
    end=dur
    if sil and sil[-1][1]>=dur-0.05: end=sil[-1][0];sil=sil[:-1]
    e=est(n,end-sp0);e=[(w,a+sp0,b+sp0) for w,a,b in e]
    B=[i for i,w in enumerate(ws[:-1]) if w[-1] in '.?;:,']
    bt=[e[i][2] for i in B];sm=[(a+b)/2 for a,b in sil]
    nb,ns=len(B),len(sil);INF=1e9
    D=[[INF]*(ns+1) for _ in range(nb+1)];P=[[None]*(ns+1) for _ in range(nb+1)];D[0][0]=0
    for i in range(nb+1):
        for j in range(ns+1):
            if D[i][j]>=INF:continue
            if i<nb and D[i][j]+.9<D[i+1][j]:D[i+1][j]=D[i][j]+.9;P[i+1][j]=(i,j,0)
            if j<ns and D[i][j]+.12<D[i][j+1]:D[i][j+1]=D[i][j]+.12;P[i][j+1]=(i,j,0)
            if i<nb and j<ns:
                c=D[i][j]+(abs(bt[i]-sm[j]) if abs(bt[i]-sm[j])<1.1 else INF)
                if c<D[i+1][j+1]:D[i+1][j+1]=c;P[i+1][j+1]=(i,j,1)
    i,j=nb,ns;M={}
    while (i,j)!=(0,0):
        a,b,m=P[i][j]
        if m:M[B[a]]=sil[b]
        i,j=a,b
    # chunks
    out=[];cs=0;t0=sp0
    cuts=sorted(M)+[len(ws)-1]
    for ci in cuts:
        t1=M[ci][0] if ci in M else end
        seg=ws[cs:ci+1]
        w=[len(x)+1.6 for x in seg];pz=[0.12 if x[-1] in '.?;:,' else 0 for x in seg];pz[-1]=0
        inner=[(a,b) for a,b in sil if a>=t0-.01 and b<=t1+.01 and (a,b) not in M.values()]
        def real(tt):
            for a,b in inner:
                if tt>=a: tt+=b-a
            return tt
        gap=sum(b-a for a,b in inner)
        tot=sum(w);sp=(t1-t0-gap-sum(pz))/tot;t=t0
        for x,a,p in zip(seg,w,pz):
            out.append((x,round(real(t),2),round(real(t+a*sp*.88),2)));t+=a*sp+p
        t0=M[ci][1] if ci in M else end;cs=ci+1
    return dur,out,len(M),nb
if __name__=='__main__':
    ex=[l.split() for l in open('w/s01_sealand.txt').read().split('|')]
    d,o,m,nb=refine('s01_sealand');er=[abs(float(a[1])-b[1]) for a,b in zip(ex,o)]
    print('s01 mean',sum(er)/len(er),'max',max(er),'matched',m,nb)
    if len(sys.argv)>1:
        for n in S:
            if n=='s01_sealand':continue
            d,o,m,nb=refine(n);open('w/%s.txt'%n,'w').write('|'.join('%s %s %s'%x for x in o));print(n,round(d,2),m,nb)
