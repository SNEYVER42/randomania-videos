P={bg1:'#050b1c',bg2:'#12315a',ink:'#fff',acc:'#ffb627',acc2:'#ff4d3d',paper:'#e9dcc0'};
const WS=i=>WD[i].s;
function sky(t,c1='#050b1c',c2='#1d4f86'){const g=x.createLinearGradient(0,0,0,H0);g.addColorStop(0,c1);g.addColorStop(.62,c2);g.addColorStop(1,'#04101f');x.fillStyle=g;x.fillRect(0,0,W0,H0)}
function sea(t,y=1180,a=['#0a2b52','#071d3a','#04122a']){wave(y,16,a[0],t,1.2,260);wave(y+90,22,a[1],t*1.1+2,1.6,200);wave(y+210,28,a[2],t*1.3+5,2,150)}
function platform(cx,cy,s,t,flag=1){x.save();x.translate(cx,cy);x.scale(s,s);
 x.fillStyle='#3a3f48';x.fillRect(-150,0,60,260);x.fillRect(90,0,60,260);x.fillStyle='#2b2f37';x.fillRect(-150,170,300,24);
 x.fillStyle='#6b3b27';x.fillRect(-210,-40,420,50);x.fillStyle='#8c4a30';x.fillRect(-210,-48,420,12);
 x.fillStyle='#3d4452';x.fillRect(-120,-130,150,90);x.fillStyle='#ffd36a';x.fillRect(-100,-110,26,26);x.fillRect(-60,-110,26,26);
 x.fillStyle='#555d6b';x.fillRect(60,-170,16,130);x.fillStyle='#777f8e';x.fillRect(30,-120,90,10);
 if(flag){x.fillStyle='#555';x.fillRect(150,-250,8,210);const w=Math.sin(t*5)*8;x.fillStyle='#d4202f';x.beginPath();x.moveTo(158,-250);x.lineTo(250,-240+w);x.lineTo(240,-200+w);x.lineTo(158,-190);x.fill();x.fillStyle='#fff';x.fillRect(182,-228+w/2,26,22)}
 x.restore()}
function beam(cx,cy,ang,len,a=.28){x.save();x.translate(cx,cy);x.rotate(ang);const g=x.createLinearGradient(0,0,len,0);g.addColorStop(0,'rgba(255,240,170,'+a+')');g.addColorStop(1,'rgba(255,240,170,0)');x.fillStyle=g;x.beginPath();x.moveTo(0,0);x.lineTo(len,-120);x.lineTo(len,120);x.fill();x.restore()}
function plane(cx,cy,s,a=0){x.save();x.translate(cx,cy);x.rotate(a);x.scale(s,s);x.fillStyle='#0a0f18';x.beginPath();x.moveTo(60,0);x.lineTo(10,-8);x.lineTo(-10,-60);x.lineTo(-24,-60);x.lineTo(-14,-8);x.lineTo(-48,-6);x.lineTo(-56,-24);x.lineTo(-64,-24);x.lineTo(-60,0);x.lineTo(-64,24);x.lineTo(-56,24);x.lineTo(-48,6);x.lineTo(-14,8);x.lineTo(-24,60);x.lineTo(-10,60);x.lineTo(10,8);x.closePath();x.fill();x.restore()}
function boat(cx,cy,s,t,col='#c9d2de'){x.save();x.translate(cx,cy+Math.sin(t*2)*6);x.rotate(Math.sin(t*1.7)*.04);x.scale(s,s);x.fillStyle=col;x.beginPath();x.moveTo(-120,0);x.lineTo(130,0);x.lineTo(95,50);x.lineTo(-90,50);x.closePath();x.fill();x.fillStyle='#e8503a';x.fillRect(-120,-4,250,10);x.fillStyle='#8aa0b8';x.fillRect(-30,-60,70,60);x.fillStyle='#233';x.fillRect(-18,-48,20,20);x.restore()}
function sigil(kind,cx,cy,s,col){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle=col;x.strokeStyle=col;x.lineWidth=10;
 if(kind=='flag'){x.fillRect(-4,-70,10,140);x.beginPath();x.moveTo(6,-70);x.lineTo(80,-52);x.lineTo(6,-30);x.fill()}
 else if(kind=='note'){x.beginPath();x.ellipse(-24,44,28,20,-.4,0,7);x.fill();x.fillRect(0,-60,10,100);x.beginPath();x.moveTo(10,-60);x.quadraticCurveTo(60,-48,46,0);x.lineTo(40,-6);x.quadraticCurveTo(48,-36,10,-40);x.fill()}
 else{x.beginPath();x.moveTo(-70,40);x.lineTo(-70,-20);x.lineTo(-36,10);x.lineTo(0,-50);x.lineTo(36,10);x.lineTo(70,-20);x.lineTo(70,40);x.closePath();x.fill();x.fillRect(-70,50,140,16)}
 x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1.0,1.18,0,-40,0,60);sky(t);stars(t,70,5);circ(840,300,60,'#f2ecd0');circ(820,285,56,'#d8d2b4');
  sea(t,1100);platform(540,860,1.15,t);beam(560,760,-.35+Math.sin(t*1.3)*.5,900,.22);
  txt('?',540,560,200,'rgba(255,255,255,.12)')}},
{w:6,tr:'irisT',d:(t,u)=>{sky(t,'#14284a','#3a6aa8');sea(t,1250,['#1d4b82','#143a68','#0b2a52']);
  const k=['flag','note','crown'],cs=['#ff4d3d','#7ee0ff','#ffb627'],ts=[WS(8),WS(10),WS(13)];
  for(let i=0;i<3;i++){const p=eb(seg(t,ts[i]-.1,ts[i]+.45));const cx=210+i*330,cy=980-p*40;if(p>0){x.save();x.globalAlpha=clamp(p);card(cx,cy,280,360,'#10223f',(i-1)*.08);x.restore();sigil(k[i],cx,cy-20,1.5*clamp(p),cs[i]);txt(['BAYRAK','MARŞ','PRENS'][i],cx,cy+130,56,cs[i],{a:clamp(p)})}}
  platform(540,520,.62,t);}},
{w:14,tr:'bars',fl:1,d:(t,u)=>{cam(u,1.15,1,0,0,0,0);bgGrad('#ff4d3d','#7d0f1e');halftone(540,960,900,'#000',.18,36);
  const k=eb(seg(t,WS(14),WS(14)+.4));const sh=t<WS(15)+.4?Math.sin(t*90)*6:0;
  txt('SEALAND',540+sh,900,Math.min(fitT('SEALAND',260,960)*k,260),'#fff',{st:'#000',sw:36,sh:'rgba(0,0,0,.6)'});
  for(let i=0;i<4;i++)ring(540,900,420,((t-WS(15)+i*.25)%1+1)%1,'#ffe08a',8);
  txt('KENDİ İLAN ETTİĞİ ÜLKE',540,1080,52,'#ffe08a',{a:ez(seg(t,WS(15)+.3,WS(15)+.7))})}},
{w:16,tr:'wipeD',d:(t,u)=>{cam(u,1,1.12,30,-30,0,0);sky(t,'#2a1a10','#9b6a38');x.save();x.globalAlpha=.9;halftone(540,500,640,'#2a1608',.35,30);x.restore();
  beam(300,1250,-1.1+Math.sin(t)*.3,1300,.3);beam(780,1250,-2.0+Math.cos(t*.9)*.3,1300,.3);
  const px=((t-WS(16))*160)%1400-200;plane(px,420,1.6,0);plane(px+420,560,1.1,0);plane(-520+((t-WS(16))*120)%1500,700,.9,0);
  sea(t,1330,['#4a3320','#32210f','#1f1408']);platform(540,1020,.8,t,0);
  txt('1943',540,230,200,'#ffe0a6',{st:'#1a0e05',sw:26});txt('DENİZ KALESİ',540,380,70,'#fff',{st:'#1a0e05'})}},
{w:21,tr:'wipeL',d:(t,u)=>{bgGrad('#f4ead1','#d8c79c');grid(54,'#a58f5f',.28);
  const yr=Math.round(lerp(1943,1967,eo(seg(t,WS(21),WS(21)+1.6))));txt(String(yr),540,420,300,'#2a1b0c',{st:'#f4ead1',sw:18});
  card(540,980,760,600,'#fffaf0',-.025);txt('2 EYLÜL 1967',540,760,92,'#b3261e',{rot:-.025});
  txt('EMEKLİ SUBAY',540,900,64,'#2a1b0c',{rot:-.025});txt('ROY BATES',540,1010,112,'#2a1b0c',{rot:-.025});
  const s=eb(seg(t,WS(28),WS(28)+.5));x.save();x.translate(540,1200);x.rotate(-.025);x.scale(s,s);x.font='60px A';x.textAlign='center';x.textBaseline='middle';x.fillStyle='#b3261e';x.strokeStyle='#b3261e';x.lineWidth=6;rr(0,0,560,110,10,0,'#b3261e',8);txt('BAĞIMSIZ!',0,4,76,'#b3261e');x.restore()}},
{w:37,tr:'iris',d:(t,u)=>{bgGrad('#0f2a47','#0a1a2e');grid(60,'#2b5b8a',.25);
  const e=eo(seg(t,WS(37),WS(37)+1.2));cam(u,1.05,1,0,0,0,0);
  x.fillStyle='#d9cda8';x.beginPath();x.moveTo(0,300);x.lineTo(250,300);x.quadraticCurveTo(150,700,300,900);x.quadraticCurveTo(220,1100,330,1300);x.lineTo(0,1400);x.closePath();x.fill();
  x.strokeStyle='#fff';x.lineWidth=5;x.stroke();txt('İNGİLTERE',110,700,56,'#5b4720',{rot:-1.57});
  const cx0=330,cy0=1080,L=seg(t,WS(40),WS(46)+.6),px=900,py=900;
  circ(cx0,cy0,14,P.acc,'#000',4);txt('SUFFOLK',cx0+10,cy0+50,46,'#fff',{st:'#000',al:'left'});
  line(cx0,cy0,lerp(cx0,px,L),lerp(cy0,py,L),P.acc2,8,[24,14]);
  for(let i=0;i<=12;i++){const q=i/12;if(q<=L){const a=lerp(cx0,px,q),b=lerp(cy0,py,q);line(a,b-14,a,b+14,'#fff',4)}}
  if(L>.95){platform(px,py-80,.4,t);txt('SEALAND',px,py-250,56,P.acc2,{st:'#000'})}
  txt('≈ '+Math.max(1,Math.round(L*12))+' KM',540,360,170,'#fff',{st:'#000',sw:22});txt('KIYIDAN AÇIKTA',540,520,60,P.acc)}},
{w:45,tr:'wipeR',fl:1,d:(t,u)=>{cam(u,1,1.14,-30,40,0,0);sky(t,'#1b2f4d','#55769c');sea(t,1000,['#2a5a8a','#1e4770','#143452']);
  platform(300,780,.7,t);boat(800,1010,1.5,t);
  const sh=WS(49);for(let i=0;i<3;i++){const d=t-(sh+i*.28);if(d>0&&d<.35){x.fillStyle='rgba(255,220,120,'+(1-d/.35)+')';x.beginPath();x.arc(420+d*300,840,34*(1-d/.35),0,7);x.fill();line(420,840,420+d*1900,840-d*40,'rgba(255,230,160,.9)',5)}}
  x.save();x.translate(950,1160);circ(0,0,26,'#ff4d3d','#fff',5);line(0,-26,0,-90,'#fff',6);x.restore();
  txt('UYARI ATEŞİ',540,330,130,'#fff',{st:'#000',sw:20,a:ez(seg(t,sh,sh+.3))})}},
{w:55,tr:'diag',d:(t,u)=>{cam(u,1,1.08,0,0,0,0);bgGrad('#e8dcc0','#bfae84');halftone(900,300,520,'#5b4720',.12,34);
  const R=eo(seg(t,WS(55),WS(55)+1.3));
  // kıyı, 3 mil dairesi, platform dışarıda
  x.fillStyle='#7bb0d6';x.fillRect(0,640,W0,1280);x.fillStyle='#c9b783';x.beginPath();x.moveTo(0,0);x.lineTo(310,0);x.quadraticCurveTo(250,420,340,720);x.lineTo(0,860);x.closePath();x.fill();
  x.save();x.setLineDash([16,12]);circ(150,620,520*R,0,'#b3261e',9);x.restore();txt('3 MİL',470,500,66,'#b3261e',{a:R});
  x.fillStyle='#d5c18a';
  platform(820,960,.55,t,1);txt('SEALAND',820,740,50,'#14294a',{st:'#fff',sw:10});
  txt('İNGİLİZ KARASULARININ',540,1330,66,'#14294a');txt('DIŞINDA',540,1520,150,'#b3261e',{st:'#fff',sw:16,a:ez(seg(t,WS(59),WS(59)+.35))});
  const g=eb(seg(t,WS(55),WS(55)+.5));x.save();x.translate(220,1110);x.rotate(-.35+Math.sin(t*7)*.04*(t<WS(60)?1:0));x.scale(g,g);x.fillStyle='#5a3a1c';x.fillRect(-90,-20,140,40);x.fillRect(40,-60,30,120);x.restore()}},
{w:63,tr:'wipeD',fl:1,d:(t,u)=>{cam(u,1.05,1,20,-20,0,0);sky(t,'#14090a','#5b1117');stars(t,50,9,'#ffb3a8');sea(t,1320,['#3a0f12','#2a0a0d','#1a0608']);
  platform(540,960,.85,t);
  const hx=lerp(-300,640,eo(seg(t,WS(65),WS(70))));x.save();x.translate(hx,330+Math.sin(t*3)*10);x.fillStyle='#050505';x.beginPath();x.ellipse(0,0,120,44,0,0,7);x.fill();x.fillRect(100,-8,170,14);x.fillRect(-12,-62,24,24);line(-150,-66,150,-66,'#050505',8);
  const rot=t*30;for(let i=0;i<8;i++)line(0,-66,Math.cos(rot+i)*160,-66,'#050505',4);x.restore();
  for(let i=0;i<3;i++){const hh=seg(t,WS(66)+i*.2,WS(70));line(hx-20+i*18,350,hx-20+i*18,350+hh*520,'#ddd',4);circ(hx-20+i*18,350+hh*520,16,'#111','#fff',3)}
  txt('1978',540,230,230,'#ff4d3d',{st:'#000',sw:24});txt('PARALI ASKER DARBESİ',540,400,62,'#fff',{st:'#000'})}},
{w:74,tr:'irisB',d:(t,u)=>{bgGrad('#101a33','#0a0f1d');halftone(540,960,800,'#ffb627',.1,34);
  const s=eb(seg(t,WS(74),WS(74)+.5));x.save();x.translate(540,860);x.scale(s,s);
  x.fillStyle='#ffb627';x.fillRect(-250,-230,500,60);x.fillRect(-190,-170,380,40);x.fillRect(-12,-170,24,300);x.fillRect(-170,120,340,34);
  x.rotate(.0);card(0,-30,300,220,'#fffaf0',-.04);txt('KARAR',0,-30,92,'#14294a',{rot:-.04});x.restore();
  txt('1 KARAR',540,1180,150,'#fff',{st:'#000',sw:20,a:ez(seg(t,WS(76),WS(76)+.4))});txt('= 1 ÜLKE',540,1330,150,P.acc,{st:'#000',sw:20,a:ez(seg(t,WS(78),WS(78)+.4))})}},
{w:82,tr:'wipeU',d:(t,u)=>{cam(u,1.35,1,0,0,0,0);sky(t,'#02060f','#0d2a4a');stars(t,90,11);sea(t,1250);platform(540,900,1,t);
  const f=clamp(seg(t,WS(83),WS(85)));x.save();x.translate(450,892);x.fillStyle='#fff';x.beginPath();x.arc(0,-34,11,0,7);x.fill();x.fillRect(-9,-24,18,44);x.fillRect(-9,20,7,30);x.fillRect(2,20,7,30);x.restore();
  txt('NÜFUS',540,400,100,'#fff',{st:'#000'});txt(num(f,0,1),540,570,300,P.acc,{st:'#000',sw:28});txt('KİŞİ',540,730,100,'#fff',{st:'#000'})}},
{w:87,tr:'iris',d:(t,u)=>{bgGrad('#ff4d3d','#7d0f1e');halftone(540,960,950,'#000',.2,36);
  const s=eb(seg(t,WS(87),WS(87)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();
  txt('HANGİ KONU',0,-80,110,'#7d0f1e');txt('SIRADA?',0,50,150,'#ff4d3d');x.restore();
  for(let i=0;i<3;i++)circ(380+i*70,1260+Math.sin(t*5+i)*10,18,'#fff')}}
];
setup(WORDS,SC,DUR);
boot(t=>seekMain(t,['DENİZİN ORTASINDA','BİR ÜLKE VAR',P.ink,P.acc,2.7],{fl:[]}));
