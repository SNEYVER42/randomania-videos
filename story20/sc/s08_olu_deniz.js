P={bg1:'#0e7f8a',bg2:'#e8f3f1',ink:'#0b2a3a',acc:'#ff7a3c',acc2:'#0e7f8a',paper:'#f4f7f4'};
const WS=i=>WD[i].s;const TE='#0e7f8a',SALT='#f2f6f5',OR='#ff7a3c',DK='#0b2a3a';
function lake(cx,cy,r,u){x.save();x.fillStyle='#17a6b4';x.beginPath();x.ellipse(cx,cy,r,r*.6,0,0,7);x.fill();x.fillStyle='rgba(255,255,255,.35)';x.lineWidth=0;x.beginPath();x.ellipse(cx,cy,r*.92,r*.54,0,0,7);x.fill();x.restore()}
function crystals(t,n=40,seed=2){const r=rng(seed);x.save();for(let i=0;i<n;i++){const a=r()*W0,b=r()*H0,s=10+r()*26;x.fillStyle='rgba(255,255,255,'+(.4+.4*Math.sin(t*2+i))+')';x.save();x.translate(a,b);x.rotate(r()*3);x.fillRect(-s/2,-s/2,s,s);x.restore()}x.restore()}
function floater(cx,cy,s,t,col=OR){x.save();x.translate(cx,cy+Math.sin(t*1.5)*6);x.scale(s,s);x.fillStyle=col;x.fillRect(-60,-14,120,30);x.fillStyle='#ffd7b0';x.beginPath();x.arc(-70,-18,22,0,7);x.fill();x.fillStyle=DK;x.fillRect(10,-70,70,50);x.fillStyle='#fff';x.fillRect(16,-66,58,40);for(let i=0;i<4;i++)line(22,-60+i*10,68,-60+i*10,'#888',2);x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.12,0,-30,0,0);bgGrad('#8fe3ea','#e8f3f1');sun(850,260,90,'#ffd86b',t);
  lake(540,1060,640,0);wave(1180,10,'rgba(14,127,138,.35)',t,1,200);for(let i=0;i<3;i++)wave(1260+i*60,10,'rgba(255,255,255,'+(.18)+')',t+i,1.3,260);
  floater(540,1030,1.8,t);crystals(t,50);stamp('DENİZ DEĞİL!',540,560,150,'#c43b00',-.06,eb(seg(t,WS(3),WS(5)+.2)))}},
{w:9,tr:'wipeD',d:(t,u)=>{bgGrad('#f4f7f4','#cfe3de');cam(u,1,1.04,0,0,0,0);
  const e=eo(seg(t,WS(18),WS(22)+.5));const x0=200,y0=380,y1=1500;line(x0,y0,x0,y1,DK,8);for(let i=0;i<=8;i++){const yy=lerp(y0,y1,i/8);line(x0-20,yy,x0+20,yy,DK,5);txt('-'+(i*60),x0+130,yy,34,DK,{f:F.m})}
  line(0,y0,W0,y0,TE,8,[22,12]);txt('DENİZ SEVİYESİ  0',680,y0-40,40,TE);
  const my=lerp(y0,y0+(y1-y0)*430/480,e);circ(x0,my,26,OR,'#000',4);line(x0,my,W0,my,OR,8);x.fillStyle='rgba(255,122,60,.12)';x.fillRect(0,y0,W0,my-y0);
  txt('-'+num(e,0,430)+' m',720,Math.max(my-70,470),170,OR,{st:'#fff',sw:20});txt('KARADA EN ALÇAK NOKTA',540,250,76,DK,{a:ez(seg(t,WS(12),WS(13)))})}},
{w:25,tr:'iris',d:(t,u)=>{bgGrad('#0e7f8a','#07505a');cam(u,1,1.05,0,0,0,0);
  const j=(cx,lab,dots,col)=>{rr(cx,980,380,700,40,'rgba(255,255,255,.16)','#fff',6);x.save();x.beginPath();x.roundRect(cx-190,630,380,700,40);x.clip();x.fillStyle=col;x.globalAlpha=.4;x.fillRect(cx-190,760,380,600);x.globalAlpha=1;const r=rng(cx);for(let i=0;i<dots;i++){const px=cx-170+r()*340,py=780+((r()*540+t*20*(r()+.4))%540);circ(px,py,5,'#fff')}x.restore();txt(lab,cx,1420,60,'#fff')};
  j(290,'OKYANUS',45,'#2a9bc9');j(790,'ÖLÜ DENİZ',430,'#a8d8d0');txt('10×',540,330,300,OR,{st:'#fff',sw:22,sc:eb(seg(t,WS(28),WS(29)))});txt('DAHA TUZLU',540,500,86,'#fff')}},
{w:31,tr:'wipeL',d:(t,u)=>{bgGrad('#9be4ea','#e8f3f1');cam(u,1.05,1,0,0,0,0);
  x.fillStyle='#17a6b4';x.fillRect(0,900,W0,1100);x.fillStyle='rgba(255,255,255,.3)';x.fillRect(0,900,W0,16);crystals(t,30);
  floater(540,880,2,t);const k=eb(seg(t,WS(35),WS(35)+.4));txt('BATMAZ',540,360,230,DK,{st:'#fff',sw:22,sc:k});
  for(let i=0;i<4;i++){const f=(t*.4+i*.25)%1;circ(150+i*260,1100+f*500,8,'rgba(255,255,255,'+(1-f)+')')}}},
{w:36,tr:'bars',d:(t,u)=>{bgGrad('#e8d9a8','#c9b57a');cam(u,1,1.06,0,0,0,0);
  x.fillStyle='#17a6b4';x.beginPath();x.moveTo(380,520);x.quadraticCurveTo(300,900,430,1300);x.quadraticCurveTo(560,1500,680,1300);x.quadraticCurveTo(720,900,640,520);x.closePath();x.fill();x.strokeStyle='#fff';x.lineWidth=8;x.stroke();
  const L=eo(seg(t,WS(36),WS(40)));x.save();x.strokeStyle='#2a8de0';x.lineWidth=18;x.lineCap='round';x.beginPath();x.moveTo(510,120);x.bezierCurveTo(540,300,480,400,L>0?510:510,520);x.stroke();x.restore();x.fillStyle='#2a8de0';for(let i=0;i<10*L;i++)circ(510+Math.sin(i)*8,140+i*40,12,'#2a8de0');
  txt('ÜRDÜN NEHRİ',320,300,60,'#2a8de0',{st:'#fff',sw:10});
  const ev=seg(t,WS(43),WS(47));for(let i=0;i<5;i++){const f=(t*.5+i*.2)%1;x.save();x.globalAlpha=ev*(1-f);x.strokeStyle='#fff';x.lineWidth=8;x.beginPath();const bx=440+i*50,by=1000-f*360;x.moveTo(bx,by);x.quadraticCurveTo(bx+20,by-30,bx,by-60);x.stroke();x.restore()}
  x.save();x.globalAlpha=ez(seg(t,WS(46),WS(47)+.3));x.strokeStyle='#fff';x.lineWidth=20;x.setLineDash([34,18]);x.beginPath();x.moveTo(340,700);x.quadraticCurveTo(280,1000,420,1400);x.stroke();x.restore();
  txt('ÇIKIŞI YOK',540,1480,120,'#b3001a',{st:'#fff',sw:14,a:ez(seg(t,WS(40),WS(41)+.3))})}},
{w:48,tr:'irisB',fl:1,d:(t,u)=>{bgGrad('#e8d9a8','#d4bd82');cam(u,1,1.04,0,0,0,0);
  const e=eo(seg(t,WS(56),WS(62)));const R=lerp(560,380,e);for(let i=0;i<7;i++){const rr_=lerp(560,380,i/6*e)*1;if(i<=e*6+.5)lake(540,980,Math.max(rr_,120),0)}
  for(let i=0;i<7;i++){const rr2=560-i*30;x.save();x.strokeStyle='rgba(255,255,255,.7)';x.lineWidth=6;x.setLineDash([12,10]);x.beginPath();x.ellipse(540,980,rr2,rr2*.6,0,0,7);x.stroke();x.restore()}
  txt('-1 m',540,300,300,'#b3001a',{st:'#fff',sw:24});txt('HER YIL',540,470,110,DK);const dd=seg(t,WS(56),WS(62)+.2);txt('NEHİR BAŞKA YERE ÇEVRİLDİ',540,1500,52,DK,{a:ez(seg(t,WS(48),WS(52)))})}},
{w:63,tr:'wipeR',d:(t,u)=>{bgGrad('#d9c79a','#a8935a');cam(u,1.1,1,0,0,0,0);
  const r=rng(8);for(let i=0;i<9;i++){const k=eb(seg(t,WS(63)+i*.22,WS(63)+i*.22+.35));if(k>0){const cx=120+r()*840,cy=520+r()*900,s=(80+r()*120)*k;x.fillStyle='#2a1f10';x.beginPath();x.ellipse(cx,cy,s,s*.55,0,0,7);x.fill();x.fillStyle='#9a835a';x.beginPath();x.ellipse(cx,cy-s*.12,s*.8,s*.42,0,0,7);x.fill()}}
  txt('ÇÖKME ÇUKURLARI',540,300,130,DK,{st:'#fff',sw:14})}},
{w:67,tr:'iris',d:(t,u)=>{bgGrad('#f6e6b8','#d9b66a');cam(u,1.15,1,0,0,0,0);crystals(t,30);
  x.fillStyle='#c9a35a';x.fillRect(0,1300,W0,700);for(let i=0;i<14;i++)line(i*90,1300,i*90+((i*37)%60)-30,1900,'rgba(0,0,0,.2)',4);
  x.fillStyle='rgba(23,166,180,.9)';x.beginPath();x.ellipse(540,1180,300*(1-.5*ez(seg(t,WS(69),WS(72)))),50,0,0,7);x.fill();
  person(250,1290,2.6,DK,0);txt('YOK OLUYOR',540,360,160,'#b3001a',{st:'#fff',sw:16,a:ez(seg(t,WS(71),WS(71)+.3))});txt('BATMAYAN GÖL',540,230,90,DK)}},
{w:73,tr:'iris',d:(t,u)=>{bgGrad(TE,'#07505a');halftone(540,960,950,'#fff',.1,36);const s=eb(seg(t,WS(73),WS(73)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,DK);txt('SIRADA?',0,50,150,OR);x.restore()}}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['BU BİR DENİZ','DEĞİL!',DK,'#b3001a',2.8],{fl:[],vig:.3,grain:.05}));
