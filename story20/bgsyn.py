import numpy as np,wave,sys
SR=44100
def lp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X[f>fc]=0;return np.fft.irfft(X,len(x))
def hp(x,fc):
    return x-lp(x,fc)
def env(n,a,r):
    e=np.ones(n);na=int(a*SR);nr=int(r*SR)
    if na>0:e[:na]=np.linspace(0,1,min(na,n))
    if nr>0:e[-nr:]*=np.linspace(1,0,min(nr,n))
    return e
def pad(dur,freqs,vol=.3,lfo=.15,seed=0):
    t=np.arange(int(dur*SR))/SR;r=np.random.RandomState(seed);o=np.zeros_like(t)
    for i,f in enumerate(freqs):
        ph=r.rand()*6.28;o+=np.sin(2*np.pi*f*t+ph)*(.6+.4*np.sin(2*np.pi*lfo*(1+i*.3)*t+ph))
        o+=.25*np.sin(2*np.pi*f*2.003*t+ph)
    return vol*o/len(freqs)*env(len(t),1.5,1.5)
def pluck(dur,times,freqs,vol=.3,dec=.6,bright=3):
    o=np.zeros(int(dur*SR))
    for k,tm in enumerate(times):
        f=freqs[k%len(freqs)];n=int(1.6*SR);t=np.arange(n)/SR
        s=sum(np.sin(2*np.pi*f*h*t)/h**1.3 for h in range(1,bright+1))*np.exp(-t/dec)
        i=int(tm*SR)
        if i<len(o):o[i:i+n]+=vol*s[:len(o)-i]
    return o
def bell(dur,times,freqs,vol=.25):
    o=np.zeros(int(dur*SR))
    for k,tm in enumerate(times):
        f=freqs[k%len(freqs)];n=int(2.5*SR);t=np.arange(n)/SR
        s=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)+.3*np.sin(2*np.pi*f*5.4*t))*np.exp(-t/.9)
        i=int(tm*SR)
        if i<len(o):o[i:i+n]+=vol*s[:len(o)-i]
    return o
def tick(dur,times,vol=.25,f=2200,dec=.012):
    o=np.zeros(int(dur*SR))
    for tm in times:
        n=int(.08*SR);t=np.arange(n)/SR;s=np.sin(2*np.pi*f*t)*np.exp(-t/dec)
        i=int(tm*SR)
        if i<len(o):o[i:i+n]+=vol*s[:len(o)-i]
    return o
def noise(dur,fc,vol=.2,lfo=.1,seed=1,lo=0):
    r=np.random.RandomState(seed);x=r.randn(int(dur*SR));x=lp(x,fc)
    if lo:x=hp(x,lo)
    t=np.arange(len(x))/SR;x=x/np.abs(x).max()
    return vol*x*(.55+.45*np.sin(2*np.pi*lfo*t))*env(len(x),1,1)
def beeps(dur,times,f=620,vol=.18,ln=.09):
    o=np.zeros(int(dur*SR))
    for tm in times:
        n=int(ln*SR);t=np.arange(n)/SR;s=np.sin(2*np.pi*f*t)*env(n,.005,.01)
        i=int(tm*SR)
        if i<len(o):o[i:i+n]+=vol*s[:len(o)-i]
    return o
def beat(dur,bpm,off=0):
    return np.arange(off,dur,60/bpm)
def midi(m):return 440*2**((m-69)/12)
def build(name,dur):
    S=lambda *m:[midi(x) for x in m]
    d=dur;L=[]
    cfg={
     's01_sealand':lambda:[noise(d,500,.5,.12,1),pad(d,S(45,52,57),.22,.1),bell(d,beat(d,18,3),S(76,81,83),.06)],
     's02_ipek':lambda:[pad(d,S(50,57,62),.16,.08),pluck(d,beat(d,66,.5),S(62,65,69,72,74),.2,.7)],
     's03_saat1883':lambda:[tick(d,beat(d,60),.18),tick(d,beat(d,60,.5),.1,1600),pad(d,S(43,50,55),.16,.1)],
     's04_iskenderiye':lambda:[pad(d,S(41,48,53),.24,.07),noise(d,3000,.12,.3,2,800),bell(d,beat(d,15,2),S(69,72),.05)],
     's05_cakarta':lambda:[pad(d,S(48,55,60,64),.18,.12),noise(d,1200,.28,.15,3),tick(d,np.random.RandomState(3).rand(14)*d,.06,900,.05)],
     's06_ordek':lambda:[noise(d,700,.45,.18,4),pad(d,S(53,57,60),.12,.1),bell(d,beat(d,48,1),S(81,84,88,84),.07)],
     's07_kare_bayrak':lambda:[pluck(d,beat(d,96,.2),S(60,64,67,72,67,64),.22,.25,2),pad(d,S(48,55),.08,.1)],
     's08_olu_deniz':lambda:[pad(d,S(46,53,58),.2,.06),noise(d,1500,.28,.08,5),bell(d,beat(d,12,4),S(77,82),.05)],
     's09_roma_yol':lambda:[tick(d,beat(d,72),.2,180,.06),tick(d,beat(d,72,.5),.1,140,.05),pad(d,S(38,45,50),.22,.08)],
     's10_ubih':lambda:[pad(d,S(52,59,64,68),.22,.05),noise(d,5000,.1,.2,6,2000),bell(d,beat(d,14,2),S(88,91),.04)],
     's11_tristan':lambda:[noise(d,600,.5,.09,7),pad(d,S(43,50,55),.18,.07),pluck(d,beat(d,40,2),S(67,71,74),.1,1.2)],
     's12_kagit_para':lambda:[pluck(d,beat(d,84,.3),S(62,64,67,69,74,69,67,64),.24,.5,3),tick(d,beat(d,28,1),.14,4200,.03)],
     's13_takimyildiz':lambda:[pad(d,S(52,59,64,71),.2,.05),bell(d,np.random.RandomState(13).rand(10)*d,S(88,91,95,93),.05)],
     's14_tambora':lambda:[pad(d,S(31,38,43),.32,.05),noise(d,200,.55,.1,14),noise(d,4000,.06,.25,15,1500)],
     's15_nil':lambda:[pad(d,S(50,57),.14,.06),pluck(d,beat(d,54,.8),S(62,63,67,70),.2,.8,2),noise(d,900,.12,.07,16)],
     's16_hindistan_saat':lambda:[pad(d,S(50,57,62),.16,.08),pluck(d,beat(d,108,.1),S(62,63,67,69,70,69,67,63),.2,.3,4),tick(d,beat(d,54),.14,300,.04)],
     's17_atlantis':lambda:[pad(d,S(46,53,58),.22,.06),noise(d,400,.35,.1,17),bell(d,beat(d,10,3),S(79,82),.06)],
     's18_sinir':lambda:[tick(d,beat(d,112),.14,3000,.008),pad(d,S(40,46,52),.2,.08),tick(d,beat(d,28,.5),.08,500,.05)],
     's19_mors':lambda:[beeps(d,np.sort(np.random.RandomState(19).rand(40)*d),620,.1),pad(d,S(45,52,57),.16,.06),noise(d,3000,.05,.2,19,1500)],
     's20_yesil_duvar':lambda:[noise(d,1800,.3,.1,20,300),pluck(d,beat(d,60,1),S(64,67,71,69),.16,.7),pad(d,S(52,59,64),.1,.08)],
    }
    xs=cfg[name]();m=np.sum([x[:int(d*SR)] if len(x)>=int(d*SR) else np.pad(x,(0,int(d*SR)-len(x))) for x in xs],axis=0)
    m=m/ (np.abs(m).max()+1e-9)*.5
    return m
if __name__=='__main__':
    n=sys.argv[1];d=float(sys.argv[2]);m=build(n,d)
    st=np.stack([m,np.roll(m,int(.012*SR))],1);i16=(st*32767).astype('<i2')
    w=wave.open('bg/%s.wav'%n,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(i16.tobytes());w.close()
