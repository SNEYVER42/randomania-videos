P={bg1:'#efe3c6',bg2:'#d6c394',ink:'#2a1b0c',acc:'#b3261e',acc2:'#1f5f7a',paper:'#efe3c6'};
const WS=i=>WD[i].s;
const INK='#2a1b0c',RED='#b3261e',TEAL='#1f5f7a',GOLD='#c8962e';
function parch(t){paper('#f1e6c9','#d4bf8a');halftone(950,200,520,'#6b4a18',.1,32);halftone(100,1800,500,'#6b4a18',.08,32)}
function seaP(){x.fillStyle='#a9c3c0';x.fillRect(0,0,W0,H0)}
function worldMap(){seaP();land('#e8d7a8','#6b4a18',null,4)}
function silk(cx,cy,s,t){x.save();x.translate(cx,cy);x.scale(s,s);x.strokeStyle='#f6f0e0';x.lineWidth=9;x.fillStyle='#f6f0e0';x.beginPath();x.ellipse(0,0,70,100,0,0,7);x.fill();x.strokeStyle='#bdb08c';x.lineWidth=4;for(let i=-3;i<=3;i++){x.beginPath();x.ellipse(0,i*24,64-Math.abs(i)*8,16,0,0,3.14);x.stroke()}x.restore()}
function monk(cx,cy,s,col=INK){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle=col;x.beginPath();x.arc(0,-90,24,0,7);x.fill();x.beginPath();x.moveTo(-34,-60);x.lineTo(34,-60);x.lineTo(60,90);x.lineTo(-60,90);x.closePath();x.fill();x.restore()}
function camel(cx,cy,s,t){x.save();x.translate(cx,cy+Math.abs(Math.sin(t*4))*-4);x.scale(s,s);x.fillStyle=INK;x.fillRect(-60,-30,120,44);x.beginPath();x.arc(-20,-34,22,3.14,0);x.arc(22,-34,22,3.14,0);x.fill();x.fillRect(46,-70,16,48);x.beginPath();x.ellipse(70,-76,24,12,.2,0,7);x.fill();for(const l of[-50,-26,26,50])x.fillRect(l-5,14,10,60);x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);view(80,42,9);worldMap();
  route([[110,34],[90,40],[70,40],[50,36],[35,35],[28,41]],eo(seg(t,.2,2.6)),RED,10);
  const k=eb(seg(t,.1,.6));stamp('İPEK YOLU',540,820,150,INK,-.05,k);
  const kk=eb(seg(t,WS(4),WS(6)));if(kk>0){x.save();x.globalAlpha=clamp(kk);x.translate(540,820);x.rotate(-.05);line(-380,-120,380,120,RED,26);line(380,-120,-380,120,RED,26);x.restore()}
  txt('YOK',540,1180,330,RED,{st:'#fff',sw:30,a:ez(seg(t,WS(5),WS(6)+.2)),rot:-.06})}},
{w:7,tr:'wipeD',d:(t,u)=>{parch(t);cam(u,1.05,1,0,0,0,0);
  const yr=Math.round(lerp(1500,1877,eo(seg(t,WS(7),WS(13)+.3))));txt(String(yr),540,380,300,INK,{st:'#f1e6c9',sw:16});
  card(540,1010,760,640,'#fffaf0',.03);for(let i=0;i<9;i++)line(210,760+i*58,870-(i%3)*80,760+i*58,'#8a7650',5);
  txt('RICHTHOFEN',540,830,96,RED,{rot:.03});txt('alman coğrafyacı',540,920,48,INK,{rot:.03,f:F.s});
  const p=seg(t,WS(18),WS(19)+.3);x.save();x.translate(760,1270);x.rotate(-.6);x.fillStyle=INK;x.beginPath();x.moveTo(0,0);x.lineTo(160*p,-60*p);x.lineTo(150*p,-40*p);x.closePath();x.fill();x.restore();
  stamp('"İPEK YOLU" ADI BURADA DOĞDU',540,1520,50,RED,.02,eb(seg(t,WS(18),WS(19)+.3)))}},
{w:20,tr:'iris',d:(t,u)=>{lerpView([75,38,5.5],[75,38,9.5],u);worldMap();
  const R=[[[110,34],[95,38],[75,39],[60,37],[45,36],[36,36],[28,41],[12,42]],[[115,24],[100,22],[85,24],[72,20],[58,24],[45,13]],[[110,40],[95,43],[70,45],[50,46],[35,45]],[[85,27],[70,30],[55,34],[40,35],[30,32]],[[120,30],[105,30],[90,35],[75,38],[65,37]]];
  const col=[RED,TEAL,GOLD,'#6a3d8a','#3e7d3e'];R.forEach((r,i)=>route(r,eo(seg(t,WS(20)+i*.2,WS(30)+.5)),col[i],8,[16,12]));
  pin(110,34,'ÇİN',eb(seg(t,WS(24),WS(24)+.4)),RED,46);pin(12,42,'ROMA',eb(seg(t,WS(25),WS(25)+.4)),RED,46);
  pill('YÜZLERCE KÜÇÜK ROTA',540,300,66,INK,'#f1e6c9',eb(seg(t,WS(31),WS(31)+.4)))}},
{w:35,tr:'wipeL',d:(t,u)=>{parch(t);cam(u,1,1.07,40,-40,0,0);
  const st=[[130,1100],[400,1000],[690,1100],[950,1000]];line(80,1060,1000,1060,'#7a6238',10,[20,14]);
  st.forEach((p,i)=>{circ(p[0],p[1]+50,40,i==0?RED:i==3?TEAL:GOLD,INK,5);txt(['Çin','Orta Asya','Pers','Roma'][i],p[0],p[1]+140,48,INK,{f:F.s})});
  const q=seg(t,WS(40),WS(45)+.6)*3,si=Math.min(2,Math.floor(q)),f=q-si;const bx=lerp(st[si][0],st[si+1][0],ez(f)),by=lerp(st[si][1],st[si+1][1],ez(f))-Math.sin(f*3.14)*150-60;
  rr(bx,by,90,76,10,'#a2662a',INK,5);txt('İPEK',bx,by,34,'#fff0d0');
  camel(300,720,1.4,t);camel(780,700,1.3,t+1);
  txt('HİÇBİR TÜCCAR',540,300,100,INK);txt('BAŞTAN SONA GİTMEZDİ',540,410,64,RED)}},
{w:46,tr:'bars',fl:1,d:(t,u)=>{bgGrad('#2b1608','#5a2a10');halftone(540,900,800,'#ffb04a',.08,34);cam(u,1.1,1,0,0,0,0);
  silk(540,820,2.6,t);
  const lk=eb(seg(t,WS(49),WS(49)+.5));x.save();x.translate(540,900);x.scale(lk,lk);rr(0,50,150,120,14,GOLD,'#000',6);x.beginPath();x.arc(0,-30,52,3.14,0);x.lineWidth=18;x.strokeStyle=GOLD;x.stroke();circ(0,56,14,'#000');x.restore();
  txt('SIR',540,340,250,'#ffe3a0',{st:'#2b1608',sw:24});txt('YÜZYILLARCA ÇİN\'DE SAKLANDI',540,1400,58,'#ffe3a0')}},
{w:52,tr:'irisB',d:(t,u)=>{parch(t);cam(u,1.05,1,0,0,0,0);monk(300,1050,2,INK);monk(780,1050,2,'#7a2a1a');
  const k=eb(seg(t,WS(59),WS(59)+.5));x.save();x.translate(540,900);x.rotate(-.5);x.scale(k,k);rr(0,0,820,70,35,'#b98a3e',INK,6);x.beginPath();x.ellipse(-410,0,14,35,0,0,7);x.fillStyle='#4a2c0a';x.fill();x.restore();
  if(k>.5)for(let i=0;i<5;i++)circ(540+(i-2)*60-Math.cos(.5)*0,900+(i-2)*-33,20*clamp(k),'#fff6e0',INK,3);
  txt('İKİ RAHİP',540,400,150,INK);txt('OYUK BASTON',540,1450,110,RED,{a:ez(seg(t,WS(59),WS(59)+.3))});txt('İÇİNDE İPEK BÖCEĞİ YUMURTASI',540,1560,48,INK)}},
{w:62,tr:'wipeR',d:(t,u)=>{view(60,40,10);worldMap();const e=route([[110,34],[90,40],[70,40],[50,37],[36,38],[29,41]],eo(seg(t,WS(62),WS(63)+.9)),RED,12,[22,12]);pin(29,41,'BİZANS',eb(seg(t,WS(63),WS(63)+.5)),RED,56);
  txt('KAÇIRDI',540,330,230,RED,{st:'#fff',sw:24,rot:-.05,a:ez(seg(t,WS(63),WS(63)+.3))})}},
{w:64,tr:'diag',d:(t,u)=>{parch(t);cam(u,1.0,1.06,0,0,0,0);
  tiltCard('ADI',300,640,420,520,'#fffaf0',RED,-.06,150,eb(seg(t,WS(64),WS(64)+.4)));txt('YENİ',300,800,100,INK,{rot:-.06});
  tiltCard('YOLU',780,860,420,520,'#2b1608','#ffe3a0',.05,150,eb(seg(t,WS(68),WS(68)+.4)));txt('ESKİ',780,1020,100,GOLD,{rot:.05});
  txt('1877',300,880,90,'rgba(0,0,0,.4)',{rot:-.06});txt('2000+ YIL',780,1130,64,'#ffe3a0',{rot:.05})}},
{w:73,tr:'iris',d:(t,u)=>{bgGrad(RED,'#5a0f0a');halftone(540,960,900,'#000',.2,36);const s=eb(seg(t,WS(73),WS(73)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,'#5a0f0a');txt('SIRADA?',0,50,150,RED);x.restore()}}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['İPEK YOLU','DİYE BİR YOL YOK',INK,RED,2.8],{fl:[],vig:.35,grain:.09}));
