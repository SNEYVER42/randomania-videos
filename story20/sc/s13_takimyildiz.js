P={bg1:'#05040f',bg2:'#1a1040',ink:'#fff',acc:'#ffd96b',acc2:'#7ab8ff',paper:'#fff'};
const WS=i=>WD[i].s;const GL='#ffd96b',BL='#7ab8ff';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
const OR=[[0,-300,'Betelgeuse',700],[-170,-80,'Bellatrix',250],[170,-80,'Mintaka',1200],[0,-60,'Alnilam',2000],[-30,-60,'',0],[-190,260,'Saiph',650],[190,260,'Rigel',860]];
function orion(cx,cy,s,t,mode){x.save();x.translate(cx,cy);x.scale(s,s);const P=[[-160,-300],[170,-280],[-60,-30],[0,-20],[60,-10],[-150,300],[190,290]];
  if(mode==0){x.strokeStyle='rgba(122,184,255,.7)';x.lineWidth=6;x.beginPath();x.moveTo(-160,-300);x.lineTo(-60,-30);x.lineTo(-150,300);x.moveTo(170,-280);x.lineTo(60,-10);x.lineTo(190,290);x.moveTo(-60,-30);x.lineTo(60,-10);x.stroke()}
  P.forEach((p,i)=>{const r=[34,22,16,18,16,22,36][i];glow(p[0],p[1],r*2.6,i==0?'rgba(255,154,90,A)':(i==6?'rgba(154,208,255,A)':'rgba(255,255,255,A)'),.7);circ(p[0],p[1],r*.5+Math.sin(t*3+i)*2,'#fff')});x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.14,0,0,0,0);bgGrad('#05040f','#1a1040');stars(t,90,3,'#ffffff');orion(540,1000,1.2,t,0);txt('GERÇEK DEĞİL',540,330,190,GL,{st:'#05040f',sw:22,a:ez(seg(t,WS(2),WS(3)))});}},
{w:4,tr:'iris',d:(t,u)=>{bgGrad('#05040f','#0c0a2a');stars(t,60,2,'#fff');cam(u,1,1.05,0,0,0,0);orion(540,980,1.05,t,0);
  const a=eb(seg(t,WS(4),WS(5)));const b=eb(seg(t,WS(8),WS(8)+.4));pin2(-160*1.05+540,980-300*1.05,'OMUZ',a);pin2(190*1.05+540,980+290*1.05,'AYAK',b);txt('KOMŞU SANILIR',540,300,120,'#fff',{st:'#05040f',sw:16,a:ez(seg(t,WS(10),WS(11)))})}},
{w:12,tr:'wipeD',d:(t,u)=>{bgGrad('#0c0a2a','#2a1a60');cam(u,1,1.04,0,0,0,0);
  const k=eo(seg(t,WS(12),WS(16)));orion(540,820,.95,t,1);x.save();x.strokeStyle='#ffd96b';x.lineWidth=5;x.setLineDash([18,12]);x.beginPath();x.moveTo(540-152,820-285);x.lineTo(540-152,820+285+k*0);x.stroke();x.restore();
  txt('ARALARINDA',540,300,120,'#fff');txt('YÜZLERCE IŞIK YILI',540,430,88,GL,{a:ez(seg(t,WS(14),WS(16)))});txt('IŞIK YILI = IŞIK 1 YILDA YOL ALIR',540,1500,40,BL,{a:ez(seg(t,WS(15),WS(17)))})}},
{w:18,tr:'bars',d:(t,u)=>{bgGrad('#0b0a24','#05040f');cam(u,1,1.05,0,0,0,0);
  x.save();x.translate(0,0);const y0=1500;x.fillStyle='#fff';circ(150,y0,26,'#7ab8ff');txt('DÜNYA',150,y0+60,36,'#7ab8ff');
  const b1=eo(seg(t,WS(18),WS(24)+.5)),b2=eo(seg(t,WS(26),WS(29)));const dB=250*3.2,dR=860*1.1;
  line(150,y0,150+b1*dB*1,y0,'#ffd96b',10);circ(150+b1*dB,y0,22,'#ffb36b');txt('BELLATRIX',150+b1*dB,y0-60,50,'#ffb36b');
  line(150,y0-220,150+b2*dR,y0-220,'#9ad0ff',10);circ(150+b2*dR,y0-220,30,'#9ad0ff');txt('RIGEL',150+b2*dR,y0-280,50,'#9ad0ff');x.restore();
  txt(num(seg(t,WS(19),WS(22)),0,250)+' IŞIK YILI',540,330,110,'#ffb36b',{st:'#05040f',sw:14});txt('800+ IŞIK YILI',540,500,110,'#9ad0ff',{st:'#05040f',sw:14,a:ez(seg(t,WS(27),WS(29)))})}},
{w:30,tr:'wipeL',d:(t,u)=>{bgGrad('#2a1a60','#0c0a2a');stars(t,60,3,'#fff');cam(u,1.05,1,0,0,0,0);
  x.save();x.translate(540,1000);const e=eo(seg(t,WS(30),WS(38)));const rot=-e*.6;x.rotate(rot*0);glow(0,0,240,'rgba(122,184,255,A)',.6);circ(0,0,38,'#7ab8ff');txt('SEN',0,70,40,'#fff');
  const D=[[-300,-260],[-60,-420],[180,-300],[320,-160],[-210,160],[40,330],[260,260]];D.forEach((d,i)=>{const k=clamp(e*3-i*.2);x.globalAlpha=k;line(0,0,d[0]*k,d[1]*k,'rgba(255,217,107,.3)',2);circ(d[0],d[1],10+i%3*4,'#ffd96b')});x.restore();
  txt('YALNIZCA',540,300,100,'#fff',{a:ez(seg(t,WS(33),WS(34)))});txt('BİR YANILSAMA',540,430,150,GL,{st:'#05040f',sw:18,a:ez(seg(t,WS(36),WS(38)))})}},
{w:39,tr:'iris',fl:1,d:(t,u)=>{bgGrad('#0c0a2a','#2a1a60');cam(u,1,1.06,0,0,0,0);
  const n=Math.round(lerp(0,88,eo(seg(t,WS(42),WS(43)+.2))));txt(String(n),540,640,560,GL,{st:'#05040f',sw:30});txt('RESMÎ TAKIMYILDIZ',540,960,90,'#fff');
  x.save();for(let i=0;i<88;i++){const k=clamp((n-i)/1);x.globalAlpha=k;circ(100+(i%11)*80,1160+Math.floor(i/11)*80,14,i%3?'#7ab8ff':GL)}x.restore();txt('1922',540,1480,100,BL,{a:ez(seg(t,WS(47),WS(51)))})}},
{w:52,tr:'diag',d:(t,u)=>{bgGrad('#2a1a0a','#5a3a1a');cam(u,1.04,1,0,0,0,0);
  rr(540,800,820,820,40,'#e8d6a8','#7a4a12',8);x.save();x.beginPath();x.roundRect(130,390,820,820,40);x.clip();stars(t,10,0,'#7a4a12');const n=eb(seg(t,WS(60),WS(62)));x.restore();
  txt('PTOLEMAİOS',540,640,110,'#2a1a0a');txt('48',540,900,330,'#b3001a',{a:clamp(n+.3),st:'#e8d6a8',sw:18});txt('TAKIMYILDIZ',540,1070,80,'#2a1a0a');txt('ANTİK ÇAĞ',540,330,110,'#fff',{st:'#2a1a0a',sw:14,a:ez(seg(t,WS(54),WS(55)))})}},
{w:64,tr:'irisB',d:(t,u)=>{bgGrad('#05040f','#1a1040');stars(t,70,2,'#fff');cam(u,1.05,1,0,0,0,0);
  orion(300,1000,.62,t,0);const k=eo(seg(t,WS(67),WS(69)));x.save();x.translate(790,1000);x.scale(.62,.62);const P=[[-160,-300],[170,-280],[-60,-30],[0,-20],[60,-10],[-150,300],[190,290]];x.strokeStyle='rgba(255,217,107,.7)';x.lineWidth=6;x.beginPath();x.moveTo(-160,-300);x.lineTo(170,-280);x.lineTo(190,290);x.lineTo(-150,300);x.closePath();x.stroke();P.forEach(p=>circ(p[0],p[1],14,'#fff'));x.restore();
  txt('AYNI YILDIZLAR',540,300,120,'#fff',{a:ez(seg(t,WS(64),WS(65)))});txt('BAŞKA HİKÂYE',540,430,150,GL,{st:'#05040f',sw:18,a:ez(seg(t,WS(67),WS(69)))})}},
{w:70,tr:'iris',d:(t,u)=>CTA(t,72,'#05040f','#1a1040','#1a1040',GL)}
];
function pin2(px,py,l,k){if(k<=0)return;line(px,py,px+(px<540?-90:90),py-70,'#fff',4);circ(px,py,8*k,'#fff');txt(l,px+(px<540?-130:130),py-92,44,GL,{a:k})}
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['GÖKYÜZÜ','YALAN SÖYLÜYOR',P.ink,GL,2.8],{fl:[],vig:.35,grain:.05}));
