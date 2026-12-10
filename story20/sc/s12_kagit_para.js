P={bg1:'#7a0f0f',bg2:'#3a0606',ink:'#fff',acc:'#ffd23c',acc2:'#e8d6a8',paper:'#f4ecd8'};
const WS=i=>WD[i].s;const GD='#ffd23c',RD='#b3001a',IV='#f4ecd8',DK='#2a0a0a';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
function coin(cx,cy,r,col='#6a6a72'){x.save();x.translate(cx,cy);circ(0,0,r,col,'#222',4);x.fillStyle='#2a2a30';x.fillRect(-r*.28,-r*.28,r*.56,r*.56);x.restore()}
function note(cx,cy,w,h,rot,lab,col='#e8d6a8'){x.save();x.translate(cx,cy);x.rotate(rot);x.shadowColor='rgba(0,0,0,.4)';x.shadowBlur=18;x.shadowOffsetY=10;x.fillStyle=col;x.fillRect(-w/2,-h/2,w,h);x.shadowBlur=0;x.strokeStyle='#7a4a12';x.lineWidth=6;x.strokeRect(-w/2+12,-h/2+12,w-24,h-24);txt(lab,0,0,h*.3,'#7a1010');x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#7a0f0f','#3a0606');halftone(540,900,950,'#000',.2,36);
  const k=eb(seg(t,WS(0),WS(0)+.5));note(540,820,760,420,-.04,'纸币',IV);x.save();x.globalAlpha=ez(seg(t,WS(2),WS(4)));rr(540,820,820,520,20,'rgba(0,0,0,.6)');txt('AVRUPA İCAT',540,760,130,'#fff');txt('ETMEDİ',540,910,150,GD);x.restore();
  }},
{w:5,tr:'wipeD',d:(t,u)=>{view(104,33,11);bgGrad('#e8d6a8','#c9a66a');grid(70,'#7a4a12',.1);land('#d9c28a','#7a4a12',['eu','su','jv'],4);
  txt('ÇİN',540,420,260,RD,{st:IV,sw:22,a:ez(seg(t,WS(5),WS(5)+.3))});const y=Math.round(lerp(0,600,eo(seg(t,WS(7),WS(9)+.3))));txt(y+'+ YIL ÖNCE',540,640,130,DK,{st:IV,sw:14});
  pin(104,30.6,'SICHUAN',eb(seg(t,WS(15),WS(15)+.4)),RD,48)}},
{w:13,tr:'bars',d:(t,u)=>{bgGrad('#3a3a44','#14141a');cam(u,1,1.06,0,0,0,0);
  const k=eo(seg(t,WS(16),WS(20)));for(let i=0;i<60;i++){const c=i%8,r=Math.floor(i/8);if(i/60<k)coin(160+c*108,1300-r*74,52,'#7a7a84')}
  x.save();x.translate(540,1380);x.rotate(Math.sin(t*3)*.02*k);x.fillStyle='#8a5a22';x.fillRect(-460,40,920,40);x.restore();
  txt('PARA DEMİRDEN',540,300,140,'#fff',{st:'#000',sw:16});txt(num(seg(t,WS(22),WS(24)),0,40)+' KİLO',540,470,170,GD,{st:'#000',sw:18,a:ez(seg(t,WS(22),WS(22)+.3))});txt('ALIŞVERİŞE',540,610,80,'#fff',{a:ez(seg(t,WS(22),WS(23)))})}},
{w:26,tr:'iris',d:(t,u)=>{bgGrad('#e8d6a8','#b88a4a');halftone(540,900,900,'#5a3a10',.12,34);cam(u,1.04,1,0,0,0,0);
  const e=seg(t,WS(28),WS(31)+.5);for(let i=0;i<9;i++){const f=(t*.35+i*.12)%1;const k=clamp(e*3);x.save();x.globalAlpha=k*(1-Math.abs(f-.5)*1.4);x.translate(100+((i*130+f*500)%900),1500-f*1100);x.rotate(Math.sin(t*2+i)*.4);rr(0,0,150,90,8,'#fff8e8','#7a4a12',4);txt('飞钱',0,0,44,RD);x.restore()}
  txt('UÇAN PARA',540,330,180,RD,{st:IV,sw:20,a:ez(seg(t,WS(28),WS(30)))});txt('(FEİ-QİAN)',540,470,70,DK,{a:ez(seg(t,WS(29),WS(30)))});stamp('DEVLET BASTI',540,1500,100,RD,.03,eb(seg(t,WS(34),WS(37))))}},
{w:38,tr:'wipeL',d:(t,u)=>{bgGrad('#2a1a10','#6a3a1a');cam(u,1,1.05,0,0,0,0);
  const k=eb(seg(t,WS(38),WS(38)+.5));x.save();x.translate(300,1000);x.scale(k,k);person(0,320,3.2,'#e8d6a8',0);circ(0,-170,70,'#e8d6a8');x.fillStyle='#b3001a';x.fillRect(-90,-100,180,260);x.restore();
  note(760,900,360,220,.1,'树皮',"#7a5a32");x.save();x.globalAlpha=ez(seg(t,WS(42),WS(44)));txt('AĞAÇ KABUĞUNDAN?!',540,460,100,GD,{st:'#000',sw:14});x.restore();txt('MARCO POLO',540,300,150,'#fff',{st:'#000',sw:16});txt('MASAL SANDILAR',540,1500,100,GD,{st:'#000',sw:14,a:ez(seg(t,WS(49),WS(50)))})}},
{w:51,tr:'irisT',d:(t,u)=>{lerpView([12,50,8],[16,58,16],u);bgGrad('#0b3a6a','#071e3a');grid(70,'#7ab0ff',.13);land('#14304a','#7ab0ff',['eu','uk'],3);
  pin(18,59.3,'İSVEÇ',eb(seg(t,WS(60),WS(60)+.4)),'#ffd23c',54);const y=Math.round(lerp(1400,1661,eo(seg(t,WS(55),WS(59)))));txt(String(y),540,330,300,'#fff',{st:'#02060f',sw:24});txt('AVRUPA\'DA İLK BANKNOT',540,500,66,GD)}},
{w:62,tr:'diag',d:(t,u)=>{bgGrad('#d8c08a','#a0763a');halftone(540,900,900,'#5a3a10',.14,34);cam(u,1.05,1,0,0,0,0);
  const y=Math.round(lerp(1700,1840,eo(seg(t,WS(68),WS(71)))));tiltCard('KAİME',540,760,760,420,IV,'#7a1010',-.03,170,eb(seg(t,WS(66),WS(66)+.4)));txt(String(y),540,1160,230,DK,{st:IV,sw:18});txt('OSMANLI',540,330,150,RD,{st:IV,sw:16,a:ez(seg(t,WS(62),WS(63)))})}},
{w:73,tr:'irisB',fl:1,d:(t,u)=>{bgGrad('#14141a','#3a0606');halftone(540,900,900,'#ffd23c',.08,36);cam(u,1.08,1,0,0,0,0);
  const k=eb(seg(t,WS(77),WS(80)));note(540,860,700,400,-.03,'GÜVEN',IV);txt('DEĞERLİ OLDUĞU İÇİN DEĞİL',540,380,64,'#fff',{a:ez(seg(t,WS(73),WS(77)))});txt('GÜVENDİĞİMİZ',540,1280,120,GD,{st:'#000',sw:16,a:ez(seg(t,WS(78),WS(80)))});txt('İÇİN PARA',540,1420,120,'#fff',{a:ez(seg(t,WS(80),WS(81)))})}},
{w:82,tr:'iris',d:(t,u)=>CTA(t,84,'#7a0f0f','#3a0606',DK,RD)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['KÂĞIT PARAYI','AVRUPA İCAT ETMEDİ',P.ink,GD,2.7],{fl:[],vig:.3,grain:.05}));
