P={bg1:'#0b3a6a',bg2:'#1f78b8',ink:'#fff',acc:'#ffd22e',acc2:'#ff6a3d',paper:'#fff'};
const WS=i=>WD[i].s;const YL='#ffd22e',OR='#ff8a1e';
function duck(cx,cy,s,t,rot=0,col=YL){x.save();x.translate(cx,cy+Math.sin(t*3+cx)*5);x.rotate(rot+Math.sin(t*2+cx)*.06);x.scale(s,s);x.fillStyle=col;x.beginPath();x.ellipse(0,10,70,50,0,0,7);x.fill();x.beginPath();x.arc(50,-34,36,0,7);x.fill();x.fillStyle=OR;x.beginPath();x.moveTo(78,-34);x.lineTo(112,-26);x.lineTo(78,-14);x.fill();x.fillStyle='#000';x.beginPath();x.arc(58,-44,6,0,7);x.fill();x.fillStyle='rgba(0,0,0,.12)';x.beginPath();x.ellipse(-10,14,36,26,.3,0,7);x.fill();x.restore()}
function toy(k,cx,cy,s,t,rot=0){if(k==0)return duck(cx,cy,s,t,rot);x.save();x.translate(cx,cy+Math.sin(t*3+cx)*5);x.rotate(rot);x.scale(s,s);const c=['','#e03a3a','#2f7fe0','#34b050'][k];x.fillStyle=c;if(k==1){x.beginPath();x.ellipse(0,0,64,40,0,0,7);x.fill();x.fillStyle='#8a1d1d';x.fillRect(46,-10,50,30);x.beginPath();x.arc(-40,-30,24,0,7);x.arc(40,-30,24,0,7);x.fill()}else if(k==2){x.beginPath();x.ellipse(0,0,70,44,0,3.14,0);x.fill();x.fillRect(-70,0,140,10);x.beginPath();x.arc(82,-10,24,0,7);x.fill();x.fillStyle='#1b4f94';for(let i=0;i<3;i++){x.beginPath();x.arc(-30+i*30,-20,14,0,7);x.fill()}}else{x.beginPath();x.ellipse(0,0,56,44,0,0,7);x.fill();x.beginPath();x.arc(-26,-46,20,0,7);x.arc(26,-46,20,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(-26,-46,9,0,7);x.arc(26,-46,9,0,7);x.fill()}x.restore()}
function oceanBG(t,c1='#0b3a6a',c2='#1f78b8'){bgGrad(c1,c2);wave(900,18,'rgba(255,255,255,.07)',t,1,240);}
function rain(t,n=60){x.save();x.strokeStyle='rgba(255,255,255,.4)';x.lineWidth=3;const r=rng(5);for(let i=0;i<n;i++){const a=(r()*W0+t*120*r())%W0,b=((r()*H0)+t*1400)%H0;x.beginPath();x.moveTo(a,b);x.lineTo(a-26,b+80);x.stroke()}x.restore()}
function cship(cx,cy,s,t,tilt){x.save();x.translate(cx,cy);x.rotate(tilt);x.scale(s,s);x.fillStyle='#22262e';x.beginPath();x.moveTo(-420,0);x.lineTo(460,0);x.lineTo(380,100);x.lineTo(-340,100);x.fill();const cs=['#d94a3a','#2f7fe0','#e8b030','#35a05a'];for(let r=0;r<3;r++)for(let i=0;i<7-r;i++){x.fillStyle=cs[(i+r*2)%4];x.fillRect(-380+i*112+r*50,-70-r*66,106,62)}x.fillStyle='#fff';x.fillRect(240,-250,120,250);x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#07101f','#18344f');rain(t,80);
  const tilt=Math.sin(t*1.8)*.12;x.save();wave(1220+Math.sin(t*2)*20,36,'#0b2a4a',t*1.7,2,150);x.restore();cship(540,1100,.9,t,tilt);
  const k=seg(t,WS(11),WS(15));for(let i=0;i<4;i++){const q=clamp(k*1.4-i*.18);if(q>0){x.save();x.translate(790+i*70-q*60,1000+q*q*420);x.rotate(q*2);x.fillStyle=['#d94a3a','#2f7fe0','#e8b030','#35a05a'][i];x.fillRect(-52,-30,104,60);x.restore()}}
  wave(1300,30,'#0b2a4a',t*2,2.4,120)}},
{w:16,tr:'wipeD',d:(t,u)=>{oceanBG(t);cam(u,1,1.06,0,0,0,0);txt(num(seg(t,WS(18),WS(22)+.4),0,28800),540,330,260,YL,{st:'#06284a',sw:24});txt('PLASTİK OYUNCAK',540,490,76,'#fff');
  const T=[[WS(26),0,'SARI ÖRDEK'],[WS(28),1,'KIRMIZI KUNDUZ'],[WS(30),2,'MAVİ KAPLUMBAĞA'],[WS(32),3,'YEŞİL KURBAĞA']];
  T.forEach((a,i)=>{const k=eb(seg(t,a[0],a[0]+.4));if(k>0){const cx=300+(i%2)*480,cy=850+Math.floor(i/2)*400;x.save();x.translate(cx,cy);x.scale(k,k);rr(0,0,400,330,36,'rgba(255,255,255,.14)','#fff',4);toy(a[1],0,-20,1.4,t);txt(a[2],0,115,38,'#fff');x.restore()}})}},
{w:34,tr:'iris',d:(t,u)=>{view(-170,50,7);bgGrad('#0b3a6a','#0d5a94');grid(70,'#3a98d6',.15);land('#2c4b3c','#7fd69a',['na','eu'],4);
  const e=eo(seg(t,WS(34),WS(40)));const r=route([[-175,40],[-165,46],[-152,52],[-142,57]],e,YL,10,[1,16]);duck(r[0],r[1]-10,.6,t);
  const a=pr(-175,40);circ(a[0],a[1],12,'#fff');txt('KAZA',a[0],a[1]+50,40,'#fff',{st:'#000'});if(e>.95)pin(-136,57,'SITKA / ALASKA',eb(seg(t,WS(38),WS(38)+.4)),'#ff6a3d',46);
  txt('10 AY SONRA',540,300,160,'#fff',{st:'#06284a',sw:20,a:ez(seg(t,WS(34),WS(35)))})}},
{w:41,tr:'wipeL',d:(t,u)=>{bgGrad('#bfe8ff','#6fb6e8');cam(u,1,1.1,0,0,0,0);
  for(let i=0;i<6;i++){const bx=130+(i%3)*330,by=620+Math.floor(i/3)*430;x.save();x.translate(bx,by+Math.sin(t*.8+i)*10);x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.moveTo(-110,-70);x.lineTo(40,-110);x.lineTo(130,-40);x.lineTo(110,70);x.lineTo(-30,100);x.lineTo(-130,40);x.closePath();x.fill();x.strokeStyle='#8cc8f0';x.lineWidth=5;x.stroke();x.restore();if(i<4)duck(bx,by,.8,0,.1)}
  txt('BUZA HAPSOLDU',540,300,140,'#06284a',{st:'#fff',sw:16});txt('YILLAR SONRA ÇÖZÜLDÜ',540,1500,62,'#06284a')}},
{w:52,tr:'iris',d:(t,u)=>{lerpView([-35,60,6.5],[-15,56,9],u);bgGrad('#0b3a6a','#0d5a94');grid(70,'#3a98d6',.15);land('#2c4b3c','#7fd69a',['na','eu','uk','gl'],4);
  const e=eo(seg(t,WS(52),WS(60)+.4));const r=route([[-60,72],[-45,62],[-30,60],[-15,56],[-8,54]],e,YL,10,[1,16]);duck(r[0],r[1]-10,.6,t);
  pin(-8,54,'İRLANDA / İNGİLTERE',eb(seg(t,WS(61),WS(61)+.4)),'#ff6a3d',44);
  txt(String(Math.round(lerp(1992,2007,eo(seg(t,WS(54),WS(56)+.4))))),540,300,260,'#fff',{st:'#06284a',sw:24})}},
{w:66,tr:'bars',d:(t,u)=>{bgGrad('#0b3a6a','#06284a');cam(u,1,1.06,0,0,0,0);
  for(let i=0;i<4;i++){const cx=540,cy=900,r=140+i*90;x.save();x.strokeStyle='rgba(39,224,255,'+(.7-i*.12)+')';x.lineWidth=10;x.setLineDash([40,24]);x.lineDashOffset=-t*60*(i%2?-1:1);x.beginPath();x.arc(cx,cy,r,0,Math.PI*(1.5+(i%2)*.4));x.stroke();x.restore()}
  duck(540+Math.cos(t*.8)*230,900+Math.sin(t*.8)*230,.7,t);txt('AKINTILARIN',540,300,130,'#fff',{st:'#06284a',sw:16});txt('HARİTASI',540,430,150,YL,{st:'#06284a',sw:16,a:ez(seg(t,WS(73),WS(73)+.3))});
  txt('BİLİM İNSANLARI',540,1500,66,'#fff',{a:ez(seg(t,WS(66),WS(67)))})}},
{w:75,tr:'wipeD',d:(t,u)=>{bgGrad(YL,'#ff8a1e');halftone(540,900,900,'#000',.14,36);cam(u,1.05,1,0,0,0,0);
  tiltCard('KAZA',300,720,400,520,'#fffaf0','#06284a',-.06,140,eb(seg(t,WS(75),WS(75)+.4)));tiltCard('DENEY',790,1130,400,520,'#06284a',YL,.06,140,eb(seg(t,WS(79),WS(79)+.4)));arrow(420,900,640,1010,'#b3001a',14);
  duck(190,1420,1.2,t);duck(890,500,1,t+1)}},
{w:82,tr:'iris',d:(t,u)=>{bgGrad('#ff8a1e','#c0420a');halftone(540,960,950,'#000',.2,36);const s=eb(seg(t,WS(82),WS(82)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,'#06284a');txt('SIRADA?',0,50,150,OR);x.restore();duck(200,1350,1.3,t);duck(880,1350,1.3,t+2)}}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['28.800 ÖRDEK','OKYANUSA DÖKÜLDÜ','#fff',YL,2.8],{fl:[]}));
