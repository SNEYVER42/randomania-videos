P={bg1:'#ff9a3c',bg2:'#ffd86b',ink:'#2a0f00',acc:'#b3261e',acc2:'#1a6a4a',paper:'#fff'};
const WS=i=>WD[i].s;const SF='#ff9a3c',GN='#1a6a4a',DK='#2a0f00',RD='#b3261e';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
const IN=[[68,23],[72,20],[73,16],[77,8],[80,13],[85,20],[88,22],[92,26],[97,28],[92,28],[88,27],[80,30],[75,34],[73,30],[70,26]];
function india(fill,st,k=1){const a=IN.map(p=>pr(p[0],p[1]));x.save();x.beginPath();a.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle=fill;x.fill();x.strokeStyle=st;x.lineWidth=6;x.stroke();x.restore()}
function clk(cx,cy,r,h,m,col='#fff'){circ(cx,cy,r,col,DK,8);for(let i=0;i<12;i++){const a=i/12*6.28;line(cx+Math.sin(a)*r*.82,cy-Math.cos(a)*r*.82,cx+Math.sin(a)*r*.94,cy-Math.cos(a)*r*.94,DK,6)}const ha=(h%12)/12*6.28+m/60*.52,ma=m/60*6.28;line(cx,cy,cx+Math.sin(ha)*r*.5,cy-Math.cos(ha)*r*.5,DK,12);line(cx,cy,cx+Math.sin(ma)*r*.75,cy-Math.cos(ma)*r*.75,DK,8);circ(cx,cy,10,RD)}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#ff9a3c','#ffd86b');const s=seg(t,0,WS(8));sun(300+s*480,420,90,'#fff3a0',t);view(81,22,16);india('#f4e4b8',DK);
  const a=pr(73,23),b=pr(95,26);circ(a[0],a[1],14,GN);circ(b[0],b[1],14,RD);txt('GÜJARAT',a[0],a[1]+50,40,DK);txt('ASSAM',b[0],b[1]+50,40,DK);line(a[0],a[1],b[0],b[1],DK,4,[10,10]);
  txt('2 SAAT',540,330,260,'#fff',{st:DK,sw:24,a:ez(seg(t,WS(5),WS(6)))});txt('FARK VAR',540,520,100,DK,{a:ez(seg(t,WS(6),WS(7)))})}},
{w:9,tr:'iris',d:(t,u)=>{bgGrad('#1a6a4a','#0e3a2a');cam(u,1,1.06,0,0,0,0);
  const k=eb(seg(t,WS(14),WS(16)));clk(300,900,220,12,0);clk(780,900,220,12,0);txt('MUMBAİ',300,1210,60,'#fff');txt('GUVAHATİ',780,1210,60,'#fff');stamp('=',540,900,160,'#ffd23c',0,k);
  txt('TEK SAAT DİLİMİ',540,330,130,'#fff',{st:DK,sw:16,a:ez(seg(t,WS(14),WS(16)))});txt('GREENWICH +5:30',540,1450,92,'#ffd23c',{a:ez(seg(t,WS(17),WS(21)))})}},
{w:22,tr:'wipeL',d:(t,u)=>{bgGrad('#2a5a2a','#14301c');cam(u,1.04,1,0,0,0,0);
  for(let r=0;r<8;r++)for(let i=0;i<14;i++){const px=60+i*76+(r%2)*38,py=700+r*90;x.fillStyle='#3a9a3a';x.beginPath();x.ellipse(px,py,36,20,0,0,7);x.fill()}
  const k=eb(seg(t,WS(22),WS(24)));txt('ASSAM',540,330,230,'#fff',{st:DK,sw:22,sc:k});txt('ÇAY BAHÇELERİ',540,520,100,'#ffd23c',{st:DK,sw:14,a:ez(seg(t,WS(27),WS(28)))});
  person(300,1500,2.6,'#fff',0);rr(790,1400,380,200,22,'rgba(255,255,255,.9)');txt('BU İŞ YÜRÜMEDİ',790,1400,48,RD,{a:ez(seg(t,WS(25),WS(26)))})}},
{w:29,tr:'bars',d:(t,u)=>{bgGrad('#f4ecd0','#d9c79b');halftone(540,900,900,'#5a3a10',.1,34);cam(u,1.05,1,0,0,0,0);
  rr(540,860,820,520,28,'#fffaf0','#7a4a12',6);txt('BAHÇE SAATİ',540,700,130,GN);txt('İNGİLİZ DÖNEMİNDEN',540,820,60,DK);
  const h=Math.floor(lerp(9,10,eo(seg(t,WS(37),WS(39)))));clk(300,1360,150,9,0);clk(780,1360,150,10,0);txt('RESMÎ',300,1560,50,DK);txt('+1 SAAT',780,1560,50,RD);txt('KENDİ SAATİNİ KULLANIR',540,330,90,DK,{a:ez(seg(t,WS(32),WS(34)))})}},
{w:40,tr:'iris',d:(t,u)=>{view(84,28,34);bgGrad('#0b3a6a','#06234a');grid(70,'#7ab0ff',.13);india('#1a6a4a','#fff');
  const np=[[80,29],[84,28.6],[88,27.2],[88,26.4],[84,27],[80,28.2]].map(p=>pr(p[0],p[1]));x.beginPath();np.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle='#d6001c';x.fill();
  txt('NEPAL',540,300,170,'#fff',{st:'#06234a',sw:18});const k=eb(seg(t,WS(46),WS(50)));clk(540,1100,190,5,45);txt('+5:45',540,1440,160,'#ffd23c',{st:'#06234a',sw:18,a:k});txt('ÇEYREK SAAT FARK',540,1580,66,'#fff',{a:ez(seg(t,WS(51),WS(54)))})}},
{w:55,tr:'diag',fl:1,d:(t,u)=>{bgGrad('#2a0f00','#6a2a0a');cam(u,1.05,1,0,0,0,0);
  const g=eb(seg(t,WS(58),WS(60)));sun(300,700,120,'#ffd23c',t);x.save();x.globalAlpha=.5;circ(300,700,60,'#fff');x.restore();rr(780,700,360,300,24,'#ffd23c');txt('KARAR',780,700,90,DK);x.save();x.globalAlpha=g;arrow(420,700,600,700,'#fff',14);x.restore();
  txt('SAAT = KARAR',540,330,130,'#fff',{st:DK,sw:14});txt('GÜNEŞE DEĞİL',540,1200,100,'#ffd23c',{a:ez(seg(t,WS(58),WS(59)))});txt('KARARA UYAR',540,1340,140,'#fff',{st:DK,sw:16,a:ez(seg(t,WS(60),WS(61)))})}},
{w:62,tr:'irisB',d:(t,u)=>{bgGrad('#ff9a3c','#b3261e');halftone(540,900,900,'#000',.16,34);cam(u,1.06,1,0,0,0,0);
  const k=eb(seg(t,WS(62),WS(63)));txt('SEN',540,420,300,'#fff',{st:DK,sw:24,sc:k});clk(540,1000,230,Math.floor(t*.3)+3,(t*10)%60);txt('HANGİ SAATTE',540,1400,100,'#fff',{a:ez(seg(t,WS(64),WS(65)))});txt('YAŞIYORSUN?',540,1540,130,'#ffd23c',{st:DK,sw:16,a:ez(seg(t,WS(65),WS(66)))})}},
{w:67,tr:'iris',d:(t,u)=>CTA(t,69,'#ff9a3c','#b3261e',DK,RD)}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['TEK ÜLKE','TEK SAAT?',P.ink,RD,2.8],{fl:[],vig:.25,grain:.04}));
