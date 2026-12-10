P={bg1:'#f2efe6',bg2:'#d6d0bd',ink:'#14181f',acc:'#d6001c',acc2:'#1a4ea0',paper:'#f2efe6'};
const WS=i=>WD[i].s;const RD='#d6001c',DK='#14181f',BL='#1a4ea0';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
const AFB=[[-17,21],[-9,29],[-5,36],[10,37],[32,31],[34,28],[43,12],[51,12],[41,-2],[40,-15],[35,-26],[20,-35],[12,-17],[9,4],[-8,4],[-17,14]];
function afr(fill,st){const a=AFB.map(p=>pr(p[0],p[1]));x.beginPath();a.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle=fill;x.fill();x.strokeStyle=st;x.lineWidth=5;x.stroke()}
function ruler(cx,cy,len,rot){x.save();x.translate(cx,cy);x.rotate(rot);x.fillStyle='#e8c030';x.fillRect(-len/2,-26,len,52);x.strokeStyle='#14181f';x.lineWidth=3;for(let i=0;i<=20;i++){x.beginPath();x.moveTo(-len/2+i*len/20,-26);x.lineTo(-len/2+i*len/20,i%5?-12:2);x.stroke()}x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#f2efe6','#d6d0bd');view(18,5,6.6);afr('#e8dcb8',DK);
  const e=eo(seg(t,.3,WS(8)));const lines=[[[-17,21],[-17,12]],[[-5,22],[25,22]],[[25,22],[25,-22]],[[-13,12],[-13,-4]],[[10,-12],[40,-12]],[[11,5],[30,5]]];
  lines.forEach((l,i)=>{const a=pr(l[0][0],l[0][1]),b=pr(l[1][0],l[1][1]);line(a[0],a[1],lerp(a[0],b[0],e),lerp(a[1],b[1],e),RD,8)});ruler(540,1500,700,-.03);
  txt('CETVELLE ÇİZİLMİŞ',540,330,130,DK,{st:'#f2efe6',sw:16,a:ez(seg(t,WS(4),WS(6)))})}},
{w:8,tr:'iris',d:(t,u)=>{bgGrad('#1a1a24','#2a2a3a');cam(u,1,1.06,0,0,0,0);
  txt('ÖYLE ÇİZİLDİ',540,460,150,'#fff',{st:'#000',sw:18,a:ez(seg(t,WS(8),WS(10)))});
  const e=eo(seg(t,WS(11),WS(18)));txt(String(Math.round(lerp(1880,1884,e))),540,820,330,'#ffd23c',{st:'#000',sw:24});txt('–',540,1020,100,'#fff');txt(String(Math.round(lerp(1880,1885,e))),540,1190,330,'#ffd23c',{st:'#000',sw:24})}},
{w:19,tr:'wipeD',d:(t,u)=>{bgGrad('#4a2a1a','#2a1408');cam(u,1.04,1,0,0,0,0);
  const r=545,n=14;for(let i=0;i<n;i++){const k=eb(seg(t,WS(21)+i*.12,WS(21)+i*.12+.35));const a=i/n*6.28-1.57;const cx=540+Math.cos(a)*r*.62,cy=900+Math.sin(a)*r*.62;x.save();x.globalAlpha=clamp(k);circ(cx,cy,48,'#e8c878','#000',4);txt(i==0?'BERLİN':'',cx,cy,28,'#000');x.restore()}
  rr(540,900,400,160,20,'#fff8e8','#6a3a10',6);txt('BERLİN',540,860,70,DK);txt('1884-85',540,950,60,RD);
  txt(num(seg(t,WS(21),WS(23)),0,14)+' ÜLKE',540,330,200,'#fff',{st:'#000',sw:20});txt('OSMANLI DA VARDI',540,1560,80,'#ffd23c',{a:ez(seg(t,WS(26),WS(28)))})}},
{w:29,tr:'bars',d:(t,u)=>{bgGrad('#2a1a10','#14100a');cam(u,1,1.05,0,0,0,0);
  rr(540,1000,900,420,20,'#5a3a1a','#c9a23a',6);for(let i=0;i<14;i++){const a=i/14*Math.PI*2;if(i!=7)person(540+Math.cos(a)*360,1000+Math.sin(a)*140,.9,'#e8d6a8',0)}
  const k=eb(seg(t,WS(32),WS(33)));x.save();x.globalAlpha=ez(seg(t,WS(30),WS(33)));rr(540,1000,200,320,0,'rgba(0,0,0,0)');x.restore();stamp('AFRİKALI YOK',540,620,130,'#e0301e',-.05,k);
  txt('MASADA',540,330,150,'#fff',{a:ez(seg(t,WS(29),WS(30)))})}},
{w:34,tr:'irisB',fl:1,d:(t,u)=>{bgGrad('#f2efe6','#d6d0bd');cam(u,1.05,1,0,0,0,0);
  view(18,5,6.6);afr('#e8dcb8',DK);const e=eo(seg(t,WS(37),WS(40)));const a=pr(-17,21),b=pr(-17,12);ruler(lerp(300,560,e),lerp(1450,1100,e),520,-.2);
  txt('HARİTANIN BAŞINDA',540,330,100,DK,{st:'#f2efe6',sw:14,a:ez(seg(t,WS(37),WS(38)))});txt('KARAR VERDİLER',540,470,120,RD,{a:ez(seg(t,WS(39),WS(40)))})}},
{w:41,tr:'wipeL',d:(t,u)=>{bgGrad('#ffd23c','#e8a800');halftone(540,900,900,'#000',.14,34);cam(u,1.05,1,0,0,0,0);
  const L=['DİL','DİN','KABİLE'];L.forEach((s,i)=>{const k=eb(seg(t,WS(42)+i*.9,WS(42)+i*.9+.4));tiltCard(s,540+(i-1)*40,520+i*320,640,210,i%2?'#14181f':'#fffaf0',i%2?'#ffd23c':DK,(i-1)*.04,110,k)});
  const cut=eo(seg(t,WS(45),WS(46)));x.save();x.strokeStyle=RD;x.lineWidth=16;x.setLineDash([40,20]);x.beginPath();x.moveTo(100,300);x.lineTo(100+880*cut,1520);x.stroke();x.restore();txt('KESEN ÇİZGİLER',540,1580,110,DK,{a:ez(seg(t,WS(45),WS(46)))})}},
{w:47,tr:'diag',d:(t,u)=>{view(42,30,14);bgGrad('#e8c878','#a8782a');grid(70,'#5a3a10',.1);land('#f2efe6','#5a3a10',['af','eu'],4);
  const A=pr(36,33),B=pr(50,27);const e=eo(seg(t,WS(54),WS(58)));line(pr(35,33)[0],pr(35,33)[1],lerp(pr(35,33)[0],pr(48,26)[0],e),lerp(pr(35,33)[1],pr(48,26)[1],e),RD,10);line(pr(35,28)[0],pr(35,28)[1],lerp(pr(35,28)[0],pr(46,31)[0],e),lerp(pr(35,28)[1],pr(46,31)[1],e),BL,10);
  txt('ORTA DOĞU',540,330,140,DK,{st:'#f2efe6',sw:16});txt('1916',540,480,200,RD,{st:'#f2efe6',sw:18,a:ez(seg(t,WS(54),WS(58)))})}},
{w:59,tr:'iris',d:(t,u)=>{bgGrad('#1a1a24','#2a2a3a');halftone(540,900,900,'#fff',.06,36);cam(u,1,1.06,0,0,0,0);
  const k=eb(seg(t,WS(59),WS(61)));x.save();x.translate(300,900);x.scale(k,k);person(0,260,3,'#fff',0);txt('İNGİLİZ',0,380,56,'#7ab0ff');x.restore();x.save();x.translate(780,900);x.scale(k,k);person(0,260,3,'#e8d6a8',0);txt('FRANSIZ',0,380,56,'#ff9a9a');x.restore();
  txt('GİZLİCE',540,330,170,RD,{st:'#fff',sw:18,a:ez(seg(t,WS(65),WS(66)))});txt('ETKİ ALANI',540,500,100,'#fff',{a:ez(seg(t,WS(66),WS(68)))});line(430,900,650,900,RD,12,[22,12])}},
{w:70,tr:'wipeR',d:(t,u)=>{bgGrad('#f2efe6','#d6d0bd');cam(u,1.05,1,0,0,0,0);
  view(40,28,9);afr('#e8dcb8',DK);const k=eb(seg(t,WS(73),WS(75)));line(pr(36,33)[0],pr(36,33)[1],pr(48,26)[0],pr(48,26)[1],RD,12);line(pr(35,29)[0],pr(35,29)[1],pr(46,31)[0],pr(46,31)[1],RD,12);
  txt('HÂLÂ SINIR',540,330,170,RD,{st:'#f2efe6',sw:20,a:k});txt('1916 ÇİZGİLERİ',540,500,90,DK,{a:ez(seg(t,WS(70),WS(72)))})}},
{w:76,tr:'irisB',d:(t,u)=>{bgGrad('#14181f','#2a2f3a');cam(u,1.06,1,0,0,0,0);
  const k=eo(seg(t,WS(78),WS(85)));line(100,1000,980,1000,'#ffd23c',10);ruler(540,1000,820,0);txt('EN DÜZ ÇİZGİ',540,520,120,'#fff',{a:ez(seg(t,WS(76),WS(79)))});txt('EN AZ',540,1300,140,'#ffd23c',{st:'#000',sw:16,a:ez(seg(t,WS(82),WS(83)))});txt('DÜŞÜNÜLMÜŞ',540,1440,140,'#fff',{a:ez(seg(t,WS(84),WS(85)))})}},
{w:86,tr:'iris',d:(t,u)=>CTA(t,88,'#f2efe6','#d6d0bd',DK,RD)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['BU SINIRLARI','KİM ÇİZDİ?',P.ink,RD,2.8],{fl:[],vig:.25,grain:.04}));
