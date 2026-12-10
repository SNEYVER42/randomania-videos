P={bg1:'#061a10',bg2:'#0e3a24',ink:'#d8ffd0',acc:'#7aff9a',acc2:'#ffb43c',paper:'#fff'};
const WS=i=>WD[i].s;const GN='#7aff9a',AM='#ffb43c',DK='#061a10';
function CTA(t,w,bg1,bg2,c1,c2){bgGrad(bg1,bg2);halftone(540,960,950,'#000',.12,36);const s=eb(seg(t,WS(w),WS(w)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,c1);txt('SIRADA?',0,50,150,c2);x.restore()}
const MC={E:'.',T:'-',A:'.-',N:'-.',S:'...',O:'---',I:'..',M:'--'};
function morse(cx,cy,code,t0,t,sz=28,col=GN){let px=cx-code.length*sz*.85/2;for(let i=0;i<code.length;i++){const k=clamp((t-t0-i*.12)*6);const w=code[i]=='-'?sz*2.4:sz;x.save();x.globalAlpha=k;x.fillStyle=col;x.shadowColor=col;x.shadowBlur=18;x.beginPath();x.roundRect(px,cy-sz/2,w,sz,sz/2);x.fill();x.restore();px+=w+sz*.7}}
function crt(){x.save();x.globalAlpha=.08;x.fillStyle='#000';for(let y=0;y<H0;y+=6)x.fillRect(0,y,W0,2);x.restore()}
function wireline(t,y,col='#c9a23a'){x.save();x.strokeStyle=col;x.lineWidth=6;x.beginPath();for(let i=0;i<=40;i++){const px=i*W0/40,py=y+Math.sin(i*.5)*30+ (i%2?0:0);i?x.lineTo(px,py):x.moveTo(px,py)}x.stroke();for(let i=0;i<5;i++){const f=(t*.4+i*.2)%1;circ(f*W0,y+Math.sin(f*40*.5)*30,10,'#ffd23c')}x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.1,0,0,0,0);bgGrad('#14100a','#2a2218');halftone(540,900,900,'#c9a23a',.06,36);
  const e=eo(seg(t,WS(8),WS(11)));wireline(t,900);wireline(t,980,'#8a6a20');pin2(100,1150,'WASHINGTON');pin2(980,1150,'BALTİMORE');
  const L=['24 MAYIS','1844'];txt('24 MAYIS',540,600,170,'#ffb43c',{st:DK,sw:20,a:ez(seg(t,WS(0),WS(2)))});txt(String(Math.round(lerp(1800,1844,eo(seg(t,WS(3),WS(6)))))),540,800,260,'#fff',{st:DK,sw:22});
  x.save();x.globalAlpha=ez(seg(t,WS(12),WS(15)));rr(540,1400,860,200,20,'rgba(0,0,0,.6)',AM,5);txt('İLK RESMÎ MESAJ',540,1400,70,AM);x.restore()}},
{w:16,tr:'iris',d:(t,u)=>{bgGrad('#061a10','#0e3a24');cam(u,1,1.06,0,0,0,0);crt();
  const msg='TANRI NELER YARATTI';const k=seg(t,WS(16),WS(18)+.5);const n=Math.floor(msg.length*clamp(k));txt(msg.slice(0,n)+(Math.floor(t*3)%2?'_':''),540,860,100,GN,{st:'#031208',sw:8});txt('"What hath God wrought"',540,1020,50,'#9ad0a8',{a:ez(seg(t,WS(16),WS(17)))});
  x.save();x.translate(540,1350);rr(0,0,520,60,10,'#8a6a20');rr(0,-70,150,60,30,'#c9a23a');x.restore()}},
{w:19,tr:'wipeD',d:(t,u)=>{bgGrad('#14100a','#2a2218');cam(u,1.04,1,0,0,0,0);
  txt('MORS',540,420,320,AM,{st:DK,sw:26,a:ez(seg(t,WS(20),WS(21)))});
  const rows=['• – • –  • – • –','–  •  –  •'];morse(540,820,'.-.-.-',WS(19),t,34);morse(540,980,'-...-.-',WS(21),t,34,AM);morse(540,1140,'..--..',WS(21)+.4,t,34);txt('ALFABE',540,1330,100,'#fff',{a:ez(seg(t,WS(21),WS(21)+.3))})}},
{w:22,tr:'bars',d:(t,u)=>{bgGrad('#061a10','#0e3a24');cam(u,1,1.05,0,0,0,0);crt();
  txt('AKILLI FİKİR',540,330,120,'#fff',{a:ez(seg(t,WS(22),WS(24)))});txt('SIK HARF',540,470,120,GN,{a:ez(seg(t,WS(28),WS(31)))});txt('= KISA İŞARET',540,610,100,AM,{a:ez(seg(t,WS(32),WS(35)))});
  const L=[['E',1,.12],['T',1,.09],['A',2,.08],['Q',4,.002]];L.forEach((l,i)=>{const k=eo(seg(t,WS(28)+i*.4,WS(28)+i*.4+.6));const y=820+i*190;txt(l[0],140,y,110,'#fff');morse(450,y,l[0]=='E'?'.':l[0]=='T'?'-':l[0]=='A'?'.-':'--.-',0,t+5,34);bar(780,y,300,26,l[2]*6*k,'#7aff9a')})}},
{w:36,tr:'iris',fl:1,d:(t,u)=>{bgGrad('#0a0a0a','#061a10');cam(u,1.08,1,0,0,0,0);
  const k=eb(seg(t,WS(36),WS(37)));txt('E',540,820,820,GN,{st:DK,sw:26,sc:k});const d=eb(seg(t,WS(38),WS(40)));x.save();x.shadowColor=GN;x.shadowBlur=60*d;circ(540,1350,70*d,GN);x.restore();txt('TEK NOKTA',540,1560,100,'#fff',{a:ez(seg(t,WS(38),WS(40)))})}},
{w:41,tr:'wipeL',d:(t,u)=>{bgGrad('#2a0a0a','#5a1010');crt();cam(u,1,1.06,0,0,0,0);
  const p=(Math.floor(t*2)%2==0);const s=[['.',.0],['.',.1],['.',.2]];txt('SOS',540,520,420,p?'#ff4a3a':'#a02a2a',{st:'#200',sw:26,sc:eb(seg(t,WS(43),WS(43)+.4))});
  morse(540,980,'...---...',WS(43),t,34,'#ff6a5a');stamp('SAVE OUR SOULS?',540,1400,80,'#e0301e',-.04,eb(seg(t,WS(47),WS(49))));x.save();x.globalAlpha=ez(seg(t,WS(50),WS(51)));x.strokeStyle='#fff';x.lineWidth=18;x.beginPath();x.moveTo(140,1280);x.lineTo(940,1520);x.stroke();x.restore()}},
{w:52,tr:'bars',d:(t,u)=>{bgGrad('#061a10','#0e3a24');crt();cam(u,1.05,1,0,0,0,0);
  const k=eb(seg(t,WS(52),WS(55)));txt('HİÇBİR ŞEYİN',540,520,130,'#fff',{a:ez(seg(t,WS(52),WS(54)))});txt('KISALTMASI',540,670,130,GN,{a:ez(seg(t,WS(54),WS(55)))});txt('DEĞİL',540,830,200,AM,{st:DK,sw:20,a:ez(seg(t,WS(55),WS(55)+.3))});
  const L=['• • •','– – –','• • •'];L.forEach((s,i)=>{const kk=eb(seg(t,WS(56)+i*.8,WS(56)+i*.8+.4));tiltCard(s,200+i*340,1300,280,200,'#0a2a18',GN,0,70,kk)})}},
{w:56,tr:'diag',d:(t,u)=>{bgGrad('#061a10','#0e3a24');crt();cam(u,1,1.06,0,0,0,0);
  txt('3 NOKTA',540,360,160,GN,{a:ez(seg(t,WS(56),WS(58)))});txt('3 ÇİZGİ',540,520,160,AM,{a:ez(seg(t,WS(58),WS(60)))});txt('3 NOKTA',540,680,160,GN,{a:ez(seg(t,WS(60),WS(61)))});
  morse(540,1000,'...---...',WS(56),t,40);txt('TANIMASI KOLAY',540,1300,100,'#fff',{st:DK,sw:14,a:ez(seg(t,WS(62),WS(65)))});txt('DİYE SEÇİLDİ',540,1440,100,AM,{a:ez(seg(t,WS(65),WS(67)))})}},
{w:68,tr:'wipeD',d:(t,u)=>{bgGrad('#14181f','#2a2f3a');cam(u,1.04,1,0,0,0,0);
  view(13.4,52.5,14);const y=Math.round(lerp(1900,1906,eo(seg(t,WS(68),WS(71)))));txt(String(y),540,330,300,'#fff',{st:'#000',sw:24});txt('BERLİN',540,520,150,AM,{a:ez(seg(t,WS(72),WS(73)))});txt('KABUL EDİLDİ',540,1000,110,GN,{st:DK,sw:16,a:ez(seg(t,WS(73),WS(74)))});stamp('ULUSLARARASI',540,1250,90,GN,-.05,eb(seg(t,WS(73),WS(75))))}},
{w:75,tr:'irisB',fl:1,d:(t,u)=>{bgGrad('#02060f','#0a2a4a');cam(u,1.08,1,0,0,0,0);
  const s=eo(seg(t,WS(75),WS(83)));x.save();x.translate(540,1000);x.rotate(.12*Math.sin(t*.7)+s*.18);x.fillStyle='#14181f';x.beginPath();x.moveTo(-420,40);x.lineTo(420,40);x.lineTo(360,130);x.lineTo(-360,130);x.fill();x.fillStyle='#fff';x.fillRect(-300,-80,600,120);x.fillRect(-180,-170,360,90);for(let i=0;i<4;i++)x.fillRect(-120+i*80,-260,36,90);x.restore();wave(1160+s*80,24,'#0a3a6a',t*1.5,2,160);x.fillStyle='#0a3a6a';x.fillRect(0,1190+s*80,W0,800);
  txt(String(Math.round(lerp(1900,1912,s))),540,330,260,'#fff',{st:'#000',sw:22});txt('TİTANİK',540,500,150,AM,{st:'#000',sw:18,a:ez(seg(t,WS(75),WS(76)))});morse(540,1560,'...---...',WS(82),t,30,'#ff6a5a')}},
{w:84,tr:'wipeL',d:(t,u)=>{bgGrad('#061a10','#0e3a24');crt();cam(u,1,1.05,0,0,0,0);
  const k=eo(seg(t,WS(88),WS(92)));for(let i=0;i<7;i++){const f=Math.sin(t*3+i*.7)*.5+.5;x.fillStyle=GN;const w=Math.max(4,f*210*k),px=130+i*115;x.fillRect(px,1000-w,50,w*2)}
  txt('EN ÜNLÜ YARDIM ÇAĞRISI',540,330,70,'#fff',{a:ez(seg(t,WS(84),WS(87)))});txt('BİR ANLAM DEĞİL',540,470,110,AM,{a:ez(seg(t,WS(88),WS(90)))});txt('BİR RİTİM',540,1480,200,GN,{st:DK,sw:20,a:ez(seg(t,WS(91),WS(92)))})}},
{w:93,tr:'iris',d:(t,u)=>CTA(t,95,'#061a10','#0e3a24',DK,GN)}
];
function pin2(px,py,l){circ(px,py,16,AM);txt(l,px,py+54,40,'#fff')}
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['SOS','HİÇBİR ŞEYİN KISALTMASI DEĞİL',P.ink,AM,2.6],{fl:[],vig:.3,grain:.05}));
