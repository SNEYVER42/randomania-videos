P={bg1:'#0a2a2f',bg2:'#10464d',ink:'#fff',acc:'#e8b44a',acc2:'#ff6a3d',paper:'#efe3c6'};
const WS=i=>WD[i].s;const BR='#e8b44a',TL='#0a2a2f';
function rails(t,y,sp=300){x.save();x.fillStyle='#161616';x.fillRect(0,y,W0,34);x.fillStyle='#8a7550';for(let i=-1;i<12;i++){const a=((i*110+t*sp)%1300)-110;x.fillRect(a,y-12,26,58)}x.restore()}
function train(cx,cy,s,t){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#1a1d22';x.fillRect(-200,-60,260,110);x.fillRect(-170,-130,120,70);x.fillStyle='#e8b44a';x.fillRect(-160,-120,100,24);x.fillStyle='#2a2f38';x.fillRect(60,-30,240,80);x.fillRect(320,-30,240,80);for(const w of[-150,-60,40,120,230,330,440]){circ(w,60,26,'#0d0d0d','#777',5)}x.fillStyle='#1a1d22';x.fillRect(-120,-190,34,70);x.restore();
 for(let i=0;i<5;i++){circ(cx-200*s-i*50-((t*60)%50),cy-190*s-i*28,24+i*8,'rgba(255,255,255,'+(.4-i*.07)+')')}}
const CITY=[[-122,38,'SF'],[-118,34,'LA'],[-112,40,'SLC'],[-105,40,'DEN'],[-97,33,'DAL'],[-90,38,'STL'],[-87,42,'CHI'],[-84,34,'ATL'],[-80,40,'PİT'],[-77,39,'WAS'],[-74,41,'NYC'],[-71,42,'BOS']];
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.12,0,0,0,0);bgGrad('#0a2a2f','#10464d');grid(70,'#1f6a72',.3);
  const tm=[[8,15],[12,40],[9,5],[11,20]];for(let i=0;i<4;i++){const cx=250+(i%2)*580,cy=720+Math.floor(i/2)*520;const jit=Math.floor(t*5+i*3);const h=(tm[i][0]+(jit%3))%12,m=(tm[i][1]+jit*7)%60;clock(cx,cy,190,h,m,'#fff','rgba(255,255,255,.07)',BR)}
  txt('?',540,960,320,'rgba(232,180,74,.18)')}},
{w:11,tr:'wipeD',d:(t,u)=>{bgGrad('#ffe9a8','#ffb347');cam(u,1,1.06,0,0,0,0);
  x.fillStyle='#1a3550';x.fillRect(540,0,540,H0);sun(270,420,110,'#fff3b0',t);circ(810,380,70,'#cfe6ff');txt('ÖĞLE',270,780,130,'#7a3b00',{st:'#fff',sw:12});txt('SABAH',810,780,130,'#fff');
  person(270,1330,2.4,'#1a1100',t*4);person(810,1330,2.4,'#fff',t*4);
  clock(270,1050,120,12,0,'#7a3b00','rgba(255,255,255,.5)',RED());clock(810,1050,120,9,0,'#fff','rgba(255,255,255,.08)',BR);line(540,0,540,H0,'#fff',8)}},
{w:20,tr:'iris',d:(t,u)=>{bgGrad('#0a2a2f','#10464d');view(-96,38,17);land('#1b5c63','#4fb3bd',['na'],4);
  CITY.forEach((c,i)=>{const k=eb(seg(t,WS(21)+i*.12,WS(21)+i*.12+.4));const p=pr(c[0],c[1]);if(k>0){circ(p[0],p[1],14*k,BR,'#000',3);const jit=Math.floor(t*3+i);const hh=11+((jit+i)%3),mm=(i*13+jit*17)%60;txt(hh+':'+String(mm).padStart(2,'0'),p[0],p[1]-38,38*k,'#fff',{st:'#000'});}});
  pill('HER ŞEHRİN KENDİ ÖĞLESİ',540,260,60,BR,TL,eb(seg(t,WS(27),WS(27)+.4)))}},
{w:30,tr:'wipeL',d:(t,u)=>{bgGrad('#171a22','#2a3140');rails(t,1220);train(300+Math.sin(u*3)*30+u*220,1130,1.2,t);
  const n=Math.round(lerp(0,300,eo(seg(t,WS(30),WS(32)+.6))));txt('YÜZLERCE',540,300,150,'#fff',{st:'#000'});txt('YEREL SAAT',540,440,120,BR);
  for(let i=0;i<24;i++){const a=((i*97+t*40)%1000)+40,b=520+(i*61%360);txt((8+i%5)+':'+String((i*13)%60).padStart(2,'0'),a,b,40,'rgba(232,180,74,'+(.25+.3*((i%3)/3))+')',{f:F.m})}
  stamp('KAZA KAPIDA',540,820,110,'#ff4d3d',-.06,eb(seg(t,WS(36),WS(36)+.4)))}},
{w:38,tr:'bars',fl:1,d:(t,u)=>{paper('#f1e6c9','#d4bf8a');cam(u,1.04,1,0,0,0,0);
  card(540,640,780,620,'#fffaf0',-.02);x.fillStyle='#b3261e';x.fillRect(150,350,780,120);txt('KASIM 1883',540,410,96,'#fff',{rot:-.02});txt('18',540,640,300,'#2a1b0c',{rot:-.02});txt('PAZAR',540,830,70,'#b3261e',{rot:-.02});
  view(-97,42,8.4);const e=ez(seg(t,WS(46),WS(52)));x.save();x.translate(0,360);x.beginPath();LAND.na.forEach((q,i)=>{const p=pr(q[0],q[1]);i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1])});x.closePath();x.fillStyle='#bfae84';x.fill();x.clip();
  const zc=['#e84a3d','#f2a93b','#4aa86a','#3a7bd5'],zb=[-125,-104,-91,-67];for(let i=0;i<4;i++){const p0=pr(zb[i],0)[0],p1=i<3?pr(zb[i+1],0)[0]:pr(-60,0)[0];x.fillStyle=zc[i];x.globalAlpha=.88;x.fillRect(p0,0,(p1-p0)*clamp(e*4-i),1800)}x.restore();
  txt('4 SAAT DİLİMİ',540,1500,110,'#2a1b0c',{a:ez(seg(t,WS(49),WS(49)+.4))})}},
{w:53,tr:'wipeD',fl:1,d:(t,u)=>{bgGrad('#10464d','#0a2a2f');halftone(540,900,800,'#e8b44a',.12,34);
  const a=seg(t,WS(57),WS(60));const m=(a*2)*720;clock(540,820,330,12,0,'#fff','rgba(255,255,255,.06)',BR);
  const p=eb(seg(t,WS(58),WS(58)+.5));txt('ÖĞLE',540,1380,240*p,BR,{st:'#000',sw:24});txt('×2',540,1560,200*p,'#fff',{st:'#000',sw:22});
  card(540,330,880,150,'#fffaf0',-.02);txt('"İKİ ÖĞLE GÜNÜ"',540,330,86,'#2a1b0c',{rot:-.02,f:F.s})}},
{w:67,tr:'iris',d:(t,u)=>{bgGrad('#07202a','#0a3a46');view(10,25,3.5+u*1.4);land('#164e5a','#4fb3bd',null,3);
  const gx=pr(0,0)[0];x.save();x.strokeStyle=BR;x.lineWidth=8;x.globalAlpha=ez(seg(t,WS(76),WS(79)));x.beginPath();x.moveTo(gx,0);x.lineTo(gx,H0);x.stroke();x.restore();
  const r=rng(2);const n=Math.floor(25*eo(seg(t,WS(70),WS(73))));for(let i=0;i<n;i++){const p=pr(-100+r()*260,-30+r()*80);circ(p[0],p[1],10,BR,'#000',2)}
  txt(String(n),540,330,260,BR,{st:'#000',sw:24});txt('ÜLKE · WASHINGTON',540,470,58,'#fff');
  const k=eb(seg(t,WS(79),WS(79)+.4));txt('0°',gx+60,980,140*k,BR,{st:'#000',sw:18});txt('GREENWICH',gx+10,1100,70*k,'#fff',{st:'#000'})}},
{w:81,tr:'irisB',d:(t,u)=>{bgGrad('#0a2a2f','#10464d');cam(u,1,1.08,0,0,0,0);
  rr(540,860,600,880,70,'#0b0f14','#e8b44a',8);rr(540,860,540,800,50,'#102a30');txt(new Date(0,0,0,9,41).toTimeString().slice(0,5),540,520,230,'#fff');
  const k=ez(seg(t,WS(84),WS(86)+.3));for(let i=0;i<5;i++){rr(540,700+i*90,440,60,14,'rgba(232,180,74,'+(.2+.3*k)+')');txt(['İSTANBUL 09:41','ANKARA 09:41','İZMİR 09:41','BURSA 09:41','ADANA 09:41'][i],540,700+i*90,34,'#fff',{a:k})}
  txt('TREN ÇİZELGESİ',540,1440,100,BR,{st:'#000',a:k})}},
{w:88,tr:'iris',d:(t,u)=>{bgGrad(BR,'#a3641a');halftone(540,960,950,'#000',.18,36);const s=eb(seg(t,WS(88),WS(88)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,'#0a2a2f');txt('SIRADA?',0,50,150,'#a3641a');x.restore()}}
];
function RED(){return '#e84a3d'}
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['TREN SAATLERİ','TUTMAZDI','#fff',BR,2.8],{fl:[]}));
