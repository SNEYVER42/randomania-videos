P={bg1:'#021a2a',bg2:'#0a5a7a',ink:'#fff',acc:'#ffd96b',acc2:'#59e0ff',paper:'#fff'};
const WS=i=>WD[i].s;const GL='#ffd96b',CY='#59e0ff';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
function column(cx,by,h,col='#e8dcc0'){x.fillStyle=col;x.fillRect(cx-34,by-h,68,h);x.fillRect(cx-50,by-h-24,100,24);x.fillRect(cx-46,by-14,92,14);x.strokeStyle='rgba(0,0,0,.2)';x.lineWidth=3;for(let i=-2;i<=2;i++){x.beginPath();x.moveTo(cx+i*12,by-h);x.lineTo(cx+i*12,by);x.stroke()}}
function bubbles(t,n=40,seed=1){const r=rng(seed);for(let i=0;i<n;i++){const px=r()*W0,sp=.05+r()*.12,f=(t*sp+r())%1;x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.arc(px+Math.sin(t+i)*20,H0-f*H0,4+r()*10,0,7);x.fill()}}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#0a5a7a','#021a2a');bubbles(t,50,2);
  const sink=ez(seg(t,WS(13),WS(15)))*0;for(let i=0;i<5;i++)column(180+i*180,1450,300+(i%2)*80);x.fillStyle='rgba(2,26,42,.35)';x.fillRect(0,0,W0,H0);
  txt('TEK KAYNAK',540,560,170,'#fff',{st:'#021a2a',sw:20,a:ez(seg(t,WS(2),WS(3)))});txt('BİR ADAM',540,730,130,GL,{a:ez(seg(t,WS(4),WS(5)))});txt('PLATON',540,950,260,'#fff',{st:'#021a2a',sw:24,a:ez(seg(t,WS(6),WS(6)+.3))})}},
{w:7,tr:'iris',d:(t,u)=>{paper('#efe3c6','#d9c79b');cam(u,1,1.05,0,0,0,0);
  const y=Math.round(lerp(0,360,eo(seg(t,WS(9),WS(11)+.3))));txt('M.Ö. '+y,540,330,230,'#2a1a08',{st:'#f4ecd0',sw:18});
  tiltCard('TİMAİOS',360,820,500,280,'#fffaf0','#2a1a08',-.05,90,eb(seg(t,WS(13),WS(14))));tiltCard('KRİTİAS',720,1170,500,280,'#fffaf0','#2a1a08',.05,90,eb(seg(t,WS(14),WS(15))));txt('İKİ KİTAP',540,1560,110,'#b3261e',{a:ez(seg(t,WS(13),WS(15)))})}},
{w:16,tr:'wipeD',d:(t,u)=>{bgGrad('#6ab4ff','#cfe9ff');cam(u,1.04,1,0,0,0,0);
  x.fillStyle='#0a5a7a';x.fillRect(0,1050,W0,870);wave(1050,22,'#0e6a8a',t*1.4,2,160);
  column(150,1010,420,'#d8ccb0');column(930,1010,420,'#d8ccb0');txt('HERKÜL SÜTUNLARI',540,300,120,'#06234a',{st:'#fff',sw:16});
  const k=eb(seg(t,WS(19),WS(22)));x.save();x.translate(540,980);x.scale(k,k);x.fillStyle='#2f8f4a';x.beginPath();x.ellipse(0,40,280,70,0,0,7);x.fill();x.fillStyle='#d8ccb0';for(let i=0;i<5;i++)x.fillRect(-170+i*85,-60,48,100);x.fillRect(-190,-90,380,30);x.restore();txt('GÜÇLÜ ADA DEVLETİ',540,1500,86,'#fff',{st:'#06234a',sw:14,a:ez(seg(t,WS(19),WS(22)))})}},
{w:23,tr:'bars',fl:1,d:(t,u)=>{bgGrad('#6ab4ff','#0a5a7a');cam(u,1,1.06,0,0,0,0);
  const s=eo(seg(t,WS(28),WS(30)));x.fillStyle='#0a5a7a';x.fillRect(0,900+s*700,W0,1920);x.fillStyle='#021a2a';x.fillRect(0,1200+s*700,W0,1920);
  x.save();x.translate(540,860+s*700);x.fillStyle='#2f8f4a';x.beginPath();x.ellipse(0,40,300,70,0,0,7);x.fill();x.fillStyle='#d8ccb0';for(let i=0;i<5;i++)x.fillRect(-170+i*85,-60,48,100);x.restore();
  wave(900+s*700,24,'rgba(255,255,255,.4)',t*1.6,2,160);txt('1 GECEDE',540,330,230,'#fff',{st:'#021a2a',sw:22,a:ez(seg(t,WS(27),WS(28)))});txt('DENİZE GÖMÜLDÜ',540,520,130,GL,{st:'#021a2a',sw:18,a:ez(seg(t,WS(29),WS(30)))})}},
{w:31,tr:'iris',d:(t,u)=>{bgGrad('#021a2a','#06304a');bubbles(t,30,5);cam(u,1,1.06,0,0,0,0);
  const k=eb(seg(t,WS(31),WS(32)));stamp('KAYIT YOK',540,820,170,'#e0301e',-.06,k);txt('BAŞKA',540,420,120,'#fff',{a:ez(seg(t,WS(31),WS(32)))});
  x.save();x.translate(540,1250);x.globalAlpha=ez(seg(t,WS(36),WS(38)));circ(0,0,150,'rgba(0,0,0,.4)',CY,8);line(100,100,210,210,CY,14);txt('?',0,10,170,CY);x.restore();txt('YÜZYILLARDIR ARIYORLAR',540,1560,70,'#fff',{a:ez(seg(t,WS(37),WS(38)))})}},
{w:39,tr:'wipeL',fl:1,d:(t,u)=>{view(25,36,16);bgGrad('#06304a','#0a5a7a');grid(60,'#59e0ff',.13);land('#2a4a3a','#7ae0c8',['eu','af'],3);
  const e=eb(seg(t,WS(40),WS(41)));pin(25.4,36.4,'SANTORİNİ',e,'#ff6a1e',58);const r=eo(seg(t,WS(49),WS(53)));ring(pr(25.4,36.4)[0],pr(25.4,36.4)[1]-30,320,r,'#ff6a1e',10);
  txt(num(seg(t,WS(44),WS(48)),0,3600).replace(/\B(?=(\d{3})+$)/g,'.'),540,330,230,'#fff',{st:'#021a2a',sw:20});txt('YIL ÖNCE PATLAMA',540,500,90,GL,{a:ez(seg(t,WS(48),WS(50)))})}},
{w:54,tr:'diag',d:(t,u)=>{bgGrad('#e8c878','#a8782a');cam(u,1,1.1,0,0,0,0);
  const k=eo(seg(t,WS(55),WS(60)));x.save();x.translate(540,980);for(let i=5;i>=0;i--){const r=(70+i*90)*k;x.beginPath();x.arc(0,0,r,0,7);x.fillStyle=i%2?'#2a8aa8':'#e8d8a8';x.fill();x.strokeStyle='#5a3a10';x.lineWidth=5;x.stroke()}circ(0,0,16,'#b3261e');x.restore();
  txt('SAHRA\'NIN GÖZÜ',540,330,150,'#2a1a08',{st:'#f4ecd0',sw:18,a:ez(seg(t,WS(58),WS(59)))});txt('MORİTANYA',540,500,100,'#b3261e',{a:ez(seg(t,WS(55),WS(56)))});txt('HALKA HALKA',540,1560,90,'#2a1a08',{a:ez(seg(t,WS(56),WS(57)+.3))})}},
{w:61,tr:'irisT',d:(t,u)=>{view(3,55,12);bgGrad('#0a5a7a','#06304a');grid(60,'#59e0ff',.13);land('#2a4a3a','#7ae0c8',['eu','uk'],3);
  const a=pr(2.5,54.5);const k=eo(seg(t,WS(62),WS(65)));x.save();x.globalAlpha=.55*k;x.fillStyle='#e8c878';x.beginPath();x.ellipse(a[0],a[1],300,170,.2,0,7);x.fill();x.restore();pin(2.5,54.5,'DOGGERLAND',eb(seg(t,WS(65),WS(65)+.4)),GL,50);
  txt('KUZEY DENİZİ\'NİN DİBİ',540,330,100,'#fff',{st:'#021a2a',sw:16,a:ez(seg(t,WS(62),WS(64)))})}},
{w:66,tr:'wipeR',d:(t,u)=>{bgGrad('#14202a','#2a3a4a');cam(u,1.05,1,0,0,0,0);
  const k=eb(seg(t,WS(66),WS(68)));x.save();x.translate(540,860);x.scale(k,k);rr(0,0,780,500,24,'#f4ecd0','#7a4a12',6);txt('BİLİM İNSANLARI',0,-120,80,'#2a1a08');txt('ÇOĞU ANLATI',0,10,120,'#b3261e');txt('SAYIYOR',0,130,90,'#2a1a08');x.restore();
  for(let i=0;i<5;i++){const f=(t*.2+i*.2)%1;x.save();x.globalAlpha=Math.sin(f*3.14);x.fillStyle='#fff';x.font='80px A';x.fillText('?',100+i*220,1500-f*500);x.restore()}}},
{w:74,tr:'irisB',d:(t,u)=>{bgGrad('#021a2a','#0a5a7a');bubbles(t,40,7);cam(u,1.05,1,0,0,0,0);
  const k=eo(seg(t,WS(79),WS(82)));for(let i=0;i<5;i++)column(180+i*180,1500,300+(i%2)*80,'rgba(232,220,192,'+(.25+.5*k)+')');x.fillStyle='rgba(2,26,42,'+(.4*(1-k))+')';x.fillRect(0,0,W0,H0);
  txt('HÂLÂ YAŞIYOR',540,330,160,'#fff',{st:'#021a2a',sw:20,a:ez(seg(t,WS(77),WS(78)))});txt('ARANAN YER',540,520,110,GL,{a:ez(seg(t,WS(79),WS(80)))});txt('KAYIP YER',540,660,110,CY,{a:ez(seg(t,WS(81),WS(82)))})}},
{w:83,tr:'iris',d:(t,u)=>CTA(t,85,'#021a2a','#0a5a7a','#021a2a',CY)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['ATLANTİS','NEREDE?',P.ink,GL,2.8],{fl:[],vig:.3,grain:.05}));
