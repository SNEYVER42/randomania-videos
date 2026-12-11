import math
def E(u):
 u=max(0,min(1,u));return u*u*(3-2*u)
def hx(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16) for i in (0,2,4))
def mx(a,b,u):
 a,b=hx(a),hx(b);return tuple(int(a[i]+(b[i]-a[i])*u) for i in range(3))
SKY='#CFEAE4';SOIL='#8A5A3C';SOILD='#6B4429';TRUNK='#5B3A24';ROOT='#C9A27A';MYC='#F3E3B0'
GREEN='#3E9B5B';GREEN2='#2F7F49';SUN='#F6B34B';RED='#E5533D';TEAL='#5DC3BA'
T=[150,360,570];GY=640
EDG=[[(100,770),(200,770)],[(200,770),(255,850),(360,860),(465,850),(520,770)],[(310,770),(360,830),(410,770)],[(200,770),(310,770)],[(410,770),(520,770)],[(520,770),(620,770)],[(310,770),(255,850)],[(410,770),(465,850)]]
RT=[[(150,GY),(150,700),(100,770)],[(150,700),(200,770)],[(360,GY),(360,700),(310,770)],[(360,700),(410,770)],[(570,GY),(570,700),(520,770)],[(570,700),(620,770)]]
def pt(poly,u):
 L=[math.dist(poly[i],poly[i+1]) for i in range(len(poly)-1)];tot=sum(L);d=u*tot
 for i,l in enumerate(L):
  if d<=l or i==len(L)-1:
   k=0 if l==0 else min(1,d/l);a,b=poly[i],poly[i+1];return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
  d-=l
def part(poly,r):
 if r>=1:return poly
 n=max(2,int(r*40));return [pt(poly,r*i/(n-1)) for i in range(n)]
def ground(c,sky=True):
 c.box((42,235,678,940),SKY if sky else SOIL,36)
 if sky:
  c.box((42,GY,678,940),SOIL,36);c.d.rectangle((42,GY,678,GY+60),fill=SOIL);c.d.rectangle((42,GY,678,GY+10),fill=GREEN2)
def tree(c,x,t,sc=1,tint=0,sway=1,rt=0):
 s=math.sin(t*1.6+x)*4*sway;h=190*sc;top=GY-h
 c.d.polygon([(x-14*sc,GY),(x+14*sc,GY),(x+8*sc+s*.3,top),(x-8*sc+s*.3,top)],fill=TRUNK)
 col=mx(GREEN,'#A3472E',tint);col2=mx(GREEN2,'#7C2E22',tint)
 for dx,dy,r,cc in [(-45,-10,62,col2),(45,-10,62,col2),(0,-45,78,col),(-20,10,55,col),(25,15,55,col)]:
  cx=x+dx*sc+s;cy=top+dy*sc;rr=r*sc;c.oval((cx-rr,cy-rr,cx+rr,cy+rr),cc)
def net(c,r=1,glow=0,t=0):
 for e in RT:
  p=part(e,E(r*1.4));
  if len(p)>1:c.line(p,ROOT,9)
 if glow:
  for e in EDG:c.line(part(e,1),mx(MYC,TEAL,.6),16)
 rr=E((r-.25)*1.4)
 for e in EDG:
  p=part(e,rr)
  if len(p)>1:c.line(p,MYC,5)
 if rr>.9:
  for n in [(100,770),(200,770),(310,770),(410,770),(520,770),(620,770),(255,850),(465,850),(360,860)]:c.oval((n[0]-8,n[1]-8,n[0]+8,n[1]+8),MYC,TRUNK,2)
def dot(c,p,col=SUN,r=9):c.oval((p[0]-r,p[1]-r,p[0]+r,p[1]+r),col,TRUNK,2)
def mush(c,x,y,sc=1):
 c.box((x-16*sc,y,x+16*sc,y+90*sc),'#F4E9D8',8,TRUNK,3)
 c.d.pieslice((x-80*sc,y-70*sc,x+80*sc,y+70*sc),180,360,fill=RED,outline=TRUNK,width=4)
 for dx,dy in [(-40,-25),(10,-45),(45,-18)]:c.oval((x+(dx-9)*sc,y+(dy-9)*sc,x+(dx+9)*sc,y+(dy+9)*sc),'#FFFFFF')
def bubble(c,x,y,txt,u,col='#FFFFFF'):
 if u<=0:return
 w=int(60*E(u));c.box((x-w,y-34*E(u),x+w,y+34*E(u)),col,22,TRUNK,3)
 if u>.8:c.text(txt,x,y,30,TRUNK)
def draw(c,t,d,s,p):
 k=s.get('id')
 if k=='forest':
  ground(c)
  for i,x in enumerate(T):tree(c,x,t,1,0)
  for i,x in enumerate(T):bubble(c,x,300,'...',(t-.5-i*.35)*2.5)
 elif k=='roots':
  ground(c);[tree(c,x,t,1) for x in T];net(c,(t-.2)/ (d-.8),0,t)
 elif k=='label':
  ground(c,False);mush(c,360,520,1.5);u=E((t-.35)/.5)
  c.box((130,745,590,845),'#FFFFFF',26,TRUNK,4);c.text('MİKORİZA',360,795,int(34+14*u),TRUNK)

 elif k=='sugar':
  ground(c);[tree(c,x,t,1 if i<2 else .55) for i,x in enumerate(T)];net(c,1)
  c.oval((90,260,150,320),SUN);path=[(150,520),(150,GY),(200,770),(310,770),(360,830),(410,770),(520,770),(570,GY),(570,560)]
  for j in range(9):dot(c,pt(path,((t*.16+j/9)%1)))
  c.box((190,262,530,312),'#FFFFFF',20,TRUNK,3);c.text('ŞEKER + BESİN',360,287,28,TRUNK)
 elif k=='alarm':
  ground(c);tint=E((t-.3)/1.4);[tree(c,x,t,1,tint if i==1 else 0) for i,x in enumerate(T)];net(c,1)
  if .3<t<2.5:
   for j in range(4):c.oval((330+j*14,420+(j%2)*30,340+j*14,430+(j%2)*30),'#222222')
  for tgt in (0,1):
   path=[(360,GY),(360,700),((310,770),(410,770))[tgt],((200,770),(520,770))[tgt],((150,700),(570,700))[tgt],(T[(0,2)[tgt]],GY)]
   u=(t-1.6)/3.2
   if 0<u<1:dot(c,pt(path,u),RED,13)
   if u>1:
    r=E((t-1.6-3.2)/.8)*115;x=T[(0,2)[tgt]];c.oval((x-r,380-r*.2-r,x+r,380-r*.2+r),None,TEAL,8)
 elif k=='debate':
  c.box((42,235,678,940),'#FFFFFF',36);ang=math.sin(t*1.7)*.2;cx,cy=360,560
  c.line([(cx,cy),(cx,820)],TRUNK,14);c.box((250,820,470,850),TRUNK,12)
  for sgn in (-1,1):
   ex=cx+sgn*210*math.cos(ang);ey=cy+sgn*210*math.sin(ang)*(1 if sgn>0 else 1)
  lx,ly=cx-210*math.cos(ang),cy-210*math.sin(ang);rx,ry=cx+210*math.cos(ang),cy+210*math.sin(ang)
  c.line([(lx,ly),(rx,ry)],TRUNK,12);
  for (x,y,lab) in [(lx,ly,'VAR'),(rx,ry,'?')]:
   c.line([(x,y),(x,y+100)],TRUNK,5);c.box((x-70,y+100,x+70,y+130),SUN,12,TRUNK,3);c.text(lab,x,y+70,44,TRUNK)
  c.text('TARTIŞMALI',360,300,50,RED)
 elif k=='erken':
  ground(c);[tree(c,x,t,1) for x in (170,550)]
  for j in range(10):
   u=j/10;x=250+u*220;y=480+math.sin(t*3+j)*8;c.oval((x-5,y-5,x+5,y+5),TRUNK)
  q=1+.12*math.sin(t*5);c.text('?',360,380,int(150*q),RED)
 elif k=='glow':
  ground(c);[tree(c,x,t,1) for x in T];net(c,1,1,t)
  for e in EDG:
   for j in range(3):dot(c,pt(e,(t*.25+j/3+hash(str(e[0]))%7*.1)%1),SUN,7)
 elif k=='cta':
  c.box((42,235,678,940),'#FFFFFF',36)
  for i,(x,y) in enumerate([(220,520),(500,440),(360,700)]):
   u=E((t-.2-i*.35)/.5);r=int(100*u)
   if r>0:
    c.box((x-r*1.1,y-r*.7,x+r*1.1,y+r*.7),[TEAL,SUN,'#F4A6A0'][i],34,TRUNK,4)
    if u>.8:c.text(['...','?','!'][i],x,y,80,TRUNK)
