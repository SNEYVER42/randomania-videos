P={bg1:'#e8d3a0',bg2:'#b98a4a',ink:'#2a1608',acc:'#b3261e',acc2:'#7a4a12',paper:'#f3e6c4'};
const WS=i=>WD[i].s;const BR='#7a4a12',RD='#b3261e',DK='#2a1608';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
const CITIES=[[12.5,41.9,'ROMA'],[-0.1,51.5,'LONDRA'],[2.3,48.9,'PARİS'],[28.9,41,'KONSTANTİNOPOLİS'],[-3.7,40.4,'MADRİD'],[31.2,30,'İSKENDERİYE'],[13.4,52.5,'']];
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.12,0,0,0,0);bgGrad('#e8d3a0','#b98a4a');halftone(540,900,900,'#5a3a10',.12,34);
  for(let i=0;i<14;i++){const a=i/14*Math.PI*2+t*.12;const L=eo(seg(t,.1+i*.05,.9+i*.05));x.save();x.translate(540,980);x.rotate(a);x.fillStyle='#8a6a3a';x.fillRect(0,-14,L*900,28);x.fillStyle='#d9b36a';for(let k=0;k<12;k++)x.fillRect(k*80*L,-3,40*L,6);x.restore()}
  circ(540,980,110,'#d6a73a','#7a4a12',8);txt('ROMA',540,990,70,DK);txt('ŞAKA DEĞİL',540,330,170,RD,{st:'#f3e6c4',sw:18,a:ez(seg(t,WS(5),WS(6)))})}},
{w:7,tr:'iris',d:(t,u)=>{bgGrad('#c9a56a','#8a6a3a');cam(u,1,1.06,0,0,0,0);
  const k=eb(seg(t,WS(9),WS(12)));x.save();x.translate(540,1000);x.fillStyle='#8a6a3a';x.fillRect(-260,380,520,120);x.fillStyle='#a07a44';x.fillRect(-220,260,440,130);x.save();x.scale(1,1);x.fillStyle='#d6a73a';x.beginPath();x.moveTo(-80,260);x.lineTo(-60,-260*k);x.lineTo(60,-260*k);x.lineTo(80,260);x.closePath();x.fill();x.strokeStyle='#7a4a12';x.lineWidth=8;x.stroke();x.restore();
  txt('MİLLİARİUM AUREUM',0,-340,60,DK);txt('ALTIN DÖNÜM TAŞI',0,-290,48,BR);txt('M.Ö. '+num(seg(t,WS(16),WS(18)+.4),0,20),0,100,90,RD,{st:'#f3e6c4',sw:12,a:ez(seg(t,WS(16),WS(17)))});x.restore();
  txt('ROMA YOLLARININ',540,260,86,DK);txt('SIFIR NOKTASI',540,360,120,RD,{st:'#f3e6c4',sw:16,a:ez(seg(t,WS(21),WS(23)))})}},
{w:25,tr:'wipeD',d:(t,u)=>{view(12,45,5.6);bgGrad('#8fc2d8','#5a97b8');grid(70,'#fff',.1);land('#d9c28a','#7a4a12',['eu','af','uk'],4);
  const e=eo(seg(t,WS(25),WS(31)));const c=CITIES;const a=pr(12.5,41.9);c.slice(1).forEach((q,i)=>{const b=pr(q[0],q[1]);const f=clamp(e*1.4-i*.12);line(a[0],a[1],lerp(a[0],b[0],f),lerp(a[1],b[1],f),RD,7,[1,0])});circ(a[0],a[1],18,'#d6a73a','#000',4);
  txt(num(seg(t,WS(26),WS(30)+.4),0,400)+'.000 KM',540,330,170,DK,{st:'#fff',sw:18});txt('ROMA YOLU',540,490,80,RD,{st:'#fff',sw:10})}},
{w:34,tr:'wipeL',d:(t,u)=>{bgGrad('#2a1608','#5a3a1a');cam(u,1,1.05,0,0,0,0);
  const L=[['#3c3226','TOPRAK',0],['#6a5a46','İRİ TAŞ',1],['#8a7a5a','ÇAKIL',2],['#b9a888','DÖŞEME TAŞI',3]];
  L.forEach((a,i)=>{const k=eb(seg(t,WS(36)+i*.35,WS(36)+i*.35+.5));if(k>0){const y=1500-i*165;x.save();x.globalAlpha=clamp(k);rr(540,y-40*(1-k),760,150,10,a[0],'#000',4);txt(a[1],540,y-40*(1-k),48,'#fff');x.restore()}});
  txt('80.000+ KM',540,330,200,'#ffd23c',{st:'#2a1608',sw:20,a:ez(seg(t,WS(34),WS(35)))});txt('TAŞLA KAPLI',540,490,90,'#fff')}},
{w:39,tr:'bars',d:(t,u)=>{bgGrad('#e8d3a0','#b98a4a');halftone(540,900,900,'#5a3a10',.1,34);cam(u,1.05,1,0,0,0,0);
  const yr=Math.round(lerp(0,312,eo(seg(t,WS(44),WS(49)))));rr(540,760,780,340,24,'#f3e6c4','#7a4a12',8);txt('VIA APPIA',540,690,130,DK);txt('M.Ö. '+yr,540,850,130,RD);
  x.save();x.translate(540,1250);for(let i=0;i<14;i++){x.fillStyle=i%2?'#6a5a46':'#8a7a5a';x.fillRect(-440+i*64,0,60,70);x.fillRect(-410+i*64,70,60,60)}x.restore();line(100,1380,980,1380,'#d6a73a',6,[24,14])}},
{w:51,tr:'iris',d:(t,u)=>{bgGrad('#6a8a4a','#2e4a22');cam(u,1,1.08,0,0,0,0);
  for(let i=0;i<4;i++){const k=eb(seg(t,WS(53)+i*.2,WS(53)+i*.2+.5));const y=420+i*250;x.save();x.globalAlpha=clamp(k);x.fillStyle='#b9a888';x.beginPath();x.moveTo(100,y+120);x.lineTo(980,y);x.lineTo(980,y+60);x.lineTo(100,y+180);x.fill();x.restore()}
  txt('YÜZYILLARCA',540,260,150,'#fff',{st:'#2e4a22',sw:20});txt('DAYANDI',540,1500,170,'#ffd23c',{st:'#2e4a22',sw:20,a:ez(seg(t,WS(54),WS(54)+.4))})}},
{w:55,tr:'wipeR',d:(t,u)=>{view(8,47,8);bgGrad('#0b2a4a','#173a7a');grid(70,'#7ab0ff',.14);land('#173a5a','#7ab0ff',['eu','uk'],3);
  const e=eo(seg(t,WS(55),WS(64)));const p=[[2.3,48.9],[4.4,50.8],[6,50.8],[8.5,50.1],[11.5,48.1],[13.4,52.5]];route(p,e,'#ffd23c',9,[1,0]);route([[-0.1,51.5],[0.5,51.2],[1.4,51.1],[2.3,48.9]],e,RD,9,[16,12]);
  txt('BUGÜN HÂLÂ',540,300,100,'#fff',{a:ez(seg(t,WS(55),WS(56)))});txt('ROMA HATTI',540,430,160,'#ffd23c',{st:'#0b2a4a',sw:20,a:ez(seg(t,WS(59),WS(60)))})}},
{w:65,tr:'diag',fl:1,d:(t,u)=>{bgGrad('#f3e6c4','#d6a73a');halftone(540,900,900,'#5a3a10',.14,34);cam(u,1.04,1,0,0,0,0);
  const e=eo(seg(t,WS(69),WS(71)));txt(num(e,0,2000),540,520,300,RD,{st:'#fff',sw:24});txt('YIL ÖNCE',540,720,120,DK);
  person(300,1380,2.8,DK,0);x.save();x.strokeStyle=BR;x.lineWidth=18;x.setLineDash([40,24]);x.beginPath();x.moveTo(380,1380);x.lineTo(1020,1280);x.stroke();x.restore();txt('BİRİ DÜŞÜNMÜŞ',540,1500,80,DK,{a:ez(seg(t,WS(73),WS(74)))})}},
{w:75,tr:'iris',d:(t,u)=>CTA(t,77,'#2a1608','#5a3a1a',DK,RD)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['TÜM YOLLAR','ROMA\'YA ÇIKAR','#2a1608',RD,2.7],{fl:[],vig:.3,grain:.05}));
