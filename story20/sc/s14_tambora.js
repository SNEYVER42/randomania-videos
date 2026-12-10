P={bg1:'#2a0a02',bg2:'#8a2a08',ink:'#fff',acc:'#ffb43c',acc2:'#cfd6dd',paper:'#fff'};
const WS=i=>WD[i].s;const FR='#ff6a1e',AS='#cfd6dd',YL='#ffd23c';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
function volcano(cx,cy,s,t,k=1){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#1a1210';x.beginPath();x.moveTo(-420,0);x.lineTo(-110,-300);x.lineTo(-60,-340*k);x.lineTo(60,-340*k);x.lineTo(110,-300);x.lineTo(420,0);x.closePath();x.fill();x.fillStyle=FR;x.beginPath();x.moveTo(-60,-340*k);x.lineTo(0,-300*k);x.lineTo(60,-340*k);x.fill();x.restore()}
function plume(cx,by,t,k,w=1){for(let i=0;i<14;i++){const f=clamp(k*1.1-i*.05);const yy=by-f*1500*(i/14+.3);x.fillStyle='rgba('+(90+i*8)+','+(80+i*6)+','+(80+i*5)+','+(.75*Math.min(1,f*2))+')';x.beginPath();x.arc(cx+Math.sin(i*2+t)*60*w,yy,60+i*18*f,0,7);x.fill()}}
SC=[
{w:0,fl:1,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#2a0a02','#8a2a08');const k=eo(seg(t,WS(5),WS(8)));const sh=Math.sin(t*50)*clamp(1-Math.abs(seg(t,WS(5),WS(7))-.5)*2)*12;x.save();x.translate(sh,0);plume(540,1100,t,k);volcano(540,1250,1.6,t,1);x.restore();
  txt('1815',540,600,330,'#fff',{st:'#2a0a02',sw:26,a:ez(seg(t,WS(0),WS(4)))});txt('PATLADI',540,820,150,YL,{st:'#2a0a02',sw:20,a:ez(seg(t,WS(6),WS(7)))})}},
{w:8,tr:'iris',d:(t,u)=>{view(112,-4,9);bgGrad('#0b3a6a','#06234a');grid(70,'#7ab0ff',.13);land('#3a4a3a','#9cff8a',['su','jv','bo'],4);
  const a=pr(118,-8.2);const e=eo(seg(t,WS(9),WS(13)));for(let i=0;i<4;i++){const f=(e*1.1-i*.2);if(f>0)circ(a[0],a[1],Math.min(f,1)*1500*(.35+i*.1)/ (1+i*.2),'rgba(255,106,30,0)',['#ff6a1e','#ffb43c','#ffd23c','#fff'][i],8)}circ(a[0],a[1],16,FR);txt('TAMBORA',a[0],a[1]+54,48,'#fff',{st:'#000'});
  txt(num(seg(t,WS(9),WS(12)+.3),0,2600).replace(/\B(?=(\d{3})+$)/g,'.')+' KM',540,330,190,'#fff',{st:'#06234a',sw:20});txt('ÖTEDEN DUYULDU',540,470,80,YL,{a:ez(seg(t,WS(14),WS(15)))})}},
{w:16,tr:'wipeL',d:(t,u)=>{bgGrad('#1a1a22','#3a3a44');cam(u,1,1.06,0,0,0,0);
  rr(540,1000,860,600,30,'rgba(255,255,255,.08)','#ffb43c',5);txt('KAYITLI TARİHİN',540,780,80,'#fff');txt('EN GÜÇLÜ',540,930,170,FR,{st:'#000',sw:18,a:ez(seg(t,WS(20),WS(21)))});txt('PATLAMASI',540,1090,150,YL,{st:'#000',sw:18,a:ez(seg(t,WS(21),WS(22)))});
  for(let i=0;i<5;i++)ring(540,420,60+i*60,((t*.6+i*.2)%1),FR,6);txt('TAMBORA / ENDONEZYA',540,300,60,'#fff')}},
{w:23,tr:'irisT',d:(t,u)=>{bgGrad('#6a6a74','#1a1a22');cam(u,1,1.05,0,0,0,0);
  const k=eo(seg(t,WS(23),WS(27)));for(let i=0;i<10;i++){x.fillStyle='rgba(60,60,70,'+(.6*k)+')';x.beginPath();x.arc(100+i*90,500+Math.sin(i+t*.6)*50,150+i*6,0,7);x.fill()}
  const sun_=1-k;x.save();x.globalAlpha=sun_;sun(540,420,110,'#ffd86b',t);x.restore();
  const tm=Math.round(lerp(0,-1,0));txt('DÜNYA SERİNLEDİ',540,1000,120,'#fff',{st:'#000',sw:16,a:ez(seg(t,WS(28),WS(29)))});
  x.save();x.translate(540,1350);x.fillStyle='#fff';rr(0,0,760,170,24,'rgba(255,255,255,.15)','#cfd6dd',4);bar(0,0,640,34,eo(seg(t,WS(28),WS(29)+.4)),'#59b8ff');txt('SICAKLIK ↓',0,-70,56,'#cfd6dd');x.restore();
  txt('KÜL ATMOSFERE',540,300,120,'#fff',{a:ez(seg(t,WS(24),WS(26)))})}},
{w:30,tr:'bars',d:(t,u)=>{bgGrad('#8a9aa8','#d8e2ea');cam(u,1.05,1,0,0,0,0);
  const sn=eb(seg(t,WS(43),WS(44)));for(let i=0;i<70;i++){const px=(i*97)%W0,f=(t*.3+i*.137)%1;if(i%2||sn>0.4)circ(px+Math.sin(t+i)*20,f*H0,6+(i%4)*3,'#fff')}
  txt(String(Math.round(lerp(1815,1816,eo(seg(t,WS(30),WS(34)))))),540,330,300,'#fff',{st:'#2a3a4a',sw:24});txt('YAZSIZ YIL',540,520,130,'#2a3a4a');
  txt('HAZİRAN • ALBANY',540,1260,80,'#fff',{st:'#2a3a4a',sw:12,a:ez(seg(t,WS(38),WS(42)))});txt('KAR YAĞDI',540,1420,150,'#fff',{st:'#2a3a4a',sw:20,a:sn});
  x.save();x.translate(540,1000);rr(0,0,600,260,30,'rgba(255,255,255,.55)','#2a3a4a',4);txt('NEW YORK',0,-20,80,'#2a3a4a');txt('ALBANY',0,60,60,'#6a7a8a');x.restore()}},
{w:44,tr:'wipeD',d:(t,u)=>{bgGrad('#5a3a1a','#2a1a0a');cam(u,1,1.06,0,0,0,0);
  const k=eo(seg(t,WS(45),WS(46)));for(let i=0;i<9;i++){const px=100+i*110;x.fillStyle=i%2?'#6a5a22':'#8a7a32';x.fillRect(px,1000+(1-k)*0,80,380);x.fillStyle='#3a2a10';for(let j=0;j<5;j++)x.fillRect(px+10,1030+j*70+k*(i*4+j*3),30,30)}x.fillStyle='rgba(122,90,34,'+k*.7+')';x.fillRect(0,1000,W0,420);
  txt('EKİNLER ÇÜRÜDÜ',540,330,130,'#fff',{st:'#000',sw:16,a:ez(seg(t,WS(45),WS(46)))});txt('KITLIK',540,520,230,'#ffb43c',{st:'#000',sw:20,a:ez(seg(t,WS(47),WS(48)))})}},
{w:49,tr:'irisB',d:(t,u)=>{bgGrad('#14202a','#2a3a4a');cam(u,1.05,1,0,0,0,0);
  for(let i=0;i<50;i++){const px=(i*83)%W0,f=(t*1.4+i*.173)%1;x.strokeStyle='rgba(180,210,240,.5)';x.lineWidth=3;x.beginPath();x.moveTo(px,f*H0);x.lineTo(px-20,f*H0+70);x.stroke()}
  rr(540,1000,780,520,24,'#3a2a1a','#c9a23a',5);txt('FRANKENSTEIN',540,950,120,'#c9a23a');txt('Mary Shelley',540,1080,64,'#e8d6a8');txt('CENEVRE GÖLÜ • 1816',540,1190,48,'#9ab',{});
  txt('YAĞMURDAN ÇIKAMADI',540,330,100,'#fff',{a:ez(seg(t,WS(54),WS(56)))});const fl=Math.floor(t*3)%7==0;if(fl)x.save(),x.fillStyle='rgba(255,255,255,.25)',x.fillRect(0,0,W0,H0),x.restore()}},
{w:61,tr:'wipeL',d:(t,u)=>{bgGrad('#8fd0a8','#d8f0d0');cam(u,1,1.05,0,0,0,0);
  x.fillStyle='#6aa070';x.fillRect(0,1300,W0,620);x.save();x.translate(lerp(-300,1280,eo(seg(t,WS(68),WS(71)+.5))),1230);
  circ(-110,70,90,'transparent','#222',12);circ(110,70,90,'transparent','#222',12);line(-110,70,110,70,'#222',12);line(-20,-80,-20,70,'#222',12);line(-60,-90,60,-90,'#222',14);x.restore();
  txt('ATLAR İÇİN YEM YOK',540,330,100,'#2a3a4a',{a:ez(seg(t,WS(64),WS(67)))});txt('BİSİKLETİN ATASI',540,470,130,'#b3001a',{st:'#fff',sw:16,a:ez(seg(t,WS(68),WS(70)))});txt('"bir teoriye göre"',540,1500,56,'#2a3a4a',{a:ez(seg(t,WS(61),WS(63)))})}},
{w:72,tr:'irisB',fl:1,d:(t,u)=>{bgGrad('#2a0a02','#8a2a08');cam(u,1.08,1,0,0,0,0);
  const k=eb(seg(t,WS(75),WS(77)));x.save();x.translate(300,1100);volcano(0,0,.9,t,1);x.restore();x.save();x.translate(790,900);rr(0,0,380,520,16,'#3a2a1a','#ffb43c',5);txt('ROMAN',0,0,80,'#ffb43c');x.restore();arrow(480,950,620,930,'#fff',12);
  txt('BİR DAĞIN ÖFKESİ',540,330,110,'#fff',{a:ez(seg(t,WS(72),WS(74)))});txt('BİR ROMANA DÖNÜŞTÜ',540,1500,80,YL,{a:ez(seg(t,WS(75),WS(77)))})}},
{w:78,tr:'iris',d:(t,u)=>CTA(t,80,'#2a0a02','#8a2a08','#2a0a02',FR)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['DÜNYAYI','SERİNLETEN PATLAMA',P.ink,YL,2.8],{fl:[],vig:.3,grain:.05}));
