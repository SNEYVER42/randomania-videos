P={bg1:'#0a1a1a',bg2:'#173a36',ink:'#fff',acc:'#e8a33c',acc2:'#7ae0c8',paper:'#f4ecd8'};
const WS=i=>WD[i].s;const AM='#e8a33c',MT='#7ae0c8';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#fff',.08,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
const LET=['Ǯ','ʔ','ʕ','Ӡ','Ꜧ','Ƣ','ʃ','ʒ','Ḣ','ĸ','Ꞌ','Ǧ','Ꜥ','Ꞓ','Ɂ','Ʒ'];
function lettersGrid(t,fade=0,n=48,seed=3){const r=rng(seed);for(let i=0;i<n;i++){const px=60+(i%6)*190,py=300+Math.floor(i/6)*190;const a=clamp(1-fade*(.6+r()*.8));x.save();x.globalAlpha=a*.85;x.translate(px+Math.sin(t+i)*6,py);x.fillStyle=i%3?MT:AM;x.font='bold 120px serif';x.textAlign='center';x.fillText(LET[i%LET.length],0,60);x.restore()}}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#0a1a1a','#173a36');lettersGrid(t,0,60,2);const e=eb(seg(t,WS(6),WS(9)));x.save();x.fillStyle='rgba(10,26,26,'+.8*e+')';x.fillRect(0,0,W0,H0);x.restore();
  txt('KÖY MUHTARIYLA',540,820,120,'#fff',{st:'#000',sw:14,a:e});txt('BİRLİKTE ÖLDÜ',540,980,150,AM,{st:'#000',sw:18,a:ez(seg(t,WS(9),WS(9)+.3))})}},
{w:10,tr:'wipeD',d:(t,u)=>{bgGrad('#f4ecd8','#d8c89c');cam(u,1,1.05,0,0,0,0);
  const k=eb(seg(t,WS(11),WS(11)+.6));txt('UBIHÇA',540,720,300,'#3a2a10',{st:'#fff',sw:20,sc:k});txt('(Ubykh)',540,900,70,'#7a5a22');
  const n=Math.round(lerp(0,84,eo(seg(t,WS(12),WS(14)+.2))));txt('~'+n,540,1190,330,'#b3261e',{st:'#fff',sw:22});txt('ÜNSÜZ SES',540,1370,100,'#3a2a10');txt('Türkçe: yaklaşık 21',540,1500,52,'#7a5a22',{a:ez(seg(t,WS(16),WS(18)))})}},
{w:20,tr:'iris',d:(t,u)=>{view(30,41,9);bgGrad('#0b3a5a','#07253a');grid(60,'#7ab0ff',.14);land('#2a4a3a','#7ae0c8',['eu','af'],3);
  const e=eb(seg(t,WS(24),WS(26)));const a=pr(27.9,40.2);x.save();x.translate(0,0);x.restore();const b=pr(28,40.1);pin(27.95,40.15,'MANYAS / BALIKESİR',e,AM,46);
  txt('HACIOSMAN KÖYÜ',540,1480,70,MT,{a:ez(seg(t,WS(27),WS(28)))});
  txt('TEVFİK ESENÇ',540,300,130,'#fff',{st:'#000',sw:14});txt('SON KONUŞAN • MUHTAR',540,430,66,AM,{a:ez(seg(t,WS(22),WS(23)))})}},
{w:30,tr:'bars',fl:1,d:(t,u)=>{bgGrad('#14081a','#2a1033');cam(u,1,1.06,0,0,0,0);
  const k=eb(seg(t,WS(30),WS(31)+.4));card(540,780,760,520,'#f4ecd8',-.02);txt('7 EKİM',540,640,150,'#3a2a10',{rot:-.02});txt(String(Math.round(lerp(1900,1992,eo(seg(t,WS(32),WS(36)))))),540,830,240,'#b3261e',{rot:-.02});
  x.save();x.globalAlpha=ez(seg(t,WS(38),WS(41)));for(let i=0;i<30;i++){const a=(i*83)%W0,b=1200+(i*47)%600;x.fillStyle=i%2?MT:AM;x.font='bold 90px serif';x.fillText(LET[i%16],a,b-ez(seg(t,WS(38),WS(41)))*220)}x.restore();txt('DÜNYADAN SİLİNDİ',540,1480,90,'#fff',{a:ez(seg(t,WS(39),WS(41)))})}},
{w:42,tr:'wipeL',d:(t,u)=>{bgGrad('#0b3a5a','#06202e');cam(u,1,1.05,0,0,0,0);
  const e=eo(seg(t,WS(43),WS(46)));txt('~'+num(e,0,7000).replace(/\B(?=(\d{3})+$)/g,'.'),540,420,280,'#fff',{st:'#06202e',sw:22});txt('DİL VAR',540,610,110,MT);
  const n=70,r=rng(9);const half=ez(seg(t,WS(51),WS(54)));for(let i=0;i<n;i++){const px=80+(i%10)*92,py=860+Math.floor(i/10)*92;const dead=i%2==1&&half>(i/n);x.save();x.globalAlpha=dead?clamp(1-(half*2-i/n)):1;circ(px,py,30,dead?'#444':MT);x.restore()}
  txt('YÜZYIL SONUNA KADAR',540,1330,56,AM,{a:ez(seg(t,WS(51),WS(52)))});txt('YARISI KAYBOLABİLİR',540,1420,76,'#fff',{a:ez(seg(t,WS(54),WS(55)))})}},
{w:56,tr:'irisB',d:(t,u)=>{bgGrad('#173a36','#0a1a1a');cam(u,1.1,1,0,0,0,0);
  const e=eo(seg(t,WS(59),WS(65)));circ(540,900,260,'rgba(122,224,200,.12)',MT,6);for(let i=0;i<5;i++){const a=i/5*6.28+t*.4;x.save();x.globalAlpha=1-e*.9*(i%2);x.font='bold 100px serif';x.fillStyle=AM;x.textAlign='center';x.fillText(LET[i],540+Math.cos(a)*190,920+Math.sin(a)*190);x.restore()}
  x.save();x.globalAlpha=.5*(1-e);txt('🧠',540,900,200,'#fff');x.restore();txt('DİL = DÜŞÜNME BİÇİMİ',540,330,76,'#fff',{a:ez(seg(t,WS(56),WS(57)))});txt('BİR DÜNYA DA',540,1250,130,AM,{a:ez(seg(t,WS(62),WS(63)))});txt('KAYBOLUR',540,1390,130,'#fff',{a:ez(seg(t,WS(64),WS(65)))})}},
{w:66,tr:'iris',d:(t,u)=>CTA(t,68,'#0b3a5a','#06202e','#06202e',AM)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['DİL','ÖLDÜ',P.ink,AM,2.8],{fl:[],vig:.3,grain:.05}));
