P={bg1:'#f3f1ea',bg2:'#d9d6cb',ink:'#111',acc:'#d6001c',acc2:'#1a4ea0',paper:'#f3f1ea'};
const WS=i=>WD[i].s;const RDF='#d6001c';
function flagR(cx,cy,w,h,k,rot=0){x.save();x.translate(cx,cy);x.rotate(rot);x.shadowColor='rgba(0,0,0,.3)';x.shadowBlur=18;x.shadowOffsetY=8;const c=[['#e63946','#fff','#1d3557'],['#2a9d8f','#e9c46a','#264653'],['#fff','#d6001c','#fff'],['#003893','#fff','#d6001c'],['#006847','#fff','#ce1126'],['#ffb703','#023047','#fb8500']][k%6];
 const m=k%4;if(m==0){c.forEach((a,i)=>{x.fillStyle=a;x.fillRect(-w/2,-h/2+i*h/3,w,h/3)})}else if(m==1){c.forEach((a,i)=>{x.fillStyle=a;x.fillRect(-w/2+i*w/3,-h/2,w/3,h)})}else if(m==2){x.fillStyle=c[1];x.fillRect(-w/2,-h/2,w,h);circ(0,0,h*.3,c[0])}else{x.fillStyle=c[2];x.fillRect(-w/2,-h/2,w,h);x.fillStyle=c[0];x.fillRect(-w/2,-h/6,w,h/3);x.fillRect(-w/6,-h/2,w/3,h)}x.restore()}
function swiss(cx,cy,s){s=Math.max(1,s);x.save();x.translate(cx,cy);x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=24;x.fillStyle=RDF;x.fillRect(-s/2,-s/2,s,s);x.shadowBlur=0;x.fillStyle='#fff';x.fillRect(-s*.1,-s*.3,s*.2,s*.6);x.fillRect(-s*.3,-s*.1,s*.6,s*.2);x.restore()}
function vatican(cx,cy,s){s=Math.max(1,s);x.save();x.translate(cx,cy);x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=24;x.fillStyle='#ffd200';x.fillRect(-s/2,-s/2,s/2,s);x.fillStyle='#fff';x.fillRect(0,-s/2,s/2,s);x.shadowBlur=0;x.strokeStyle='#b8860b';x.lineWidth=s*.04;x.beginPath();x.moveTo(s*.1,-s*.2);x.lineTo(s*.4,s*.25);x.moveTo(s*.4,-s*.2);x.lineTo(s*.1,s*.25);x.stroke();x.fillStyle='#c9a227';x.beginPath();x.arc(s*.25,-s*.22,s*.08,0,7);x.fill();x.restore()}
function dimv(cx,y0,y1,lab){line(cx,y0,cx,y1,'#111',4);line(cx-18,y0,cx+18,y0,'#111',4);line(cx-18,y1,cx+18,y1,'#111',4);txt(lab,cx+30,(y0+y1)/2,40,'#111',{al:'left'})}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#f3f1ea','#d9d6cb');
  for(let j=0;j<7;j++)for(let i=0;i<4;i++){const k=j*4+i;const dx=Math.sin(t*2+k)*6;flagR(170+i*250+dx,300+j*210,210,140,k,Math.sin(t+k)*.04)}
  const e=eb(seg(t,WS(8),WS(10)));x.save();x.fillStyle='rgba(243,241,234,'+.85*clamp(e)+')';x.fillRect(0,0,W0,H0);x.restore();swiss(300,1000,360*e);vatican(790,1000,360*e)}},
{w:13,tr:'wipeD',d:(t,u)=>{bgGrad('#d6001c','#8a0012');cam(u,1,1.06,0,0,0,0);const k=eb(seg(t,WS(13),WS(13)+.5));swiss(540,900,640*k);
  const e=seg(t,WS(13)+.3,WS(14));dimv(960,580,580+640*e,'1');line(220,1260,220+640*e,1260,'#fff',4);txt('1 : 1',540,1420,150,'#fff',{st:'#000',sw:14});txt('İSVİÇRE',540,300,160,'#fff',{st:'#000',sw:16})}},
{w:14,tr:'wipeL',d:(t,u)=>{bgGrad('#ffd200','#e0a800');cam(u,1.05,1,0,0,0,0);const k=eb(seg(t,WS(14),WS(14)+.5));vatican(540,900,640*k);txt('VATİKAN',540,300,170,'#111',{st:'#fff',sw:16});txt('1 : 1',540,1420,150,'#fff',{st:'#111',sw:14})}},
{w:16,tr:'bars',d:(t,u)=>{bgGrad('#f3f1ea','#d9d6cb');
  for(let r=0;r<6;r++){for(let i=0;i<8;i++){const sx=((i*300+t*(180+r*60)*(r%2?-1:1))%2400+2400)%2400-300;flagR(sx,330+r*220,260,170,i+r*3)}}
  txt('DİKDÖRTGEN',540,1500,150,'#111',{st:'#f3f1ea',sw:18,a:ez(seg(t,WS(20),WS(20)+.3))})}},
{w:21,tr:'iris',d:(t,u)=>{bgGrad('#173a7a','#0b1f4a');cam(u,1,1.08,0,0,0,0);
  const k=eb(seg(t,WS(25),WS(25)+.5));x.save();x.translate(540,900);x.scale(k*1.7,k*1.7);
  const tri=(y0,y1,w)=>{x.beginPath();x.moveTo(-90,y0);x.lineTo(-90+w,y1);x.lineTo(-90,y1);x.closePath()};
  x.fillStyle='#dc143c';x.strokeStyle='#003893';x.lineWidth=12;x.beginPath();x.moveTo(-90,-230);x.lineTo(110,-30);x.lineTo(10,-30);x.lineTo(110,200);x.lineTo(-90,200);x.closePath();x.fill();x.stroke();
  x.fillStyle='#fff';circ(-40,60,22,'#fff');circ(-40,-70,26,'#fff');x.restore();
  txt('NEPAL',540,300,180,'#fff',{st:'#0b1f4a',sw:18});txt('ÜST ÜSTE İKİ ÜÇGEN',540,1500,66,'#ffd8a0',{a:ez(seg(t,WS(30),WS(30)+.4))})}},
{w:34,tr:'wipeR',d:(t,u)=>{bgGrad('#f3f1ea','#d9d6cb');
  const e=eo(seg(t,WS(34),WS(43)));x.save();const fw=960,fh=fw*11/28;x.translate(540-fw/2,960);x.fillStyle='#8a1538';x.fillRect(0,-fh/2,fw,fh);x.fillStyle='#fff';x.beginPath();x.moveTo(0,-fh/2);x.lineTo(fw*.28,-fh/2);for(let i=0;i<9;i++){x.lineTo(fw*.28+60,-fh/2+(i+.5)*fh/9);x.lineTo(fw*.28,-fh/2+(i+1)*fh/9)}x.lineTo(0,fh/2);x.closePath();x.fill();x.restore();
  txt('KATAR',540,300,170,'#8a1538',{st:'#fff',sw:16});txt('11 : 28',540,1500,200,'#111',{a:ez(seg(t,WS(39),WS(39)+.3))})}},
{w:44,tr:'diag',d:(t,u)=>{bgGrad('#111','#1a1a24');cam(u,1,1.08,0,0,0,0);
  const sh=[()=>swiss(300,780,260),()=>flagR(780,780,330,220,0),()=>vatican(300,1220,260),()=>{x.save();x.translate(780,1220);x.fillStyle='#dc143c';x.beginPath();x.moveTo(-60,-130);x.lineTo(70,0);x.lineTo(-10,0);x.lineTo(70,130);x.lineTo(-60,130);x.fill();x.restore()}];
  sh.forEach((f,i)=>{const k=eb(seg(t,WS(44)+i*.35,WS(44)+i*.35+.5));if(k>0){x.save();x.globalAlpha=clamp(k);f();x.restore()}});
  txt('KİMLİK',540,330,200,'#fff',{st:'#000',sw:20});txt('ŞEKLİ KONUŞULMAZ',540,470,70,'#ffd200',{a:ez(seg(t,WS(49),WS(49)+.4))})}},
{w:53,tr:'irisB',d:(t,u)=>{bgGrad(RDF,'#8a0012');halftone(540,900,900,'#000',.18,34);const k=eb(seg(t,WS(59),WS(61)));
  txt('RENGE DEĞİL',540,520,150,'#fff',{st:'#000',sw:18});txt('ŞEKLE BAK',540,700,190,'#ffd200',{st:'#000',sw:20,sc:k});swiss(540,1150,330);}},
{w:63,tr:'iris',d:(t,u)=>{bgGrad('#111','#222');halftone(540,960,950,'#fff',.08,36);const s=eb(seg(t,WS(63),WS(63)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,'#111');txt('SIRADA?',0,50,150,RDF);x.restore()}}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['2 ÜLKENİN','BAYRAĞI KARE','#111',RDF,2.7],{fl:[],vig:.25,grain:.04}));
