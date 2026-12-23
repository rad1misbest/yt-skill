"""Everything an episode shares. An episode file starts with: from kit import *
Shots are functions f(t,u): t = film time, u = seconds since the cut."""
import json,os
from props import *
import cast
B=.388889;FPS=30                        # one beat of the opening pulse
CAPY=1344                               # caption baseline at 70 % of the height
class TL:d=None
def load():TL.d=json.load(open('timeline.json'));return TL.d
def L(q):return TL.d['lines'][q] if isinstance(q,int) else next(l for l in TL.d['lines'] if l['tag']==q)
S=lambda q:L(q)['s'];E=lambda q:L(q)['e'];w=lambda q,k:L(q)['words'][k]['s']
def at(tag,off=0):
    """start of a line plus beats; 'w3' = the beat nearest to word 3 of that line"""
    if isinstance(off,str):return round(w(tag,int(off[1:]))/B)*B
    return S(tag)+off*B if S(tag)>.2 else off*B
ss=lambda a,b,t:(lambda x:x*x*(3-2*x))(max(0,min(1,(t-a)/(b-a))))
def cam(x,y,z,t=0,p=0,sh=0):
    z=z*(1+p);x=max(W/2/z,min(W-W/2/z,x));y=max(H/2/z,min(H-H/2/z,y));push(W/2-x*z+sh*9*sin(t*61),H/2-y*z+sh*9*cos(t*53),z)
def hud(lab,fr,v,t,word='REGRET'):clock(205,335,lab,fr,1,t);gauge(868,372,v,1,t,word)
class SET:                              # an episode changes these, never the functions below
    place=staticmethod(lambda t:(room(t),plant(955,1620,.95,t)))
    actor=staticmethod(lambda t,**k:man(470,1245,1,t,**k))
    face=(470,745)                      # where the face is when the actor stands or sits
def stage(t,cx=540,cy=960,z=1,p=0,sh=0,**k):cam(cx,cy,z,t,p,sh);SET.place(t);shadowman(470,1650);SET.actor(t,**k);pop()
def wide(lab=None,fr=0,v=0,**k):
    def f(t,u):stage(t,540,960,1,.045*u,k.get('shake',0)*.15,**k);lab and hud(lab,fr,v,t)
    return f
def close(z=2.2,push_=.09,dx=0,dy=0,sh=0,**k):
    def f(t,u):stage(t,SET.face[0]+dx,SET.face[1]+dy,z,push_*u,sh,**k)
    return f
def trust(t,u):stage(t,SET.face[0],SET.face[1]-50,2.6,.10*u,mood=0,mouth='smirk',blink=.22<u<.30)
def laugh(z):
    def f(t,u):stage(t,SET.face[0]+20,SET.face[1]-10,z,.05*u,.5*max(0,1-u/.2),mood=0,mouth='open' if int(t*9)%2 else 'grin',look=-.3,tilt=-4+4*sin(t*8))
    return f
def talk(z=1.9,**k):
    def f(t,u):stage(t,*SET.face,z,.05*u,mouth='open' if int(t*8)%2 else 'smirk',**k)
    return f
def card(draw,bg='4a3a34'):             # one object on a flat dark ground
    def f(t,u):fill(rect(0,0,W,H),bg);shade(rect(0,1500,W,420),.7,120);draw(t,u)
    return f
def clock_card(lab,fr):return card(lambda t,u:clock(540,760,lab,fr*ss(0,.5,u),3.0+.1*u,t))
def gauge_card(v,word='REGRET'):return card(lambda t,u:gauge(540,820,v*ss(0,.4,u),3.1+.1*u,t,word),'5a2126' if v>8 else '3a3040')
def history(year,draw):
    """sepia page: picture on top, year plate, lines of fake text below. draw(t,u) works inside 0..940 x 0..1080"""
    def f(t,u):
        fill(rect(0,0,W,H),'f0dcae');cam(540,960,1,t,.04*u);push(70,150);fr=rect(0,0,940,1080);fill(fr,'c9a873');clip(fr);draw(t,u);pop();line(fr,12,'6d4a2a');k=1+.5*(1-ss(0,.18,u));push(720,130,k,4);shape(rect(-150,-70,300,120,6),'fdf6e6',6);text(0,32,str(year),104,INK,'georgiab.ttf');pop();pop()
        for i in range(5):line(poly([(80,1480+i*62),(1000-(i%2)*160,1480+i*62)],False),7,'8a6a45')
        pop()
    return f
def inside_head(draw):
    """the thief's simplified head cut open; draw(t,u) works around 0,0 with radius 200"""
    def f(t,u):
        fill(rect(0,0,W,H),'4a3a34');cam(540,960,1,t,.05*u);push(540,980,1.25);shape(rect(-90,250,180,700),SKIN,8,[(rect(20,250,90,700),.7,18)]);h=blob([(-250,-120),(-190,-370),(0,-450),(190,-370),(250,-120),(200,160),(0,290),(-200,160)],k=.5);shape(h,SKIN,9,[(blob([(80,-460),(270,-300),(260,150),(40,290),(170,-80)]),.6,24)])
        b=oval(0,-150,205,215);shape(b,'2d6a5b',8);clip(b);push(0,-150);draw(t,u);pop();pop();line(b,8)
        for sx in(-1,1):shape(oval(sx*70,130,34,22),'fffdf6',5);fill(oval(sx*70+8*sin(t*3),131,11,11),INK)
        line(poly([(-50,222),(50,222)],False),8);pop();pop()
    return f
def magnify(base,draw,x=540,y=1120,r=300):
    """base shot with a round close-up on top; draw(t,u) works around 0,0"""
    def f(t,u):
        base(t,u);k=ss(0,.22,u);push(x,y,max(.01,k));c=oval(0,0,r,r);shape(c,'fdf1e4',0);clip(c);draw(t,u);pop();line(c,20,'e9b44a');line(oval(0,0,r+12,r+12),5);line(oval(0,0,r-11,r-11),5);pop()
    return f
# --- the confession sheet: words = [(text, state)], one row each. state: 'open', 'black', 'new'
def confession(rows,mode='reveal'):
    def f(t,u):
        fill(rect(0,0,W,H),'4a3a34');shade(rect(0,1500,W,420),.7,120);z=1+.35*(1-ss(0,.2,u));push(540,760,z,-3)
        shade(rect(-330,-470,720,980),.95,16);shape(rect(-370,-500,720,980),'fdf6e6',7);text(0,-380,'CONFESSION',74,INK,'georgiab.ttf');line(poly([(-290,-345),(290,-345)],False),5)
        for i,(l,st) in enumerate(rows):
            y=-240+i*122;q=max(110,font(78,'georgiab.ttf').measureText(l)/2+14)
            if st=='black' or(st=='new' and mode=='redacted'):fill(rect(-q,y-62,2*q,80),INK)
            elif st=='new':
                q=ss(.25,.4,u);push(0,y,1+.8*(1-q),0);(u>.25) and text(0,0,l,112,'c92a22','georgiab.ttf');pop()
            else:text(0,y,l,78,INK,'georgiab.ttf')
        pop()
    return f
# --- the vote: two boxes, the thief behind the table
def vote_scene(t,drawA,drawB,**k):
    ta,tb=S('a'),S('b');room(t);man(540,1245,1,t,**{**dict(mood=.9,mouth='sad',look=-1 if t<tb else 1,sweat=3),**k})
    [shape(rect(x,1150,60,620),'8a532c',7,[(rect(x+30,1150,40,620),.7,8)]) for x in(60,960)];shape(rect(-20,1090,1120,80),'a8683a',7,[(rect(-20,1130,1120,40),.7,10)])
    for x,l,c,ts,dr in((190,'A','f0a93a',ta,drawA),(890,'B','45b5a6',tb,drawB)):
        k_=1+.16*sin(min(1,max(0,(t-ts)/.3))*pi);push(x,1086,k_);shade(rect(-120,-190,280,195),.9,10)
        shape(rect(-140,-200,280,200,10),c,7,[(rect(30,-200,120,210),.7,16)]);shape(rect(-156,-236,312,56,10),c,7);shape(oval(0,-100,58,58),'fff7d8',6);text(0,-68,l,86,INK,'georgiab.ttf')
        if t>ts+B/2:push(0,-250-30*sin(min(1,(t-ts-B/2)*3)*pi/2));dr(t,t-ts);pop()
        pop()
def vote(A_,B_,x=None,**k):
    def f(t,u):cam(540 if x is None else x,1000 if x is None else 930,1 if x is None else 1.75,t,.04*u);vote_scene(t,A_,B_,**k);pop()
    return f
