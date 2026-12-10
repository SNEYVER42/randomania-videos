P={bg1:'#f4e4a8',bg2:'#d99a3c',ink:'#14301c',acc:'#2f8f4a',acc2:'#b3261e',paper:'#fff'};
const WS=i=>WD[i].s;const GN='#2f8f4a',DG='#14301c',SD='#e8c070',RD='#b3261e';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
function dunes(t,y,col,k=1){x.fillStyle=col;x.beginPath();x.moveTo(0,1920);for(let i=0;i<=20;i++)x.lineTo(i*W0/20,y-Math.sin(i*.6+t*.1)*70*k-Math.sin(i*1.7)*30);x.lineTo(W0,1920);x.closePath();x.fill()}
function sapling(cx,cy,s,k=1){x.save();x.translate(cx,cy);x.scale(s*k,s*k);x.fillStyle='#6a4a22';x.fillRect(-5,-40,10,50);x.fillStyle=GN;x.beginPath();x.arc(0,-60,34,0,7);x.arc(-24,-38,24,0,7);x.arc(24,-38,24,0,7);x.fill();x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#ffd98a','#d98a2a');sun(820,320,100,'#fff3a0',t);dunes(t,1250,'#e8b050');dunes(t,1400,'#c98a30',.7);
  const e=eb(seg(t,WS(3),WS(5)));for(let i=0;i<9;i++){const k=clamp(eo(seg(t,WS(7),WS(9)))*10-i);sapling(80+i*115,1330+Math.sin(i)*30,1.5,k)}
  txt('AFRİKA',540,600,190,DG,{st:'#fff8e0',sw:20,a:ez(seg(t,WS(0),WS(1)))});txt('DUVAR ÖRÜYOR',540,770,130,GN,{st:'#fff8e0',sw:16,a:ez(seg(t,WS(3),WS(5)))})}},
{w:6,tr:'wipeD',d:(t,u)=>{bgGrad('#2a2a30','#14141a');cam(u,1,1.05,0,0,0,0);
  const k=eo(seg(t,WS(7),WS(9)));x.fillStyle='#7a7a82';for(let r=0;r<6;r++)for(let i=0;i<8;i++){x.save();x.globalAlpha=1-k;x.fillRect(110+i*110-(r%2)*50,1000+r*70,100,60);x.restore()}
  for(let i=0;i<8;i++)sapling(150+i*110,1250+Math.sin(i)*20,2.2,clamp(k*3-i*.2));txt('TAŞTAN DEĞİL',540,330,150,'#fff',{a:ez(seg(t,WS(6),WS(8)))});txt('AĞAÇLARDAN',540,500,170,'#7aff9a',{st:'#14141a',sw:20,a:ez(seg(t,WS(9),WS(9)+.4))})}},
{w:10,tr:'iris',d:(t,u)=>{view(14,12,8.5);bgGrad('#f4e4a8','#d99a3c');grid(80,'#8a5a10',.1);land('#fff8e0','#8a5a10',['af'],4);
  const a=pr(-16.5,14.7),b=pr(38,15.5);const e=eo(seg(t,WS(17),WS(23)));line(a[0],a[1],lerp(a[0],b[0],e),lerp(a[1],b[1],e),GN,22,[1,0]);for(let i=0;i<14;i++){if(i/14<e)sapling(lerp(a[0],b[0],i/14),lerp(a[1],b[1],i/14)-30,.7)}
  pin(-16.5,14.7,'ATLANTİK',eb(seg(t,WS(17),WS(18))),'#1a5aa0',44);pin(38,15.5,'KIZILDENİZ',eb(seg(t,WS(19),WS(20))),'#1a5aa0',44);
  txt(String(Math.round(lerp(2000,2007,eo(seg(t,WS(13),WS(15)))))),540,330,260,DG,{st:'#fff8e0',sw:20});txt('~'+num(seg(t,WS(21),WS(23)),0,8000).replace(/\B(?=(\d{3})+$)/g,'.')+' KM',540,500,120,GN,{st:'#fff8e0',sw:14})}},
{w:24,tr:'bars',d:(t,u)=>{bgGrad('#14301c','#2f8f4a');cam(u,1,1.05,0,0,0,0);
  const k=eo(seg(t,WS(25),WS(30)));txt('2030',540,360,260,'#fff',{st:DG,sw:22,a:ez(seg(t,WS(25),WS(27)))});txt(num(k,0,100)+' MİLYON',540,620,170,'#ffd23c',{st:DG,sw:18});txt('HEKTAR TOPRAK',540,780,100,'#fff',{a:ez(seg(t,WS(30),WS(31)))});
  const g=12,sz=72;for(let i=0;i<g*7;i++){const px=100+(i%g)*80,py=1000+Math.floor(i/g)*80;const on=i/(g*7)<k;x.fillStyle=on?'#7aff9a':'#3a5a40';x.fillRect(px,py,sz,sz)}txt('YENİDEN CANLANDIR',540,1620,70,'#fff',{a:ez(seg(t,WS(34),WS(35)))})}},
{w:36,tr:'irisT',d:(t,u)=>{bgGrad('#2a2a30','#14141a');cam(u,1.05,1,0,0,0,0);
  txt('AMA ZOR',540,330,200,'#fff',{st:'#000',sw:20,a:ez(seg(t,WS(36),WS(37)))});
  const e=eo(seg(t,WS(40),WS(49)));x.save();x.translate(540,1000);x.fillStyle='rgba(255,255,255,.1)';x.beginPath();x.arc(0,0,300,0,7);x.fill();x.fillStyle=GN;x.beginPath();x.moveTo(0,0);x.arc(0,0,300,-Math.PI/2,-Math.PI/2+e*.04*Math.PI*2);x.fill();x.strokeStyle='#fff';x.lineWidth=6;x.beginPath();x.arc(0,0,300,0,7);x.stroke();txt('%'+num(e,0,4),0,10,200,'#fff');x.restore();txt('BM 2020 RAPORU: RESMÎ İLERLEME',540,1450,56,'#ffd23c',{a:ez(seg(t,WS(43),WS(46)))})}},
{w:50,tr:'wipeL',d:(t,u)=>{bgGrad('#14301c','#2f8f4a');cam(u,1.05,1,0,0,0,0);
  const e=eo(seg(t,WS(52),WS(54)));x.save();x.translate(540,1000);x.fillStyle='rgba(255,255,255,.12)';x.beginPath();x.arc(0,0,300,0,7);x.fill();x.fillStyle='#7aff9a';x.beginPath();x.moveTo(0,0);x.arc(0,0,300,-Math.PI/2,-Math.PI/2+e*.18*Math.PI*2);x.fill();x.strokeStyle='#fff';x.lineWidth=6;x.beginPath();x.arc(0,0,300,0,7);x.stroke();txt('%'+num(e,0,18),0,10,200,'#fff');x.restore();
  txt('GENİŞ SAYIMLA',540,330,120,'#fff',{a:ez(seg(t,WS(50),WS(51)))});txt('RESMÎ %4 • GENİŞ %18',540,1450,70,'#ffd23c',{a:ez(seg(t,WS(52),WS(54)))})}},
{w:55,tr:'diag',d:(t,u)=>{bgGrad('#e8d9a0','#c9a050');halftone(540,900,900,'#5a3a10',.1,34);cam(u,1.05,1,0,0,0,0);
  const L=['TARLALAR','OTLAKLAR','SU HAVZALARI'];L.forEach((s,i)=>{const k=eb(seg(t,WS(62)+i*.9,WS(62)+i*.9+.4));tiltCard(s,540,520+i*270,780,200,['#f4ecd0','#d9ecc9','#cfe6f8'][i],DG,(i-1)*.03,90,k)});
  txt('DÜZ BİR SIRA DEĞİL',540,300,100,DG,{st:'#fff8e0',sw:14,a:ez(seg(t,WS(55),WS(58)))});txt('ÇÖL İLERLİYOR',540,1430,80,RD,{a:ez(seg(t,WS(66),WS(67)))})}},
{w:68,tr:'irisB',fl:1,d:(t,u)=>{bgGrad('#ffd98a','#d98a2a');cam(u,1.05,1,0,0,0,0);dunes(t,1250,'#e8b050');dunes(t,1420,'#c98a30',.7);
  const k=eo(seg(t,WS(69),WS(73)));for(let i=0;i<9;i++)sapling(100+i*110,1330+Math.sin(i)*30,1.5+k*.8,clamp(k*3-i*.15));
  txt('AMA SABIRLA',540,330,150,DG,{st:'#fff8e0',sw:18,a:ez(seg(t,WS(68),WS(69)))});txt('AĞAÇ DİKENLER',540,500,130,GN,{st:'#fff8e0',sw:16,a:ez(seg(t,WS(70),WS(71)))});txt('DE VAR',540,640,130,DG,{a:ez(seg(t,WS(72),WS(73)))})}},
{w:74,tr:'iris',d:(t,u)=>CTA(t,76,'#f4e4a8','#d99a3c',DG,GN)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['AĞAÇTAN','DUVAR',P.ink,GN,2.8],{fl:[],vig:.25,grain:.04}));
