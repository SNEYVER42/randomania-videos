P={bg1:'#e9d9b4',bg2:'#c9b07a',ink:'#2a1b0c',acc:'#c0392b',acc2:'#1c4e6b',paper:'#e9d9b4'};
const WS=i=>WD[i].s;const INK='#2a1b0c',RD='#c0392b',BL='#1c4e6b',GD='#d19a2a';
function collage(c1,c2,t){paper(c1,c2);halftone(120,300,520,'#000',.16,30);halftone(980,1650,560,'#c0392b',.16,30);x.save();x.globalAlpha=.5;x.fillStyle='#fff';x.beginPath();x.moveTo(0,0);for(let i=0;i<=W0;i+=40)x.lineTo(i,30+((i*7)%23));x.lineTo(W0,0);x.fill();x.restore()}
function flame(cx,cy,s,t,i=0){x.save();x.translate(cx,cy);x.scale(s,s);const w=Math.sin(t*9+i)*10;['#c0392b','#f08a24','#ffd25a'].forEach((c,k)=>{x.fillStyle=c;const q=1-k*.28;x.beginPath();x.moveTo(-50*q,0);x.quadraticCurveTo(-60*q+w,-70*q,w*.5,-150*q-Math.sin(t*7+i+k)*10);x.quadraticCurveTo(60*q+w,-70*q,50*q,0);x.closePath();x.fill()});x.restore()}
function book(cx,cy,w,h,col,rot=0){x.save();x.translate(cx,cy);x.rotate(rot);x.fillStyle=col;x.fillRect(-w/2,-h/2,w,h);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(-w/2+8,-h/2,8,h);x.fillStyle='#f4e8c8';x.fillRect(w/2-6,-h/2+4,10,h-8);x.restore()}
function scroll(cx,cy,w,col='#f4e8c8'){x.fillStyle=col;x.fillRect(cx-w/2,cy-26,w,52);circ(cx-w/2,cy,32,'#d7bd86',INK,4);circ(cx+w/2,cy,32,'#d7bd86',INK,4)}
function pillar(cx,y0,h,col='#e8dcc0'){x.fillStyle=col;x.fillRect(cx-46,y0,92,h);x.fillRect(cx-66,y0-30,132,30);x.fillRect(cx-66,y0+h,132,30);x.strokeStyle='rgba(0,0,0,.18)';x.lineWidth=4;for(let i=-2;i<=2;i++){x.beginPath();x.moveTo(cx+i*18,y0+6);x.lineTo(cx+i*18,y0+h-6);x.stroke()}}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);collage('#e9d9b4','#c9b07a',t);
  for(let i=0;i<9;i++)book(240+i*74,1040,66,230+((i*37)%60),['#7a2a1a','#1c4e6b','#2f6b3a','#d19a2a'][i%4],0);
  for(let i=0;i<3;i++)flame(300+i*240,1000,1.5,t,i);
  stamp('YANLIŞ',540,640,230,RD,-.1,eb(seg(t,WS(8),WS(10)+.1)))}},
{w:11,tr:'wipeD',d:(t,u)=>{collage('#dfe9ee','#a9c4d1',t);cam(u,1,1.06,30,-30,0,0);
  wave(1300,20,'#1c4e6b',t,1.4,200);wave(1400,26,'#133850',t*1.2+2,1.7,170);
  const sx=lerp(-300,420,eo(seg(t,WS(15),WS(18))));x.save();x.translate(sx,1200);x.fillStyle='#5a3a1c';x.beginPath();x.moveTo(-180,0);x.lineTo(200,0);x.lineTo(150,70);x.lineTo(-140,70);x.fill();x.fillStyle='#e9d9b4';x.fillRect(-10,-300,6,300);x.beginPath();x.moveTo(-4,-290);x.lineTo(150,-170);x.lineTo(-4,-60);x.fill();x.restore();
  const k=seg(t,WS(19),WS(24));for(let i=0;i<5;i++){const e=clamp(k*5-i);if(e>0)book(lerp(sx+40,780,e),lerp(1130,700,e)-Math.sin(e*3.14)*160,70,90,['#7a2a1a','#1c4e6b','#2f6b3a','#d19a2a','#6a2a8a'][i],e*6)}
  pillar(820,420,480);pillar(940,420,480);x.fillStyle='#e8dcc0';x.fillRect(740,360,300,70);
  txt('KOPYALANIR',540,300,120,INK,{st:'#e9d9b4',sw:14,a:ez(seg(t,WS(20),WS(21)))});stamp('KOPYA',320,1000,70,RD,-.1,eb(seg(t,WS(21),WS(21)+.4)))}},
{w:25,tr:'iris',d:(t,u)=>{bgGrad('#f0e2b8','#e0c98a');cam(u,1,1.05,0,0,0,0);
  const sc=500,cx=540,cy=980;circ(cx,cy,sc,'#7fb4d6',INK,6);circ(cx,cy,sc*.9,0,'rgba(0,0,0,.12)',3);land('#8ab36a',0,null,2);
  const ang=eo(seg(t,WS(27),WS(33)));for(let i=-6;i<=6;i++)line(cx-i*70-300,0,cx-i*70-300+ang*0,cy-380,'rgba(255,200,40,.5)',6);
  line(cx-60,cy-sc,cx-60,cy-sc-120,INK,10);line(cx+240,cy-sc+110,cx+240+30,cy-sc-10,INK,10);
  x.save();x.strokeStyle=RD;x.lineWidth=7;x.beginPath();x.arc(cx,cy,60+ang*60,-1.57,-1.57+.14*ang*8);x.stroke();x.restore();
  line(cx-60,cy-sc,cx,cy,'rgba(0,0,0,.3)',4,[10,8]);line(cx+270,cy-sc+100,cx,cy,'rgba(0,0,0,.3)',4,[10,8]);
  txt('ERATOSTHENES',540,260,100,INK,{st:'#f0e2b8',sw:12});txt('BİR DEĞNEĞİN GÖLGESİ → DÜNYANIN ÇEVRESİ',540,370,44,RD,{a:ez(seg(t,WS(31),WS(32)))});
  txt(num(seg(t,WS(31),WS(33)+.8),0,40,0)+' bin km',540,1580,60,'rgba(0,0,0,0)')}},
{w:34,tr:'wipeL',d:(t,u)=>{collage('#d9cdb4','#a9966d',t);cam(u,1.05,1,0,0,0,0);
  pillar(250,700,520,'#e8dcc0');pillar(540,700,520,'#e8dcc0');
  x.fillStyle='#e8dcc0';x.save();x.translate(830,1220);x.rotate(.5*ez(seg(t,WS(34),WS(36)+.5)));pillar(0,-520,520);x.restore();
  line(520,700,560,980,'#000',6);line(540,780,500,1020,'#000',5);
  txt('İŞLER',540,320,200,INK,{st:'#d9cdb4',sw:20});txt('BOZULDU',540,500,200,RD,{st:'#d9cdb4',sw:20,a:ez(seg(t,WS(36),WS(36)+.3))})}},
{w:37,tr:'wipeR',fl:1,d:(t,u)=>{bgGrad('#20080a','#7a1a10');cam(u,1.15,1,0,0,0,0);halftone(540,900,900,'#ffb04a',.14,34);
  for(let i=0;i<7;i++)scroll(150+(i%2)*80+((i*130)%500),1050-Math.floor(i/2)*115,200);
  for(let i=0;i<6;i++)flame(130+i*160,1100,1.6+.5*Math.sin(i),t,i);glow(540,950,700,'rgba(255,150,40,A)',.35);
  txt('YANGIN',540,330,240,'#ffe0a6',{st:'#20080a',sw:24});txt('M.Ö. 48 · JULIUS CAESAR',540,490,54,'#fff')}},
{w:49,tr:'bars',d:(t,u)=>{collage('#e9d9b4','#c9b07a',t);
  const k1=seg(t,WS(49),WS(50)+.3),k2=seg(t,WS(51),WS(54));
  for(let i=0;i<5;i++){const h=300*(1-.8*ez(k1))*(1-i*.12);rr(150+i*50,720-h/2+40,120,h,10,GD,INK,4)}
  txt('BÜTÇE',270,300,100,INK);const sx=lerp(0,-1,0);arrow(600,820,430,820,RD,0);
  for(let i=0;i<4;i++){const px=lerp(600+i*70,1300,ez(k2));person(px,1250,1.9,INK,t*5+i)}txt('BİLGİNLER',700,980,80,BL);
  txt('YÜZYILLAR',540,1560,170,'rgba(42,27,12,'+(.2+.8*ez(seg(t,WS(55),WS(56))))+')')}},
{w:57,tr:'irisB',d:(t,u)=>{bgGrad('#07090f','#14202e');cam(u,1,1.12,0,0,0,0);const f=1-ez(seg(t,WS(57),WS(59)+.6));
  glow(540,820,820*(.25+.75*f),'rgba(255,190,90,A)',.45*f+.05);pillar(250,520,640,'#1a2230');pillar(830,520,640,'#1a2230');
  rr(540,1230,70,330,14,'#e9d9b4');line(540,1050,540,1070,'#000',4);flame(540,1070,.4+.9*f,t);
  txt('SESSİZCE',540,330,170,'#e9d9b4',{a:.4+.6*f});txt('SÖNDÜ',540,490,170,RD,{a:.4+.6*f})}},
{w:60,tr:'wipeD',d:(t,u)=>{collage('#e9d9b4','#c9b07a',t);const a=eb(seg(t,WS(60),WS(62)));
  tiltCard('ALEV',300,760,420,600,'#fffaf0',INK,-.06,130,a);const k=ez(seg(t,WS(63),WS(63)+.3));if(k>0){x.save();x.translate(300,760);x.rotate(-.06);line(-200,-250,200,250,RD,24*k);line(200,-250,-200,250,RD,24*k);x.restore()}
  tiltCard('İLGİSİZLİK',780,1120,420,600,INK,'#e9d9b4',.05,74,eb(seg(t,WS(64),WS(64)+.4)));x.save();x.globalAlpha=ez(seg(t,WS(64),WS(65)));stamp('GERÇEK SEBEP',780,1500,50,RD,.05,1);x.restore()}},
{w:66,tr:'iris',d:(t,u)=>{bgGrad(RD,'#5a0f0a');halftone(540,960,900,'#000',.2,36);const s=eb(seg(t,WS(66),WS(66)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,'#5a0f0a');txt('SIRADA?',0,50,150,RD);x.restore()}}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['KÜTÜPHANE','TEK YANGINDA YANMADI',INK,RD,2.8],{fl:[],vig:.4,grain:.1}));
