P={bg1:'#e8d9a0',bg2:'#8a6a2a',ink:'#2a1a08',acc:'#2a7a4a',acc2:'#1a5aa0',paper:'#f4ecd0'};
const WS=i=>WD[i].s;const GR='#2a7a4a',BLU='#1a5aa0',SD='#e8c878',DK='#2a1a08',RDD='#b3261e';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
const NILE=[[30.5,31.2],[31.3,29.5],[32.5,25.7],[32.7,22],[31.5,18.5],[32.5,15.6],[32.6,13],[31.5,9.5],[32,4.5],[33.2,2],[32.4,0.3],[31.8,-1.2]];
const BLUEN=[[32.5,15.6],[33.9,13.5],[35.4,11.5],[37.3,11.6],[37.3,12]];
function nile(e,col,w){route(NILE,e,col,w,[1,0])}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.12,0,0,0,0);view(32,12,9);bgGrad('#f0dc9a','#c9a050');grid(80,'#8a6a2a',.12);land('#e8c878','#8a6a2a',['af','eu'],4);nile(eo(seg(t,.2,WS(8))),'#1a8ac0',14);
  pin(31.8,-1.2,'?',eb(seg(t,WS(4),WS(5)+.3)),RDD,70);txt('BİNLERCE YIL ARANDI',540,420,76,RDD,{a:ez(seg(t,WS(5),WS(7)))})}},
{w:9,tr:'iris',d:(t,u)=>{paper('#efe3c6','#d9c79b');cam(u,1,1.06,0,0,0,0);
  const y=Math.round(lerp(1800,1858,eo(seg(t,WS(10),WS(14)))));txt(String(y),540,330,300,DK,{st:'#f4ecd0',sw:20});
  tiltCard('JOHN SPEKE',540,760,720,300,'#fffaf0',DK,-.03,100,eb(seg(t,WS(15),WS(18))));person(300,1400,3,DK,0);
  x.save();x.translate(760,1200);x.fillStyle='#1a8ac0';x.beginPath();x.ellipse(0,0,260,120,0,0,7);x.fill();wave(1200,10,'rgba(255,255,255,.35)',t,1.4,200);x.restore();txt('VICTORIA GÖLÜ',760,1320,50,DK,{a:ez(seg(t,WS(19),WS(21)))});txt('"KAYNAK BURASI"',540,1560,90,RDD,{a:ez(seg(t,WS(23),WS(25)))})}},
{w:26,tr:'wipeD',d:(t,u)=>{bgGrad('#2a1a08','#5a3a1a');cam(u,1,1.05,0,0,0,0);
  const a=eb(seg(t,WS(26),WS(28)));x.save();x.translate(300,900);x.scale(a,a);person(0,260,3.1,'#f4ecd0',0);txt('SPEKE',0,380,60,'#e8c878');x.restore();x.save();x.translate(780,900);x.scale(a,a);person(0,260,3.1,'#d99a6a',0);txt('BURTON',0,380,60,'#e8c878');x.restore();
  txt('VS',540,900,220,RDD,{st:'#fff',sw:18,sc:eb(seg(t,WS(29),WS(30)))});txt('RAKİP',540,320,150,'#fff',{st:'#000',sw:16,a:ez(seg(t,WS(26),WS(27)))});txt('BURASI DEĞİL!',540,1560,100,'#ffb43c',{a:ez(seg(t,WS(29),WS(31)))})}},
{w:32,tr:'bars',fl:1,d:(t,u)=>{bgGrad('#1a0a08','#3a1a10');cam(u,1,1.06,0,0,0,0);
  rr(540,860,820,520,24,'#f4ecd0','#7a4a12',6);txt('BÜYÜK',540,700,150,DK);txt('TARTIŞMA',540,850,180,RDD);txt('1864',540,1030,120,'#7a4a12');
  const k=seg(t,WS(40),WS(44));x.save();x.globalAlpha=ez(seg(t,WS(38),WS(40)));txt('1 GÜN ÖNCE',540,1380,100,'#fff');x.restore();stamp('AV KAZASI',540,1520,110,'#e0301e',-.05,eb(seg(t,WS(41),WS(44))));x.save();x.fillStyle='rgba(0,0,0,'+(.5*ez(seg(t,WS(44),WS(44)+.4)))+')';x.fillRect(0,0,W0,H0);x.restore()}},
{w:45,tr:'iris',d:(t,u)=>{view(31,5,7);bgGrad('#f0dc9a','#c9a050');grid(80,'#8a6a2a',.12);land('#e8c878','#8a6a2a',['af'],4);nile(1,'#1a8ac0',9);
  const e=eb(seg(t,WS(45),WS(46)));pin(30,-1.5,'RUANDA ORMANI',eb(seg(t,WS(53),WS(55))),GR,44);pin(37.3,11.6,'ETİYOPYA',eb(seg(t,WS(61),WS(62)+.4)),BLU,44);
  txt('BUGÜN HÂLÂ',540,300,120,DK,{st:'#f4ecd0',sw:14,a:e});txt('TARTIŞMALI',540,430,170,RDD,{st:'#f4ecd0',sw:18,a:ez(seg(t,WS(47),WS(48)))})}},
{w:49,tr:'wipeL',d:(t,u)=>{bgGrad('#14301c','#2a7a4a');cam(u,1.05,1,0,0,0,0);
  const L=eo(seg(t,WS(49),WS(56)));x.save();x.fillStyle='#e8d6a8';x.fillRect(80,620,920,90);x.fillStyle='#1a8ac0';x.fillRect(80,620,920*L,90);x.restore();txt('NİL: ~6.650 KM',540,520,90,'#fff');
  for(let i=0;i<8;i++){const px=140+i*110;tree(px,1000+(i%2)*60,1.6,'#1f6a3a')}txt('RUANDA ORMANI',540,1300,100,'#ffd23c',{st:'#14301c',sw:14,a:ez(seg(t,WS(53),WS(55)))});txt('UZUNLUĞA GÖRE',540,330,100,'#fff',{a:ez(seg(t,WS(49),WS(51)))})}},
{w:57,tr:'diag',d:(t,u)=>{bgGrad('#0a2a5a','#1a5aa0');cam(u,1,1.06,0,0,0,0);
  const e=eo(seg(t,WS(58),WS(62)));x.save();x.translate(540,980);x.beginPath();x.arc(0,0,320,0,7);x.fillStyle='rgba(255,255,255,.12)';x.fill();x.fillStyle='#3a9ae0';x.beginPath();x.moveTo(0,0);x.arc(0,0,320,-Math.PI/2,-Math.PI/2+e*Math.PI*1.2,false);x.fill();x.strokeStyle='#fff';x.lineWidth=6;x.beginPath();x.arc(0,0,320,0,7);x.stroke();txt('%50+',0,10,150,'#fff');x.restore();
  txt('SUYUN YARISINDAN FAZLASI',540,330,70,'#fff');txt('MAVİ NİL',540,500,160,'#9ad8ff',{st:'#0a2a5a',sw:18,a:ez(seg(t,WS(62),WS(63)))});txt('ETİYOPYA',540,1500,100,'#fff',{a:ez(seg(t,WS(61),WS(62)))})}},
{w:65,tr:'irisB',d:(t,u)=>{paper('#efe3c6','#d9c79b');cam(u,1.05,1,0,0,0,0);
  const q=['KAYNAK =','EN UZAK NOKTA?','EN ÇOK SU?'];q.forEach((s,i)=>{const k=eb(seg(t,WS(65)+i*1.1,WS(65)+i*1.1+.5));tiltCard(s,540,520+i*330,820,230,i==0?'#fffaf0':(i==1?'#d9ecc9':'#cfe6f8'),i==0?DK:(i==1?GR:BLU),(i-1)*.03,86,k)});
  txt('HANGİ SORU?',540,1470,110,RDD,{a:ez(seg(t,WS(68),WS(71)))})}},
{w:72,tr:'iris',d:(t,u)=>CTA(t,74,'#e8d9a0','#8a6a2a',DK,GR)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['NİL\'İN','KAYNAĞI NEREDE?',P.ink,RDD,2.8],{fl:[],vig:.25,grain:.04}));
