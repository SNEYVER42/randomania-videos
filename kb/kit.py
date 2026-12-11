import math
from base import E,mx,hx,bubble,dot,TRUNK,SUN,RED,TEAL
INK='#20304A'
def card(c,col='#FFFFFF'):c.box((42,235,678,940),col,36)
def planet(c,x,y,r,col,ring=None,bands=None,t=0):
    if ring:c.d.ellipse((x-r*1.9,y-r*.38,x+r*1.9,y+r*.38),outline=ring,width=int(max(6,r*.08)))
    c.oval((x-r,y-r,x+r,y+r),col,INK,4)
    for i,bc in enumerate(bands or []):
        yy=y-r*.5+i*r*.45;hw=math.sqrt(max(0,r*r-(yy-y)**2));c.d.line((x-hw+6,yy,x+hw-6,yy),fill=bc,width=int(r*.14))
    if ring:c.d.arc((x-r*1.9,y-r*.38,x+r*1.9,y+r*.38),180,360,fill=ring,width=int(max(6,r*.08)))
def water(c,y0,t,col='#4C9BD6',deep='#2F6FA8'):
    c.d.rectangle((42,y0,678,900),fill=col);c.box((42,860,678,940),deep,36);c.d.rectangle((42,y0,678,880),fill=col)
    pts=[(x,y0+math.sin(x/38+t*3)*8) for x in range(42,680,12)];c.line(pts,'#E8F6FF',6)
def stars(c,t,n=40,col='#F5EEE5'):
    for i in range(n):
        x=60+(i*137)%600;y=250+(i*89)%670;r=2+(i%3);a=.5+.5*math.sin(t*2+i);c.oval((x-r,y-r,x+r,y+r),mx('#1B2340',col,.3+.6*a))
def face(c,x,y,r,mood='ok',mouth=0,col='#F8E3C5'):
    c.oval((x-r,y-r,x+r,y+r),col,INK,5)
    ey=y-r*.15
    for sx in (-1,1):
        c.oval((x+sx*r*.38-r*.09,ey-r*.09,x+sx*r*.38+r*.09,ey+r*.09),INK)
    if mouth>0:c.oval((x-r*.28,y+r*.22,x+r*.28,y+r*.22+r*.6*mouth),'#7A2E2E',INK,4)
    elif mood=='sad':c.line([(x-r*.3,y+r*.5),(x,y+r*.35),(x+r*.3,y+r*.5)],INK,6)
    else:c.line([(x-r*.3,y+r*.4),(x,y+r*.55),(x+r*.3,y+r*.4)],INK,6)
def phone(c,x,y,w,h,col='#20304A'):
    c.box((x-w/2,y-h/2,x+w/2,y+h/2),col,34,'#8896AE',5);c.box((x-w/2+14,y-h/2+30,x+w/2-14,y+h/2-30),'#EAF3FA',14)
def ab(c,t,d,dark=False):
    c.box((42,235,678,940),'#15122A' if dark else '#FFFFFF',36)
    for i,(lab,col,y) in enumerate([('A',TEAL,330),('B',SUN,640)]):
        u=E((t-(.15 if i==0 else d*.5))/.45)
        if u>0:
            c.box((90,y,630,y+230*u),col,40,INK,5)
            if u>.8:c.text(lab,360,y+115,170,INK)
def tardi(c,x,y,sc=1,rot=0,tun=0,col='#C9B79A'):
    w=110*sc*(1-.45*tun);h=70*sc*(1-.3*tun)
    for i in range(4):
        for sx in (-1,1):
            lx=x+sx*w*.1+(i-1.5)*w*.3;c.line([(lx,y+h*.7),(lx+sx*6,y+h*1.15)],INK,int(8*sc))
    c.oval((x-w,y-h,x+w,y+h),col,INK,5)
    for i in range(3):c.d.arc((x-w*.6+i*w*.4,y-h*.8,x-w*.2+i*w*.4,y+h*.8),270,90,fill=INK,width=3)
    if not tun:c.oval((x+w*.7,y-h*.3,x+w*.85,y-h*.1),INK)
