P={bg1:'#04122a',bg2:'#0b3a6a',ink:'#fff',acc:'#ffb43c',acc2:'#59e0ff',paper:'#fff'};
const WS=i=>WD[i].s;const OR='#ffb43c',CY='#59e0ff';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
function island(cx,cy,s,t,smoke=1){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#1a1a22';x.beginPath();x.moveTo(-320,120);x.lineTo(-120,-60);x.lineTo(-50,-210);x.lineTo(50,-210);x.lineTo(120,-60);x.lineTo(320,120);x.closePath();x.fill();x.fillStyle='#2f6a3a';x.beginPath();x.moveTo(-320,120);x.lineTo(-200,30);x.lineTo(-120,120);x.fill();x.beginPath();x.moveTo(320,120);x.lineTo(200,40);x.lineTo(110,120);x.fill();x.fillStyle='#ff5a1e';x.beginPath();x.moveTo(-50,-210);x.lineTo(0,-170);x.lineTo(50,-210);x.fill();if(smoke>0){for(let i=0;i<6;i++){const f=(t*.35+i/6)%1;x.fillStyle='rgba(160,160,170,'+(.5*(1-f)*smoke)+')';x.beginPath();x.arc(Math.sin(i+t)*30,-230-f*320,30+f*70,0,7);x.fill()}}x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.14,0,0,0,0);bgGrad('#02060f','#0b3a6a');stars(t,50,3,'#9ad0ff');
  const e=eo(seg(t,0,WS(9)));x.save();x.translate(540,900);x.scale(.5+e*.8,.5+e*.8);circ(0,0,380,'#0a2a55','#59e0ff',6);for(let i=1;i<6;i++){x.strokeStyle='rgba(89,224,255,.2)';x.lineWidth=3;x.beginPath();x.ellipse(0,0,380,380*i/6,0,0,7);x.stroke()}circ(40,60,16,OR);x.restore();
  ring(540+20*(.5+e*.8),900+30*(.5+e*.8),60,(t*.8)%1,OR,6);txt('200 KİŞİ',540,360,260,'#fff',{st:'#02060f',sw:22,a:ez(seg(t,WS(5),WS(7)))});txt('DÜNYANIN EN UZAK YERİ',540,1500,70,CY,{a:ez(seg(t,WS(2),WS(3)))})}},
{w:10,tr:'iris',d:(t,u)=>{view(-9,-27,8);bgGrad('#0b3a6a','#06234a');grid(80,'#59e0ff',.13);land('#14304a','#59e0ff',['af','sa'],3);
  const a=pr(-12.3,-37.1),b=pr(-5.7,-15.9);pin(-12.3,-37.1,'TRİSTAN DA CUNHA',eb(seg(t,WS(10),WS(10)+.5)),OR,46);const L=eo(seg(t,WS(15),WS(24)));line(a[0],a[1],lerp(a[0],b[0],L),lerp(a[1],b[1],L),'#fff',7,[14,12]);if(L>.9)pin(-5.7,-15.9,'SAINT HELENA',eb(seg(t,WS(19),WS(19)+.4)),CY,44);
  txt('~'+num(seg(t,WS(21),WS(25)),0,2100).replace(/\B(?=(\d{3})+$)/g,'.')+' KM',540,330,190,'#fff',{st:'#02060f',sw:20});txt('EN YAKIN KOMŞU',540,470,70,OR)}},
{w:27,tr:'wipeL',d:(t,u)=>{bgGrad('#6ab4ff','#cfe9ff');cam(u,1.04,1,0,0,0,0);
  x.fillStyle='#0b3a6a';x.fillRect(0,1000,W0,920);wave(1000,24,'#164c85',t*1.4,2,160);
  const mv=eo(seg(t,WS(31),WS(33)+.5));x.save();x.translate(lerp(-260,1180,mv),960);x.fillStyle='#d94a3a';x.beginPath();x.moveTo(-200,0);x.lineTo(200,0);x.lineTo(150,70);x.lineTo(-150,70);x.fill();x.fillStyle='#fff';x.fillRect(-60,-90,120,90);x.fillStyle='#222';x.fillRect(30,-150,24,60);x.restore();
  const k=eb(seg(t,WS(27),WS(28)));x.save();x.translate(540,520);x.scale(k,k);x.strokeStyle='#d6001c';x.lineWidth=18;circ(0,0,120,'rgba(255,255,255,.9)','#d6001c',18);x.beginPath();x.moveTo(-85,-85);x.lineTo(85,85);x.stroke();txt('✈',0,20,150,'#222');x.restore();
  txt('HAVALİMANI YOK',540,300,140,'#06234a',{st:'#fff',sw:16,a:ez(seg(t,WS(27),WS(28)))});txt('6 GÜN',540,1500,260,'#fff',{st:'#06234a',sw:22,a:ez(seg(t,WS(32),WS(33)))})}},
{w:35,tr:'bars',d:(t,u)=>{bgGrad('#0b3a6a','#04122a');cam(u,1,1.05,0,0,0,0);
  txt('7',540,420,520,OR,{st:'#02060f',sw:30,sc:eb(seg(t,WS(38),WS(38)+.5))});txt('SOYADI VAR',540,720,110,'#fff');
  for(let i=0;i<7;i++){const k=eb(seg(t,WS(40)+i*.14,WS(40)+i*.14+.4));x.save();x.globalAlpha=clamp(k);x.translate(150+(i%4)*260,1030+Math.floor(i/4)*260);rr(0,0,230,190,18,'rgba(255,255,255,.12)','#59e0ff',4);txt('AİLE '+(i+1),0,0,44,'#fff');x.restore()}}},
{w:44,tr:'diag',fl:1,d:(t,u)=>{bgGrad('#2a0a02','#8a1d02');cam(u,1,1.08,0,0,0,0);
  const sh=Math.sin(t*40)*clamp(1-seg(t,WS(49),WS(50)+.8))*14;x.save();x.translate(sh,0);island(540,1000,1.5,t,1);x.restore();
  const g=eb(seg(t,WS(49),WS(50)));if(g>0){x.save();x.globalAlpha=g;for(let i=0;i<14;i++){const a=i/14*6.28,f=(t*.9+i*.13)%1;circ(540+Math.cos(a)*f*300,780-f*400+Math.sin(a)*40,10,'#ffcf3c')}x.restore()}
  txt(String(Math.round(lerp(1900,1961,eo(seg(t,WS(44),WS(48)))))),540,330,300,'#fff',{st:'#2a0a02',sw:24});txt('YANARDAĞ PATLADI',540,1500,100,'#ffcf3c',{a:ez(seg(t,WS(49),WS(50)))})}},
{w:51,tr:'wipeR',d:(t,u)=>{view(-6,12,4.6);bgGrad('#0b3a6a','#06234a');grid(80,'#59e0ff',.13);land('#14304a','#59e0ff',['af','sa','eu','uk'],3);
  const e=eo(seg(t,WS(52),WS(55)));const a=pr(-12.3,-37.1),b=pr(-1.5,52);line(a[0],a[1],lerp(a[0],b[0],e),lerp(a[1],b[1],e),OR,10,[18,12]);circ(a[0],a[1],14,OR);if(e>.9)pin(-1.5,52,'İNGİLTERE',eb(seg(t,WS(54),WS(54)+.4)),CY,46);
  txt('BÜTÜN ADA',540,300,160,'#fff',{st:'#02060f',sw:18});txt('TAŞINDI',540,450,160,OR,{st:'#02060f',sw:18,a:ez(seg(t,WS(55),WS(55)+.3))})}},
{w:56,tr:'iris',d:(t,u)=>{bgGrad('#06234a','#0b5a8a');cam(u,1,1.06,0,0,0,0);
  const y=Math.round(lerp(1961,1963,eo(seg(t,WS(56),WS(58)))));txt(String(y),540,330,300,'#fff',{st:'#02060f',sw:24});txt('2 YIL SONRA',540,500,100,OR);
  const k=eo(seg(t,WS(59),WS(61)));x.save();x.translate(lerp(1100,540,k),1000);x.fillStyle='#d94a3a';x.beginPath();x.moveTo(-220,0);x.lineTo(220,0);x.lineTo(170,80);x.lineTo(-170,80);x.fill();for(let i=0;i<8;i++)person(-170+i*48,-4,.35,'#fff',0);x.restore();island(160,1350,.5,t,.5);txt('ÇOĞU GERİ DÖNDÜ',540,1500,100,'#fff',{a:ez(seg(t,WS(59),WS(61)))})}},
{w:62,tr:'irisB',d:(t,u)=>{bgGrad('#8a5a2a','#3a2410');cam(u,1.1,1,0,0,0,0);
  x.save();x.translate(540,1050);const k=eb(seg(t,WS(66),WS(69)));island(0,0,1.6*k,t,.6);x.restore();wave(1160,18,'#0b3a6a',t*1.3,2,220);x.fillStyle='#0b3a6a';x.fillRect(0,1180,W0,740);
  txt('SEN SEÇER',540,320,150,'#fff',{st:'#000',sw:18,a:ez(seg(t,WS(70),WS(71)))});txt('MİYDİN?',540,470,170,OR,{st:'#000',sw:18,a:ez(seg(t,WS(72),WS(72)+.3))})}},
{w:73,tr:'iris',d:(t,u)=>CTA(t,75,'#04122a','#0b3a6a','#06234a',OR)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['EN UZAK','YERLEŞİM',P.ink,OR,2.8],{fl:[],vig:.3,grain:.05}));
