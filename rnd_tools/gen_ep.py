#!/usr/bin/env python3
"""gen_ep.py <ep_dir> : reads <ep_dir>/cfg.json, writes index.html.
cfg: words "text start end|...", dur, map(list of image files, scene order), scenes [[start,img(1-based),z0,z1,px0,px1,py0,py1]...],
flash [t..], t1,t2 (title lines), c1,c2 (title colors), a_txt,b_txt,a_col,b_col, ta,tb,tc (end-card times), sub_end"""
import json,sys,pathlib
d=pathlib.Path(sys.argv[1]);c=json.load(open(d/'cfg.json'))
W=[]
for it in c['words'].split('|'):
    t,s,e=it.rsplit(' ',2);W.append([t,float(s),float(e)])
S=[]
for i,s in enumerate(c['scenes']):
    end=c['scenes'][i+1][0] if i+1<len(c['scenes']) else c['dur']+1
    S.append([s[0],end,s[1]]+s[2:])
H="""<!doctype html><meta charset=utf-8><style>
@font-face{font-family:A;src:url(Anton-Regular.ttf)}html,body{margin:0;background:#000}canvas{display:block}</style>
<span style="font-family:A;position:absolute;opacity:0">A</span><canvas id=c width=1080 height=1920></canvas><script>
const W=%(W)s;const DURATION=%(dur)s;window.DURATION=DURATION;const CF=%(cf)s;
const MAP=%(map)s;const IM=MAP.map(f=>{const m=new Image();m.src=f;return m});
const S=%(S)s;const FL=%(fl)s;
const cv=document.getElementById('c'),x=cv.getContext('2d');
function ez(u){return u<0?0:u>1?1:u*u*(3-2*u)}
function draw(im,s,t){const u=Math.min(1,Math.max(0,(t-s[0])/(s[1]-s[0])));const z=s[3]+(s[4]-s[3])*u;
 const iw=im.naturalWidth||1125,ih=im.naturalHeight||2000;const k=Math.max(1080/iw,1920/ih)*z;const w=iw*k,h=ih*k;
 const ox=(w-1080)/2,oy=(h-1920)/2;const px=(s[5]+(s[6]-s[5])*u)*ox,py=(s[7]+(s[8]-s[7])*u)*oy;
 x.drawImage(im,-ox+px,-oy+py,w,h)}
function fit(txt,font,maxw){let sz=font;do{x.font=sz+'px A';if(x.measureText(txt).width<=maxw)break;sz-=4}while(sz>30);return sz}
function stroke(txt,cx,cy,sz,fill,a){x.save();x.globalAlpha=a;x.font=sz+'px A';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';
 x.lineWidth=sz*.16;x.strokeStyle='#000';x.strokeText(txt,cx,cy);x.fillStyle=fill;x.fillText(txt,cx,cy);x.restore()}
function seekf(t){x.fillStyle='#000';x.fillRect(0,0,1080,1920);
 let cur=0;for(let i=0;i<S.length;i++)if(t>=S[i][0])cur=i;
 const s=S[cur];
 if(cur>0&&t<s[0]+CF){const p=S[cur-1];draw(IM[p[2]-1],p,Math.min(t,p[1]))}
 x.globalAlpha=cur>0?ez((t-s[0])/CF):1;draw(IM[s[2]-1],s,t);x.globalAlpha=1;
 const g=x.createRadialGradient(540,960,500,540,960,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.5)');x.fillStyle=g;x.fillRect(0,0,1080,1920);
 for(const f of FL){const d=t-f;if(d>=0&&d<.2){x.fillStyle='rgba(255,255,255,'+(.6*(1-d/.2))+')';x.fillRect(0,0,1080,1920)}}
 if(t<4.6){const a=t<.15?t/.15:t>4?1-(t-4)/.6:1;
  stroke(%(t1)s,540,250,Math.min(fit(%(t1)s,135,880),135),%(c1)s,a);stroke(%(t2)s,540,390,Math.min(fit(%(t2)s,135,880),135),%(c2)s,a)}
 if(t<%(se)s){let w0=null;for(const w of W){if(t>=w[1])w0=w}if(w0&&t<w0[2]+.15){const tx=w0[0].replace(/[.,:;?!]/g,'').toUpperCase();const sz=fit(tx,125,760);const pop=1+.12*Math.max(0,1-(t-w0[1])/.12);stroke(tx,540,1330,sz*pop,'#fff',1)}}
 if(t>=%(ta)s){const a1=ez((t-%(ta)s)/.25),a2=ez((t-%(tb)s)/.25),a3=ez((t-%(tc)s)/.3);
  x.fillStyle='rgba(0,0,0,'+(.55*a1)+')';x.fillRect(0,1000,1080,640);
  const A=%(atx)s,B=%(btx)s;
  stroke(A[0],540,1130,fit(A[0],100,860),%(acol)s,a1);stroke(A[1],540,1230,fit(A[1],70,860),'#fff',a1);
  stroke(B[0],540,1380,fit(B[0],100,860),%(bcol)s,a2);stroke(B[1],540,1480,fit(B[1],70,860),'#fff',a2);
  stroke('2. BÖLÜM SİZİN SEÇİMİNİZLE',540,1740,fit('2. BÖLÜM SİZİN SEÇİMİNİZLE',64,900),'#fff',a3)}
};
Promise.all([document.fonts.load('100px A'),...IM.map(m=>m.decode().catch(()=>{}))]).then(()=>{window.seek=seekf;});
</script>"""
J=lambda v:json.dumps(v,ensure_ascii=False)
open(d/'index.html','w').write(H%dict(W=J(W),dur=c['dur'],cf=c.get('cf',.25),map=J(c['map']),S=J(S),fl=J(c.get('flash',[])),
 t1=J(c['t1']),t2=J(c['t2']),c1=J(c['c1']),c2=J(c['c2']),se=c['sub_end'],ta=c['ta'],tb=c['tb'],tc=c['tc'],
 atx=J(c['a_txt']),btx=J(c['b_txt']),acol=J(c['a_col']),bcol=J(c['b_col'])))
print('ok',len(W),'words',len(S),'scenes')
