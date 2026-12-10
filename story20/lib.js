// story20 ortak çizim motoru: Canvas2D, deterministik seek(t)
const cv=document.getElementById('c'),x=cv.getContext('2d'),W0=1080,H0=1920;
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),lerp=(a,b,u)=>a+(b-a)*u;
const ez=u=>{u=clamp(u);return u*u*(3-2*u)},eo=u=>{u=clamp(u);return 1-Math.pow(1-u,3)},eb=u=>{u=clamp(u);const c=1.7;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const seg=(t,a,b)=>clamp((t-a)/(b-a));
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
let P={bg1:'#0b1020',bg2:'#1b2a4a',ink:'#fff',acc:'#ffc93c',acc2:'#ff5a4e',paper:'#efe3c6'};
const F={t:'A, Impact, sans-serif',s:'"DejaVu Serif", Georgia, serif',m:'"DejaVu Sans Mono", monospace'};
// ---------- temel
function bgGrad(c1=P.bg1,c2=P.bg2,ang=1){const g=x.createLinearGradient(0,0,ang?0:W0,H0);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g;x.fillRect(0,0,W0,H0)}
function grid(step,col,a,off=0,ox=0){x.save();x.strokeStyle=col;x.globalAlpha=a;x.lineWidth=2;x.beginPath();for(let i=(off%step)-step;i<W0+step;i+=step){x.moveTo(i,0);x.lineTo(i,H0)}for(let j=(ox%step)-step;j<H0+step;j+=step){x.moveTo(0,j);x.lineTo(W0,j)}x.stroke();x.restore()}
const NZ=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),r=rng(7),d=g.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0);return c})();
function grain(a=.07,t=0){x.save();x.globalAlpha=a;x.globalCompositeOperation='overlay';const ox=Math.floor(t*37)%256,oy=Math.floor(t*53)%256;for(let i=-1;i<5;i++)for(let j=-1;j<9;j++)x.drawImage(NZ,i*256+ox,j*256+oy);x.restore()}
function vig(a=.55){const g=x.createRadialGradient(540,960,420,540,960,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,'+a+')');x.fillStyle=g;x.fillRect(0,0,W0,H0)}
function halftone(cx,cy,r,col,a=.25,step=26){x.save();x.fillStyle=col;x.globalAlpha=a;for(let i=-r;i<=r;i+=step)for(let j=-r;j<=r;j+=step){const d=Math.hypot(i,j)/r;if(d>1)continue;x.beginPath();x.arc(cx+i,cy+j,(1-d)*step*.42,0,7);x.fill()}x.restore()}
function txt(s,cx,cy,sz,fill=P.ink,o={}){x.save();x.globalAlpha=o.a==null?1:o.a;x.translate(cx,cy);if(o.rot)x.rotate(o.rot);if(o.sc)x.scale(o.sc,o.sc);x.font=(o.w||'')+' '+sz+'px '+(o.f||F.t);x.textAlign=o.al||'center';x.textBaseline='middle';x.lineJoin='round';
 if(o.sh){x.shadowColor=o.sh;x.shadowBlur=o.shb||18}if(o.st){x.lineWidth=o.sw||sz*.14;x.strokeStyle=o.st;x.strokeText(s,0,0);x.shadowBlur=0}x.fillStyle=fill;x.fillText(s,0,0);x.restore()}
function fitT(s,sz,mw,f=F.t){x.save();let z=sz;do{x.font=z+'px '+f;if(x.measureText(s).width<=mw)break;z-=4}while(z>28);x.restore();return z}
function typeT(s,u){return s.slice(0,Math.floor(s.length*clamp(u)))}
function num(u,a,b,d=0){const v=lerp(a,b,eo(u));return d?v.toFixed(d):Math.round(v).toLocaleString('tr-TR')}
function poly(p,fill,st,lw=4,close=true){x.beginPath();p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));if(close)x.closePath();if(fill){x.fillStyle=fill;x.fill()}if(st){x.lineWidth=lw;x.strokeStyle=st;x.lineJoin='round';x.stroke()}}
function rr(cx,cy,w,h,r,fill,st,lw=4){x.beginPath();x.roundRect(cx-w/2,cy-h/2,w,h,r);if(fill){x.fillStyle=fill;x.fill()}if(st){x.lineWidth=lw;x.strokeStyle=st;x.stroke()}}
function circ(cx,cy,r,fill,st,lw=4){x.beginPath();x.arc(cx,cy,Math.max(0,r),0,7);if(fill){x.fillStyle=fill;x.fill()}if(st){x.lineWidth=lw;x.strokeStyle=st;x.stroke()}}
function card(cx,cy,w,h,fill,rot=0,sh=true){x.save();x.translate(cx,cy);x.rotate(rot);if(sh){x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=30;x.shadowOffsetY=14}x.fillStyle=fill;x.fillRect(-w/2,-h/2,w,h);x.restore()}
function line(a,b,c,d,col,lw=4,dash){x.save();x.strokeStyle=col;x.lineWidth=lw;if(dash)x.setLineDash(dash);x.beginPath();x.moveTo(a,b);x.lineTo(c,d);x.stroke();x.restore()}
function arrow(a,b,c,d,col,lw=8){line(a,b,c,d,col,lw);const an=Math.atan2(d-b,c-a);x.fillStyle=col;x.beginPath();x.moveTo(c,d);x.lineTo(c-30*Math.cos(an-.45),d-30*Math.sin(an-.45));x.lineTo(c-30*Math.cos(an+.45),d-30*Math.sin(an+.45));x.fill()}
function ring(cx,cy,r,u,col,lw=6){x.save();x.globalAlpha=1-u;circ(cx,cy,r*u,0,col,lw);x.restore()}
function stars(t,n=90,seed=3,col='#fff'){const r=rng(seed);x.save();for(let i=0;i<n;i++){const a=r()*W0,b=r()*H0,s=r()*2.4+.6,tw=.5+.5*Math.sin(t*2+i);x.globalAlpha=.3+.7*tw;x.fillStyle=col;x.fillRect(a,b,s,s)}x.restore()}
function wave(y,amp,col,t,sp=1,len=170,fillBot=true){x.beginPath();x.moveTo(0,H0);for(let i=0;i<=W0;i+=12)x.lineTo(i,y+Math.sin(i/len*6.28+t*sp)*amp);x.lineTo(W0,H0);x.closePath();x.fillStyle=col;x.fill()}
function clock(cx,cy,r,h,m,fg=P.ink,face='rgba(255,255,255,.06)',acc=P.acc){circ(cx,cy,r,face,fg,6);for(let i=0;i<12;i++){const a=i*Math.PI/6;line(cx+Math.sin(a)*r*.86,cy-Math.cos(a)*r*.86,cx+Math.sin(a)*r*.96,cy-Math.cos(a)*r*.96,fg,i%3?4:8)}
 const ah=(h%12+m/60)*Math.PI/6,am=m*Math.PI/30;line(cx,cy,cx+Math.sin(ah)*r*.5,cy-Math.cos(ah)*r*.5,fg,12);line(cx,cy,cx+Math.sin(am)*r*.78,cy-Math.cos(am)*r*.78,acc,7);circ(cx,cy,9,acc)}
// ---------- harita (kaba, stilize kıta çokgenleri; lon,lat)
const LAND={
 af:[[-17,21],[-16,28],[-10,35],[-2,35.5],[10,37],[11,33],[20,31],[32,31],[34,28],[38,20],[43,12],[51,12],[48,5],[41,-2],[40,-10],[40,-16],[35,-24],[32,-29],[27,-34],[19,-34.5],[14,-25],[12,-17],[13,-8],[9,-1],[9,4],[4,6],[-4,5],[-8,4.5],[-13,8],[-17,14.5]],
 eu:[[-9,37],[-9,43],[-1,46],[-4,48],[2,51],[8,54],[9,57],[11,55],[14,54],[21,55],[24,60],[30,60],[28,68],[18,70],[30,71],[60,69],[70,73],[100,77],[140,72],[170,70],[180,66],[160,60],[163,57],[155,50],[142,53],[140,46],[130,42],[127,38],[126,35],[122,40],[121,32],[120,27],[110,21],[107,17],[109,12],[105,9],[100,13],[100,7],[104,1],[98,8],[98,16],[92,22],[88,22],[80,15],[78,8],[73,16],[72,21],[67,25],[57,25],[56,27],[50,30],[48,29],[51,25],[56,24],[59,22],[52,16],[43,13],[39,21],[35,28],[34,31],[36,36],[30,36],[27,37],[26,40],[23,38],[22,36],[19,41],[14,45],[12,44],[16,40],[16,38],[12,42],[9,44],[3,43],[0,39],[-5,36]],
 na:[[-168,66],[-156,71],[-140,70],[-125,70],[-95,72],[-82,68],[-62,60],[-55,52],[-66,45],[-70,42],[-75,38],[-81,31],[-80,25],[-83,29],[-90,30],[-97,27],[-97,21],[-90,21],[-87,21],[-83,15],[-80,9],[-85,10],[-92,15],[-105,20],[-110,24],[-113,31],[-117,32],[-123,38],[-124,46],[-130,55],[-140,60],[-152,59],[-165,55],[-163,60]],
 sa:[[-80,9],[-72,12],[-62,10],[-52,5],[-50,0],[-35,-6],[-39,-14],[-41,-22],[-48,-26],[-53,-34],[-58,-38],[-65,-41],[-66,-47],[-69,-52],[-68,-55],[-74,-50],[-73,-40],[-71,-30],[-70,-18],[-76,-14],[-81,-5],[-80,0],[-77,4]],
 au:[[114,-22],[122,-18],[130,-12],[137,-12],[142,-11],[146,-19],[153,-26],[150,-37],[141,-38],[135,-35],[130,-32],[115,-34],[113,-26]],
 gl:[[-55,60],[-45,60],[-20,70],[-20,80],[-50,83],[-70,78],[-58,75],[-50,68]],
 su:[[95,5],[98,4],[104,-2],[106,-6],[101,-3],[96,1]],
 jv:[[105,-6],[114,-7.5],[114,-8.5],[106,-7]],
 bo:[[109,1],[117,7],[119,1],[116,-4],[110,-3]],
 uk:[[-5,50],[1,51],[-2,57],[-5,58],[-6,54]],
 jp:[[130,31],[141,36],[142,43],[140,41],[132,34]],
 mg:[[44,-25],[49,-15],[50,-13],[44,-17]],
 an:[[-180,-72],[-120,-75],[-60,-70],[0,-72],[60,-68],[120,-66],[180,-72],[180,-90],[-180,-90]]
};
let VW={lon:20,lat:20,sc:6}; // sc: piksel/derece
const pr=(lo,la)=>[540+(lo-VW.lon)*VW.sc,960-(la-VW.lat)*VW.sc*1.0];
function view(lon,lat,sc){VW={lon,lat,sc}}
function lerpView(a,b,u){u=ez(u);view(lerp(a[0],b[0],u),lerp(a[1],b[1],u),Math.exp(lerp(Math.log(a[2]),Math.log(b[2]),u)))}
function land(fill,st,only,lw=3){for(const k in LAND){if(only&&!only.includes(k))continue;poly(LAND[k].map(p=>pr(p[0],p[1])),fill,st,lw)}}
function route(pts,u,col,lw=8,dash=[18,14],dot=true){const q=pts.map(p=>pr(p[0],p[1]));let L=0,seg=[];for(let i=1;i<q.length;i++){const d=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);seg.push(d);L+=d}let tgt=L*clamp(u),acc=0;x.save();x.strokeStyle=col;x.lineWidth=lw;x.setLineDash(dash);x.lineCap='round';x.beginPath();x.moveTo(q[0][0],q[0][1]);let ex=q[0],i=1;for(;i<q.length;i++){if(acc+seg[i-1]>=tgt){const f=(tgt-acc)/seg[i-1];ex=[lerp(q[i-1][0],q[i][0],f),lerp(q[i-1][1],q[i][1],f)];x.lineTo(ex[0],ex[1]);break}acc+=seg[i-1];x.lineTo(q[i][0],q[i][1]);ex=q[i]}x.stroke();x.restore();if(dot&&u>0)circ(ex[0],ex[1],14,'#fff',col,5);return ex}
function pin(lo,la,label,u=1,col=P.acc2,sz=40){const p=pr(lo,la);const s=eb(u);x.save();x.translate(p[0],p[1]);x.scale(s,s);x.beginPath();x.arc(0,-34,18,0,7);x.fillStyle=col;x.fill();x.beginPath();x.moveTo(-14,-24);x.lineTo(14,-24);x.lineTo(0,0);x.fill();circ(0,-34,7,'#fff');if(label)txt(label,0,-84,sz,P.ink,{st:'#000',f:F.t});x.restore()}
function dotp(lo,la,r,col,lab,sz=34,dy=-34){const p=pr(lo,la);circ(p[0],p[1],r,col,'#000',3);if(lab)txt(lab,p[0],p[1]+dy,sz,P.ink,{st:'#000'})}
// ---------- sahne çalıştırıcı
// SC: [{w:kelimeIndeksi, tr:'wipeL', d:(t,u,s)=>{}}]  t: mutlak, u: sahne içi 0-1, s: sahne süresi
let WD=[],SCN=[],ST=[];
function setup(words,scenes,dur){WD=words.split('|').map(s=>{const a=s.split(' ');return{t:a.slice(0,-2).join(' '),s:+a[a.length-2],e:+a[a.length-1]}});SCN=scenes;ST=scenes.map(s=>s.w==null?s.at:WD[Math.min(s.w,WD.length-1)].s);window.DURATION=dur}
function runScene(i,t){const s=SCN[i],t0=ST[i],t1=i+1<SCN.length?ST[i+1]:window.DURATION+1,u=clamp((t-t0)/(t1-t0));x.save();s.d(t,u,t1-t0,t-t0);x.restore()}
function trans(type,p){ // p:0..1 ; yeni sahneyi kırpar
 const e=ez(p);x.beginPath();
 if(type=='wipeL')x.rect(0,0,W0*e,H0);else if(type=='wipeR')x.rect(W0*(1-e),0,W0*e,H0);else if(type=='wipeD')x.rect(0,0,W0,H0*e);else if(type=='wipeU')x.rect(0,H0*(1-e),W0,H0*e);
 else if(type=='iris')x.arc(540,960,e*1250,0,7);else if(type=='irisT')x.arc(540,420,e*1500,0,7);else if(type=='irisB')x.arc(540,1500,e*1500,0,7);
 else if(type=='bars'){for(let i=0;i<8;i++){const h=H0/8;x.rect(0,i*h,W0*clamp(e*1.6-i*.08),h+1)}}
 else if(type=='diag'){x.moveTo(0,0);x.lineTo(W0*e*2.2,0);x.lineTo(0,H0*e*1.4);x.closePath()}
 else x.rect(0,0,W0,H0);x.clip()}
const TRD=.38;
function altyazi(t,o={}){const sz0=o.sz||86;let w0=null;for(const w of WD)if(t>=w.s)w0=w;if(!w0||t>w0.e+.2||t>window.DURATION-1.2)return;
 const tx=w0.t.replace(/[.,:;?!"“”]/g,'').toLocaleUpperCase('tr-TR');if(!tx)return;const sz=Math.min(fitT(tx,sz0,700),sz0),k=clamp((t-w0.s)/.09),y=o.y||1650;
 const hot=/^\d|BİN|MİLYON|YÜZDE|BİR$/.test(tx);txt(tx,540,y,sz*(.92+.08*eo(k)),hot?(o.hot||P.acc):'#fff',{st:'#000',sw:sz*.2,sh:'rgba(0,0,0,.6)',shb:14})}
function hookTitle(t,l1,l2,c1=P.ink,c2=P.acc,end=2.9){if(t>end)return;const a=t<.12?t/.12:t>end-.4?(end-t)/.4:1;const k=eb(seg(t,0,.5));
 x.save();x.globalAlpha=Math.max(0,a);const s1=Math.min(fitT(l1,128,900),128),s2=Math.min(fitT(l2,128,900),128);
 txt(l1,540,300,s1*k,c1,{st:'#000',sw:s1*.16,sh:'rgba(0,0,0,.6)'});txt(l2,540,300+s1*1.0,s2*eb(seg(t,.15,.65)),c2,{st:'#000',sw:s2*.16,sh:'rgba(0,0,0,.6)'});x.restore()}
function flashAt(t,ts,col='255,255,255'){for(const f of ts){const d=t-f;if(d>=0&&d<.18){x.fillStyle='rgba('+col+','+.55*(1-d/.18)+')';x.fillRect(0,0,W0,H0)}}}
function cam(u,z0,z1,px0=0,px1=0,py0=0,py1=0){const z=lerp(z0,z1,ez(u));x.translate(540+lerp(px0,px1,ez(u)),960+lerp(py0,py1,ez(u)));x.scale(z,z);x.translate(-540,-960)}
function seekMain(t,hook,opt={}){x.clearRect(0,0,W0,H0);let cur=0;for(let i=0;i<SCN.length;i++)if(t>=ST[i])cur=i;
 const s=SCN[cur],lt=t-ST[cur];
 if(cur>0&&lt<TRD){runScene(cur-1,ST[cur]-.001+0);x.save();trans(s.tr||'wipeL',lt/TRD);runScene(cur,t);x.restore()}else runScene(cur,t);
 if(opt.after)opt.after(t);
 if(hook)hookTitle(t,hook[0],hook[1],hook[2],hook[3],hook[4]);
 grain(opt.grain==null?.06:opt.grain,t);vig(opt.vig==null?.5:opt.vig);flashAt(t,opt.fl||ST.slice(1).filter((_,i)=>SCN[i+1].fl),'255,255,255');altyazi(t,opt.sub||{})}
const FONTP=new FontFace('A','url(Anton-Regular.ttf)');
function boot(fn){FONTP.load().then(f=>{document.fonts.add(f);return document.fonts.ready}).then(()=>{window.seek=fn;window.READY=1})}
// ---------- ek yardımcılar
function stamp(s,cx,cy,sz,col,rot=-.06,k=1){if(k<=0)return;x.save();x.translate(cx,cy);x.rotate(rot);x.scale(k,k);x.font=sz+'px A';const w=x.measureText(s).width+sz*.8;x.lineWidth=sz*.09;x.strokeStyle=col;x.strokeRect(-w/2,-sz*.62,w,sz*1.24);x.fillStyle=col;x.textAlign='center';x.textBaseline='middle';x.fillText(s,0,2);x.restore()}
function pill(s,cx,cy,sz,fill,fg='#fff',k=1){if(k<=0)return;x.save();x.translate(cx,cy);x.scale(k,k);x.font=sz+'px A';const w=x.measureText(s).width+sz*1.1;rr(0,0,w,sz*1.5,sz*.75,fill);txt(s,0,3,sz,fg);x.restore()}
function bar(cx,cy,w,h,u,fill,bg='rgba(255,255,255,.15)'){rr(cx,cy,w,h,h/2,bg);if(u>0){x.save();x.beginPath();x.roundRect(cx-w/2,cy-h/2,w*clamp(u),h,h/2);x.clip();x.fillStyle=fill;x.fillRect(cx-w/2,cy-h/2,w,h);x.restore()}}
function paper(c1='#efe3c6',c2='#d9c79b',lines=true){bgGrad(c1,c2);if(lines){x.save();x.globalAlpha=.07;x.strokeStyle='#5a4220';const r=rng(4);for(let i=0;i<70;i++){const a=r()*W0,b=r()*H0;x.beginPath();x.moveTo(a,b);x.lineTo(a+r()*140-70,b+r()*140-70);x.stroke()}x.restore()}}
function tiltCard(s,cx,cy,w,h,fill,fg,rot,sz,k=1){if(k<=0)return;x.save();x.translate(cx,cy);x.scale(k,k);card(0,0,w,h,fill,rot);txt(s,0,0,sz,fg,{rot});x.restore()}
function cloud(cx,cy,s,col='rgba(255,255,255,.9)'){x.fillStyle=col;[[0,0,60],[60,-20,70],[130,0,55],[60,20,60]].forEach(a=>{x.beginPath();x.arc(cx+a[0]*s,cy+a[1]*s,a[2]*s,0,7);x.fill()})}
function sun(cx,cy,r,col='#ffd86b',t=0){for(let i=0;i<12;i++){const a=i*Math.PI/6+t*.3;line(cx+Math.cos(a)*r*1.25,cy+Math.sin(a)*r*1.25,cx+Math.cos(a)*r*1.7,cy+Math.sin(a)*r*1.7,col,10)}circ(cx,cy,r,col)}
function tree(cx,cy,s,col='#2f8f4a',tr='#5a3a1c'){x.fillStyle=tr;x.fillRect(cx-8*s,cy-10*s,16*s,60*s);x.fillStyle=col;x.beginPath();x.arc(cx,cy-30*s,38*s,0,7);x.arc(cx-26*s,cy-6*s,28*s,0,7);x.arc(cx+26*s,cy-6*s,28*s,0,7);x.fill()}
function person(cx,cy,s,col='#fff',walk=0){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle=col;x.beginPath();x.arc(0,-70,16,0,7);x.fill();x.fillRect(-12,-50,24,56);x.save();x.translate(-6,6);x.rotate(Math.sin(walk)*.5);x.fillRect(-5,0,10,50);x.restore();x.save();x.translate(6,6);x.rotate(-Math.sin(walk)*.5);x.fillRect(-5,0,10,50);x.restore();x.restore()}
function glow(cx,cy,r,col,a=.5){const g=x.createRadialGradient(cx,cy,0,cx,cy,r);g.addColorStop(0,col.replace('A',a));g.addColorStop(1,col.replace('A',0));x.fillStyle=g;x.fillRect(cx-r,cy-r,2*r,2*r)}
