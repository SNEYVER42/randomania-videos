P={bg1:'#10052a',bg2:'#1c0b48',ink:'#fff',acc:'#ff3d9a',acc2:'#27e0ff',paper:'#fff'};
const WS=i=>WD[i].s;const PK='#ff3d9a',CY='#27e0ff',VI='#1c0b48';
function skyline(cx,base,s,t,sink=0,col='#2a1766'){x.save();x.translate(cx,base+sink);x.scale(s,s);const h=[260,420,330,520,380,300,460,280];for(let i=0;i<h.length;i++){x.fillStyle=col;x.fillRect(-440+i*110,-h[i],96,h[i]+400);x.fillStyle='rgba(255,230,120,.8)';for(let j=0;j<h[i]/60;j++)if((i*7+j*3)%4)x.fillRect(-424+i*110+(j%2)*44,-h[i]+20+Math.floor(j/1)*0,18,18)}x.restore()}
function city(cx,base,s,t,sink,col){x.save();x.translate(cx,base);x.scale(s,s);const h=[260,420,330,520,380,300,460,280];for(let i=0;i<8;i++){x.fillStyle=col;x.fillRect(-440+i*110,-h[i]+sink,96,h[i]+600);x.fillStyle='rgba(255,220,100,.85)';for(let j=0;j<7;j++)if((i+j)%3)x.fillRect(-424+i*110+(j%2)*46,-h[i]+sink+30+j*54,18,22)}x.restore()}
SC=[
{w:0,d:(t,u)=>{cam(u,1,1.12,0,0,0,40);bgGrad('#10052a','#3a0d6a');stars(t,60,4,'#ff9ad0');circ(820,330,110,'#ff7ac0');
  city(540,1100,1,t,lerp(0,160,ez(u)),'#2a1766');const wl=1130-ez(u)*180;x.fillStyle='rgba(39,224,255,.55)';wave(wl,14,'rgba(39,224,255,.6)',t,1.5,180);wave(wl+60,18,'rgba(14,120,180,.85)',t*1.2,2,140);
  txt('?',540,1000,10,'#fff')}},
{w:11,tr:'wipeD',d:(t,u)=>{view(112,-3.5,30);bgGrad('#0a3a6a','#0b2a52');grid(80,'#3a8abf',.18);land('#31207a','#9a7cff',['su','jv','bo'],4);
  const k=eb(seg(t,WS(11),WS(11)+.5));pin(106.8,-6.2,'CAKARTA',k,PK,54);ring(pr(106.8,-6.2)[0],pr(106.8,-6.2)[1]-34,260,(t*1.2)%1,PK,6);
  txt(num(seg(t,WS(12),WS(14)+.4),0,10)+'+',540,360,320,'#fff',{st:VI,sw:26});txt('MİLYON İNSAN',540,540,86,CY)}},
{w:17,tr:'iris',d:(t,u)=>{bgGrad('#14073a','#2a0f5a');cam(u,1,1.05,0,0,0,0);
  const e=seg(t,WS(17),WS(22));const dip=num(e,0,5,0);txt('YILDA',540,300,90,CY);txt('~'+dip+' CM',540,470,280,PK,{st:VI,sw:24});
  for(let i=0;i<6;i++){const yy=1500-i*0+0;const d=clamp(e*6-i)*i*0;}
  const base=1050,w=110;for(let i=0;i<7;i++){const k=clamp(e*7-i);rr(120+i*138,base+k*i*34,w,520,10,'#3a2486',CY,4);txt('+'+(i*5)+'cm',120+i*138,base-34+k*i*34,30,'#fff',{a:k})}
  line(60,base+0,1020,base,CY,6,[20,12])}},
{w:23,tr:'wipeL',d:(t,u)=>{bgGrad('#0a2a5a','#10052a');
  const n=12,m=8,sz=84,ox=540-n*sz/2,oy=640;const e=eo(seg(t,WS(24),WS(26)+.4));const wet=Math.floor(e*0.4*n*m);
  let c=0;for(let j=0;j<m;j++)for(let i=0;i<n;i++){const idx=(m-1-j)*n+i;const wetCell=idx<wet+0&&(j>=m-4);x.fillStyle=((m-1-j)*n+i)<(0.4*n*m*e)?'rgba(39,224,255,.75)':'#2a1766';x.fillRect(ox+i*sz+2,oy+j*sz+2,sz-4,sz-4)}
  txt('%'+num(seg(t,WS(25),WS(26)+.4),0,40),540,330,330,PK,{st:VI,sw:26});txt('DENİZ SEVİYESİNİN ALTINDA',540,1450,64,CY,{a:ez(seg(t,WS(27),WS(28)))})}},
{w:30,tr:'wipeR',d:(t,u)=>{bgGrad('#1a0d3f','#0a0620');
  x.fillStyle='#4a3a2a';x.fillRect(0,820,W0,300);x.fillStyle='#2a2018';x.fillRect(0,1120,W0,800);
  const e=seg(t,WS(34),WS(45));const wl=lerp(930,1130,ez(e));x.fillStyle='rgba(39,160,255,.55)';x.fillRect(0,wl,W0,1920-wl);
  const sink=ez(e)*130;city(540,820+sink,.8,t,0,'#3a2486');x.fillStyle='#4a3a2a';x.fillRect(0,820+sink,W0,1100);x.fillStyle='rgba(39,160,255,.55)';x.fillRect(0,wl+sink*.6,W0,1920);
  for(let i=0;i<3;i++){const px=200+i*340;x.fillStyle='#ddd';x.fillRect(px-14,720+sink,28,300);rr(px,700+sink,60,34,6,'#bbb');for(let k=0;k<4;k++){const f=((t*2+i+k*.25)%1);circ(px,1000+f*180,10*(1-f),CY)}}
  txt('YER ALTI SUYU',540,300,130,'#fff',{st:VI,sw:18});txt('ÇEKİLDİ → ZEMİN OTURDU',540,430,66,PK)}},
{w:46,tr:'bars',fl:1,d:(t,u)=>{bgGrad(PK,'#6a0f5a');halftone(540,900,900,'#000',.2,34);cam(u,1.08,1,0,0,0,0);
  const yr=Math.round(lerp(2015,2019,eo(seg(t,WS(46),WS(50)))));txt(String(yr),540,420,330,'#fff',{st:VI,sw:26});
  card(540,980,760,360,'#fffaf0',-.03);txt('BAŞKENT',540,900,110,VI,{rot:-.03});txt('TAŞINIYOR',540,1030,120,PK,{rot:-.03});
  stamp('KARAR',560,1250,80,'#b3001a',.05,eb(seg(t,WS(51),WS(52)+.3)))}},
{w:55,tr:'iris',d:(t,u)=>{lerpView([112,-2,22],[112,-2,14],u);bgGrad('#0a3a6a','#0b2a52');land('#31207a','#9a7cff',['su','jv','bo'],4);
  const a=pr(106.8,-6.2),b=pr(116.7,-0.9);const L=eo(seg(t,WS(55),WS(60)+.5));circ(a[0],a[1],14,PK,'#fff',4);txt('CAKARTA',a[0],a[1]+54,46,'#fff',{st:'#000'});
  line(a[0],a[1],lerp(a[0],b[0],L),lerp(a[1],b[1],L),CY,9,[20,12]);if(L>.9){pin(116.7,-0.9,'NUSANTARA',eb(seg(t,WS(57),WS(57)+.4)),CY,50)}
  txt('1000+ KM',540,330,230,'#fff',{st:VI,sw:24,a:ez(seg(t,WS(60),WS(60)+.4))});txt('BORNEO ADASI',540,480,70,CY,{a:ez(seg(t,WS(58),WS(58)+.3))})}},
{w:64,tr:'wipeL',d:(t,u)=>{bgGrad('#ffd23c','#ff8a3c');halftone(540,900,800,'#000',.12,36);cam(u,1.04,1,0,0,0,0);
  const mv=eo(seg(t,WS(64),WS(70)));x.save();x.translate(lerp(150,900,mv),1090);x.fillStyle='#fffaf0';x.fillRect(-140,-240,280,200);x.fillRect(-170,-260,340,30);for(let i=0;i<5;i++)x.fillRect(-120+i*52,-230,20,190);x.fillStyle=VI;x.fillRect(-170,-50,340,60);circ(-100,60,40,'#111');circ(100,60,40,'#111');x.restore();
  txt('KURTARAMADI',540,320,180,VI,{st:'#fff',sw:20});txt('TAŞIMAYI SEÇTİ',540,470,130,'#b3001a',{st:'#fff',sw:16,a:ez(seg(t,WS(68),WS(69)))})}},
{w:71,tr:'iris',d:(t,u)=>{bgGrad(PK,'#6a0f5a');halftone(540,960,950,'#000',.2,36);const s=eb(seg(t,WS(71),WS(71)+.5));x.save();x.translate(540,860);x.scale(s,s);x.fillStyle='#fff';x.beginPath();x.roundRect(-380,-200,760,340,50);x.fill();x.beginPath();x.moveTo(-60,140);x.lineTo(-120,230);x.lineTo(40,140);x.fill();txt('HANGİ KONU',0,-80,110,VI);txt('SIRADA?',0,50,150,PK);x.restore()}}
];
setup(WORDS,SC,DUR);boot(t=>seekMain(t,['CAKARTA','BATIYOR',P.ink,PK,2.8],{fl:[]}));
