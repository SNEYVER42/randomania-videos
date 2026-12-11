
import math
from kit import *
def f_cta(c,t,d,s):
    card(c)
    for i,(x,y) in enumerate([(220,520),(500,440),(360,700)]):
        u=E((t-.2-i*.35)/.5);r=int(100*u)
        if r>0:
            c.box((x-r*1.1,y-r*.7,x+r*1.1,y+r*.7),[TEAL,SUN,'#F4A6A0'][i],34,INK,4)
            if u>.8:c.text(['...','?','!'][i],x,y,80,INK)
def f_ab(c,t,d,s):ab(c,t,d,s.get('dark',False))
# ---- s33 su ayisi
def f_tg_space(c,t,d,s):card(c,'#1B2340');stars(c,t);tardi(c,360+math.sin(t)*30,560+math.cos(t*1.3)*20,1.6)
def f_tg_name(c,t,d,s):
    card(c,'#EFE6D2');tardi(c,360,520,1.9);c.box((150,730,570,820),'#FFFFFF',24,INK,4);c.text('SU AYISI',360,775,46,INK)
def f_tg_dry(c,t,d,s):
    card(c,'#EFE6D2');u=E((t-.5)/(d-1.2));tardi(c,360,540,1.8-.4*u,0,u)
    for i in range(7):
        y=300+((t*90+i*60)%260);x=200+i*50;a=max(0,1-u*1.4)
        if a>0:c.oval((x-9,y-9,x+9,y+9),mx('#EFE6D2','#4C9BD6',a))
    c.text('KURUYUNCA: TOP',360,830,40,INK)
def f_tg_tough(c,t,d,s):
    card(c,'#FFFFFF');tardi(c,360,590,1.4,0,1)
    c.oval((120,300,230,410),'#F6B34B',INK,4);c.text('SICAK',175,455,28,INK)
    c.text('*',360,350,120,'#4C9BD6');c.text('SOĞUK',360,455,28,INK)
    for r in (30,55,80):c.d.arc((520-r,355-r,520+r,355+r),0,360,fill=RED,width=6)
    c.text('RADYASYON',520,455,26,INK)
def f_tg_exp(c,t,d,s):
    card(c,'#0B1022');stars(c,t,60);c.oval((200,700,520,1020),'#2F6FA8');tardi(c,360+math.sin(t*1.5)*40,470,1.2,0,.7)
    c.box((220,262,500,322),'#FFFFFF',20,INK,3);c.text('2007 DENEYİ',360,292,32,INK)
def f_tg_water(c,t,d,s):
    card(c,'#EAF3FA');u=E((t-1.0)/2.0);tardi(c,360,560,1.2+.6*u,0,1-u)
    for i in range(6):
        y=300+((t*70+i*50)%250)*(1-.0);c.oval((180+i*70-8,y-10,180+i*70+8,y+10),'#4C9BD6')
    c.text('BEKLE → SU → YAŞA',360,840,38,INK)
# ---- s34 kedi
def cat(c,x,y,r,mood='ok',t=0,vib=0):
    x+=math.sin(t*60)*vib
    c.d.polygon([(x-r*.9,y-r*.2),(x-r*.7,y-r*1.25),(x-r*.1,y-r*.8)],fill='#E0A15A',outline=INK)
    c.d.polygon([(x+r*.9,y-r*.2),(x+r*.7,y-r*1.25),(x+r*.1,y-r*.8)],fill='#E0A15A',outline=INK)
    c.oval((x-r,y-r,x+r,y+r),'#E0A15A',INK,5)
    for sx in (-1,1):
        c.oval((x+sx*r*.4-r*.12,y-r*.2-r*.16,x+sx*r*.4+r*.12,y-r*.2+r*.16),'#FFFFFF' if mood=='scared' else INK)
    c.d.polygon([(x-r*.08,y+r*.1),(x+r*.08,y+r*.1),(x,y+r*.2)],fill='#E58A8A')
    if mood=='sad':c.line([(x-r*.25,y+r*.5),(x,y+r*.35),(x+r*.25,y+r*.5)],INK,5)
    else:c.line([(x-r*.25,y+r*.35),(x,y+r*.5),(x+r*.25,y+r*.35)],INK,5)
    for sx in (-1,1):
        for dy in (-.05,.1):c.line([(x+sx*r*.3,y+r*(.25+dy)),(x+sx*r*.95,y+r*(.15+dy*2))],INK,3)
def f_cat_head(c,t,d,s):
    card(c,'#F5EEE5');cat(c,360,560,170,'ok',t,2)
    for i in range(3):
        u=((t*.8+i/3)%1);r=210+u*120;c.d.arc((360-r,560-r,360+r,560+r),-35,35,fill=mx('#20304A','#F5EEE5',u),width=6)
    c.text('?',590,330,110,RED)
def f_cat_moods(c,t,d,s):
    card(c,'#F5EEE5')
    for i,(m,lab) in enumerate([('ok','STRES'),('scared','KORKU'),('sad','ACI')]):
        x=190+i*170;cat(c,x,560,75,m,t,1.5);c.text(lab,x,700,26,INK)
def f_cat_hz(c,t,d,s):
    card(c,'#FFFFFF');pts=[(x,560+math.sin(x/16-t*10)*70) for x in range(60,660,6)];c.line(pts,TEAL,8)
    c.box((200,720,520,810),SUN,24,INK,4);c.text('25–50 Hz',360,765,48,INK)
def f_cat_bone(c,t,d,s):
    card(c,'#FFFFFF');g=.5+.5*math.sin(t*3)
    c.box((190,520,530,580),'#F5EEE5',28,INK,5)
    for x in (190,530):
        for y in (520,580):c.oval((x-34,y-34,x+34,y+34),'#F5EEE5',INK,5)
    c.oval((300,500,420,600),mx('#F5EEE5','#8EE0A8',g),None);c.text('?',360,740,150,RED)
def f_cat_calm(c,t,d,s):
    card(c,'#EAF3FA');cat(c,360,560,150,'ok',t,1);c.text('zzz',520,360,50,INK)
# ---- s35 esneme
def f_yw_face(c,t,d,s):
    card(c,'#FFF3E0');u=E((t-.3)/.8);v=E((t-1.6)/.8)
    face(c,210,560,120,'ok',u);face(c,510,560,120,'ok',v)
    if u>.5:c.arrow((300,470),(420,470),RED)
def f_yw_heart(c,t,d,s):
    card(c,'#FFF3E0');face(c,200,580,100,'ok',E((t-.3)/.6));face(c,520,580,100,'ok',E((t-1.4)/.6))
    h=1+.1*math.sin(t*5);c.text('♥',360,430,int(150*h),RED)
def f_yw_q(c,t,d,s):
    card(c,'#F4EAFD');c.oval((190,360,530,640),'#E9B6D6',INK,6)
    for i in range(5):c.d.arc((230+i*50,400,330+i*30,520),200,340,fill=INK,width=4)
    q=1+.1*math.sin(t*5);c.text('?',360,500,int(160*q),RED);c.text('AYNA NÖRON',360,760,44,INK)
def f_yw_cool(c,t,d,s):
    card(c,'#F4EAFD');c.oval((190,360,530,640),'#E9B6D6',INK,6)
    h=E((t-.3)/2);c.box((560,340,610,720),'#FFFFFF',24,INK,4);c.box((572,720-340*(1-h*.6)+0,598,712),mx(RED,TEAL,h),12)
    c.text('ISI?',360,780,60,INK)
def f_yw_you(c,t,d,s):
    card(c,'#FFF3E0');face(c,360,560,200,'ok',.5+.5*math.sin(t*2)*.5+.3);c.text('SEN?',360,860,64,RED)
# ---- s36 tunel
def earth(c,x=360,y=580,r=260):
    c.oval((x-r,y-r,x+r,y+r),'#5FAE6B',INK,6);c.oval((x-r*.78,y-r*.78,x+r*.78,y+r*.78),'#B8794A');c.oval((x-r*.32,y-r*.32,x+r*.32,y+r*.32),'#F08A3C')
    c.line([(x,y-r),(x,y+r)],'#FFFFFF',14)
def f_tn_earth(c,t,d,s):
    card(c,'#10172E');stars(c,t,30);earth(c);face(c,360,300,26)
def f_tn_fall(c,t,d,s):
    card(c,'#10172E');earth(c);u=E(t/d)*.5;y=320+(840-320)*u*u*2 if u<.25 else 320+(840-320)*(.125+(u-.25)*2*.6);c.oval((344,y-16,376,y+16),SUN,INK,3)
def f_tn_center(c,t,d,s):
    card(c,'#10172E');earth(c);c.oval((344,564,376,596),SUN,INK,3);c.text('EN HIZLI',360,860,56,SUN)
def f_tn_far(c,t,d,s):
    card(c,'#10172E');earth(c);u=E(t/d);y=580+250*math.sin(u*math.pi/2);c.oval((344,y-16,376,y+16),SUN,INK,3);c.text('YAVAŞLA',360,880,52,TEAL)
def f_tn_time(c,t,d,s):
    card(c,'#FFFFFF');c.oval((160,330,560,730),'#F5EEE5',INK,8)
    a=-math.pi/2+E(t/d)*2*math.pi*38/60;c.line([(360,530),(360+160*math.cos(a),530+160*math.sin(a))],RED,10);c.text('38 dk',360,820,90,INK)
def f_tn_pend(c,t,d,s):
    card(c,'#10172E');earth(c);y=580+250*math.sin(t*2.2);c.oval((344,y-16,376,y+16),SUN,INK,3)
def f_tn_hot(c,t,d,s):
    card(c,'#2A0F0F');earth(c);g=.5+.5*math.sin(t*4);c.oval((360-85-g*10,580-85-g*10,360+85+g*10,580+85+g*10),RED);c.text('BİNLERCE DERECE',360,880,44,'#FFE0B0')
def f_tn_depth(c,t,d,s):
    card(c,'#FFFFFF');c.box((150,330,570,380),'#B8794A',8,INK,4);c.text('6371 km',360,420,44,INK)
    c.box((355,330,365,334+max(6,E(t/d)*8)),RED);c.text('12 km',360,520,44,RED);c.text('(çizgi kadar)',360,580,30,INK)

def draw(c,t,d,s,p):
    k=s['id']
    f=globals().get('f_'+k)
    if f:f(c,t,d,s)
    else:raise KeyError(k)

# ---- s37 okyanus
def ocean(c,t,d,s,top='#4C9BD6',bot='#050A18'):
    card(c,bot)
    for i in range(8):
        y=235+i*89;c.box((42,y,678,y+90),mx(top,bot,i/7),0)
def f_oc_dark(c,t,d,s):
    card(c,'#04070F');u=E(t/d)
    for i in range(14):
        x=70+(i*53)%580;y=300+(i*97)%600;a=.5+.5*math.sin(t*3+i)
        if i%3==0:c.oval((x-5,y-5,x+5,y+5),mx('#04070F','#8EE0F0',a))
    c.text('IŞIK YOK',360,590,80,'#8896AE')
def f_oc_depth(c,t,d,s):
    ocean(c,t,d,s);u=E(t/d);y=260+u*620;c.oval((340,y-14,380,y+14),SUN,INK,3)
    c.text('11 km',590,900,34,'#FFFFFF')
def f_oc_press(c,t,d,s):
    card(c,'#0B1022');u=.5+.5*math.sin(t*3)
    c.box((250,380+u*40,470,700-u*40),'#B8D8EE',30,INK,5);c.text('x1000',360,880,90,RED)
    for sx in (-1,1):c.arrow((360+sx*230,540),(360+sx*150,540),RED)
def f_oc_amph(c,t,d,s):
    card(c,'#050A18');x=360+math.sin(t*1.3)*60;y=640
    c.oval((x-90,y-45,x+90,y+45),'#E0A88A',INK,5)
    for i in range(5):
        c.d.arc((x-80+i*32,y-40,x-30+i*32,y+40),270,90,fill=INK,width=3);c.line([(x-60+i*30,y+40),(x-70+i*30,y+75)],'#E0A88A',6)
    c.text('AMFİPOD',360,330,52,'#FFFFFF')
def f_oc_vent(c,t,d,s):
    card(c,'#050A18');c.box((250,800,470,900),'#4A3A2E',20)
    for i in range(9):
        u=((t*.5+i/9)%1);x=360+math.sin(u*9+i)*30+(i-4)*9;y=800-u*480
        c.oval((x-16,y-16,x+16,y+16),mx('#FF8A3C','#050A18',u))
    c.text('KİMYASAL ENERJİ',360,310,38,'#FFE0B0')
def f_oc_few(c,t,d,s):
    card(c,'#050A18')
    for i in range(6):
        x=110+i*100;y=860;c.box((x-40,y-20,x+40,y+40),'#2A3A52',10)
    c.box((150,820,230,880),'#4A3A2E',10);c.text('HER YERDE DEĞİL',360,360,44,'#FFFFFF')
def f_oc_snow(c,t,d,s):
    card(c,'#050A18')
    for i in range(24):
        x=80+(i*61)%560;y=240+((t*70+i*53)%690);c.oval((x-6,y-6,x+6,y+6),'#E8E2D0')
    c.text('YUKARIDAN YAĞAN',360,880,40,'#FFFFFF')
# ---- s38 zarf
def env(c,x,y,w=260,h=170,op=0,col='#F3E3B8'):
    c.box((x-w/2,y-h/2,x+w/2,y+h/2),col,10,INK,5)
    c.line([(x-w/2,y-h/2),(x,y+h*.1*(1-op)-h*op*.1),(x+w/2,y-h/2)],INK,5)
def door(c,x=360,y=700,w=240,h=420,glow=0):
    c.box((x-w/2,y-h,x+w/2,y),'#7A4E2D',10,INK,6);c.oval((x+w/2-50,y-h/2-12,x+w/2-26,y-h/2+12),SUN,INK,3)
    if glow:c.box((x-w/2+20,y-h+20,x+w/2-20,y-h+90),mx('#7A4E2D','#FFE9A8',glow),6)
def f_ev_door(c,t,d,s):
    card(c,'#2B2540');door(c,360,820);u=E(t/1.2);env(c,360,880-60*(1-u)+0,200,130)
def f_ev_hand(c,t,d,s):
    card(c,'#F3E3B8');c.text('Ben',360,520,170,INK);c.line([(160,640),(560,640)],RED,6)
def f_ev_open(c,t,d,s):
    card(c,'#2B2540');u=E(t/(d*.6));env(c,360,640,280,190,u);c.box((250,520-150*u,470,640),'#FFFFFF',6,INK,4)
def f_ev_letter(c,t,d,s):
    card(c,'#F3E3B8')
    for i in range(6):c.line([(130,380+i*60),(590,380+i*60+(0 if i%2 else 8))],INK,5)
def f_ev_line(c,t,d,s):
    card(c,'#F3E3B8');c.text('BU AKŞAM',360,430,70,INK);c.text('KAPIYI KİMSEYE',360,540,56,INK);c.text('AÇMA',360,650,100,RED)
def f_ev_date(c,t,d,s):
    card(c,'#F3E3B8');c.box((140,380,580,640),'#FFFFFF',20,INK,5);c.text('BUGÜN',360,470,64,INK);c.text('?',360,580,140,RED)
def f_ev_bell(c,t,d,s):
    card(c,'#2B2540');door(c,360,860,260,460,.5+.5*math.sin(t*10));c.text('♪',560,420+math.sin(t*12)*14,100,SUN);c.text('ZİL',200,420,60,'#FFFFFF')
# ---- s39 anahtar
def key(c,x,y,sc=1,col='#C9A24A'):
    c.oval((x-60*sc,y-60*sc,x+20*sc,y+20*sc),col,INK,5);c.oval((x-34*sc,y-34*sc,x-6*sc,y-6*sc),'#EFE6D2',INK,3)
    c.line([(x+20*sc,y-20*sc),(x+190*sc,y-20*sc)],col,int(18*sc));c.line([(x+150*sc,y-20*sc),(x+150*sc,y+20*sc)],col,int(16*sc))
def f_ky_find(c,t,d,s):
    card(c,'#EFE6D2');c.box((42,760,678,940),'#8E8E88',0);key(c,260,620+math.sin(t*2)*8,1.2)
def f_ky_tag(c,t,d,s):
    card(c,'#EFE6D2');key(c,230,560,1.1);c.box((300,640,540,760),'#FFFFFF',14,INK,4);c.text('ADRES',420,700,44,INK)
def f_ky_walk(c,t,d,s):
    card(c,'#2B3A55');u=E(t/d)
    for i in range(5):
        w=60+i*40;c.box((360-w*(1-u*.3),300+i*50,360+w*(1-u*.3),340+i*50),mx('#1B2340','#3A4C6E',i/5),0)
    face(c,360+(0)*u,820-u*260,50-u*14)
def f_ky_lock(c,t,d,s):
    card(c,'#2B2540');door(c,360,860,260,460);key(c,300,620,.7)
def f_ky_sign(c,t,d,s):
    card(c,'#2B2540');door(c,360,860,260,460);u=E(t/.8);c.box((190,260,530,260+110*u),'#F3E3B8',12,INK,5)
    if u>.8:c.text('SOYADIN',360,315,48,INK)
def f_ky_never(c,t,d,s):
    card(c,'#2B2540');door(c,360,860,260,460);c.text('?',360,470,230,RED)
# ---- s40 mesaj
def f_ms_msg(c,t,d,s):
    card(c,'#10172E');phone(c,360,590,300,560)
    u=E(t/.6);c.box((240,420,480,420+110*u),'#DCE8F2',24,INK,3)
    if u>.8:c.text('Evdesin, değil mi?',360,475,19,INK)
def f_ms_silent(c,t,d,s):
    card(c,'#10172E');phone(c,360,590,300,560);c.text('...',360,590,120,'#8896AE')
def f_ms_light(c,t,d,s):
    card(c,'#10172E');phone(c,360,520,260,420);c.box((250,420,470,560),'#DCE8F2',20,INK,3);c.text('Işığın yanıyor.',360,490,19,INK)
    c.oval((300,820,420,880),mx('#FFE9A8','#10172E',.5-.5*math.sin(t*4)*.3))
def f_ms_home(c,t,d,s):
    card(c,'#10172E');c.box((200,500,520,860),'#2A3350',10,INK,5);c.box((290,590,430,730),'#FFE9A8',6,INK,5);c.line([(360,590),(360,730)],INK,4)
def f_ms_window(c,t,d,s):
    card(c,'#10172E');c.box((200,320,520,780),'#2A3350',10,INK,5);u=E(t/d)
    c.box((220,340,360-u*110,760),'#7A3E5C',6);c.box((360+u*110,340,500,760),'#7A3E5C',6)
def f_ms_behind(c,t,d,s):
    card(c,'#0B0F1C');phone(c,360,620,260,420);c.text('Şimdi arkana bak.',360,600,20,INK)
    u=.5+.5*math.sin(t*3);c.oval((330,300,390,380),mx('#0B0F1C','#3A4258',u));c.box((300,380,420,520),mx('#0B0F1C','#3A4258',u),20)
