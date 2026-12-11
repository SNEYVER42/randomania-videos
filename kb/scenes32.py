
import math
from kit import *
def draw(c,t,d,s,p):
    k=s['id']
    if k=='sat_float':
        card(c,'#EAF3FA');water(c,620,t);b=math.sin(t*2)*10;planet(c,360,590+b,110,'#E9C98B','#C99A5B',['#D4A86A','#F3DDB1','#D4A86A'])
        c.text('?',560,330,120,RED)
    elif k=='sat_gas':
        card(c,'#1B2340');planet(c,360,560,190,'#E9C98B','#C99A5B',['#D4A86A','#F3DDB1','#C9964F','#F3DDB1']);
        for i in range(10):
            a=t*.6+i*.63;x=360+math.cos(a)*270;y=560+math.sin(a)*120;lab='H' if i%2==0 else 'He';c.oval((x-24,y-24,x+24,y+24),[TEAL,SUN][i%2],INK,3);c.text(lab,x,y,24,INK)
        c.text('GAZ DEV',360,830,52,'#F5EEE5')
    elif k=='sat_scale':
        card(c,'#FFFFFF');u=E((t-.3)/1.2);ang=-.28*u;cx,cy=360,520
        c.line([(cx,cy),(cx,840)],INK,14);c.box((260,840,460,870),INK,12)
        lx,ly=cx-200*math.cos(ang),cy-200*math.sin(ang);rx,ry=cx+200*math.cos(ang),cy+200*math.sin(ang)
        c.line([(lx,ly),(rx,ry)],INK,12)
        c.box((lx-50,ly+40,lx+50,ly+140),'#4C9BD6',10,INK,4);c.text('1 g',lx,ly+90,36,'#FFFFFF');c.text('SU',lx,ly+165,30,INK)
        planet(c,rx,ry+80,52,'#E9C98B','#C99A5B',['#D4A86A']);c.text('0,7 g',rx,ry+175,36,INK)
    elif k=='sat_think':
        card(c,'#EAF3FA');
        for i in range(24):
            a=i/24*math.pi*2;c.oval((360+math.cos(a)*250-5,560+math.sin(a)*190-5,360+math.cos(a)*250+5,560+math.sin(a)*190+5),'#4C9BD6')
        q=1+.1*math.sin(t*5);c.text('?',360,560,int(190*q),RED);planet(c,360,820,50,'#E9C98B','#C99A5B',['#D4A86A'])
    elif k=='sat_burst':
        water(c,600,t);planet(c,360,560,100,'#E9C98B','#C99A5B',['#D4A86A','#F3DDB1'])
        u=E(t/d)
        for i in range(18):
            a=-math.pi*(.1+.8*i/17);r=60+u*260*(.6+.4*((i*7)%5)/4);x=360+math.cos(a)*r;y=600+math.sin(a)*r*1.1+u*u*120;c.oval((x-10,y-10,x+10,y+10),'#9FD3F5',INK,2)
    elif k=='sat_end':
        card(c,'#EAF3FA');water(c,600,t);b=math.sin(t*2.2)*12;planet(c,360,560+b,130,'#E9C98B','#C99A5B',['#D4A86A','#F3DDB1','#D4A86A','#F3DDB1'])
        c.box((170,262,550,322),'#FFFFFF',22,INK,3);c.text('TEORİDE: YÜZER',360,292,32,INK)
    elif k=='cta':
        card(c)
        for i,(x,y) in enumerate([(220,520),(500,440),(360,700)]):
            u=E((t-.2-i*.35)/.5);r=int(100*u)
            if r>0:
                c.box((x-r*1.1,y-r*.7,x+r*1.1,y+r*.7),[TEAL,SUN,'#F4A6A0'][i],34,INK,4)
                if u>.8:c.text(['...','?','!'][i],x,y,80,INK)
