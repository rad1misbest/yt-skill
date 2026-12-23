"""Episode 1: the barrel and the glass of water."""
from kit import *
TITLE='The barrel'
LINES=[                                 # tag, who (N narrator, T thief), beats without a voice, text (* = yellow key word)
('crime','N',4,'This guy just ate your *lunch.'),('revenge','N',8,'So you put him in a *barrel with one glass of *water.'),('promise','N',2,'He will *regret it.'),('trust','N',3,'Trust me.'),
('time1','N',2,'Minute one.'),('laugh','N',2,'He *laughs.'),('cocky','T',2,"It's just *water."),
('time2','N',2,'Minute *ten.'),('same','N',3,'The glass weighs the *same.'),('arm','N',3,'His arm *disagrees.'),
('time3','N',2,'Hour one.'),('shakes','N',2,'He *shakes.'),('nothing1','N',3,'Nothing.'),('nothing2','N',3,'Nothing.'),('sound','N',3,'*Spill.'),
('crack','N',2,'Then he *cracks.'),('oneword','N',3,'One word.'),('word','T',3,'*Fridge.'),('wait','N',1,'Wait.'),('question','N',3,'What about the *fridge?'),
('pick','N',4,'Tomorrow, you *pick.'),('a','N',3,'A, the *feather.'),('b','N',4,'Or B, the *sock.')]
ROWS=[('I ATE','open'),('IT FROM THE','open'),('WRONG','black'),('FRIDGE.','new'),('SORRY','black')]
def before(t):cast.BARREL=0 if t>=S('revenge') else None
def lunch(t,u):
    fill(rect(0,0,W,H),'bfe0dc');cam(540,960,1,t,.05*u);push(0,-215);shade(poly([(0,0),(300,0),(0,1300)]),.6,70)
    for y in(420,1480):shape(rect(-20,y,1120,40),'e8f4f1',6,[(rect(-20,y+20,1120,30),.6,6)])
    shape(rect(60,140,150,280,20),'f3f0e6',6,[(rect(150,140,80,290),.6,12)]);text(135,300,'MILK',46,'2f6fb0');shape(rect(820,210,190,210,30),'d9534a',6,[(rect(930,200,90,230),.7,12)])
    lift=ss(w(0,3)-.12,w(0,3)+.35,t);shade(oval(560,1480,370,50),.9,14)
    if lift<1:
        push(0,-1300*lift);sandwich(520,1120,1.9,0,-3+3*sin(t*5)+lift*-20);a=1-ss(0,.32,u)
        push(850+a*420,1090,1.7,8);sleeve([(420,-60),(200,-20),(30,0)],110);push(0,0,-1,0,1);fist(-10,0,0,1.5);pop();pop();pop()
    shape(rect(230,1290,560,186,26),'5b8fd6',7,[(rect(560,1290,240,190),.7,18)]);shape(rect(330,1330,360,96,10),'fff7d8',5);text(510,1400,'YOUR LUNCH',54,INK);pop();pop()
def eat(t,u):
    cam(470,745,1.95,t,.06*u);room(t);man(470,1245,1,t,mood=0,mouth='chew',chew=t*19,look=.4,arm='no');pop();sleeve([(735,1000),(900,1330),(860,1130)],138);
    b=1+int(u>.2);sandwich(800,1010,1.05,b,-18+3*sin(t*19));fist(840,1090,-75,1.5)
    for i in range(9):y=1040+((u*1.5+i*.17)%1)*620;fill(oval(420+i*47+20*sin(i*9),y,8,6),'dc9f58')
def barrel(t,u):
    k=min(1,u/B);cast.BARREL=-1500*(1-k*k);j=max(0,1-(u-B)/.25) if u>B else 0
    cam(540,930,1.12,t,.05*u,1.6*j);room(t);plant(955,1620,.95,t);shadowman(470,1650);man(470,1245,1,t,mood=0,look=.2,mouth='open' if .1<u<.75 else 'smirk');pop()
def give(t,u):
    k=ss(0,.39,u);stage(t,560,900,1.12,.05*u,0,look=.8,mouth='open' if u<.5 else 'smirk',arm=1,held=u>.39,level=.8,ripple=max(0,1-u))
    if u<.95:
        q=ss(.5,.95,u);x=1010+300*(1-k)+420*q;(u<=.39) and glass(x-60,870,.8,0,.6,t,1.12);glove(x+20,880,4)
def fill_glass(t,u):
    fill(rect(0,0,W,H),'4f9a92');shade(poly([(1080,0),(1080,1920),(300,1920)]),.7,90);push(0,0,1);glass(520,1010,.35+.45*ss(0,.7,u),0,1.4*(1-ss(.5,1,u)),t,4.3);pop();y=360
    if u<.62:shape(tube([(560,-20),(556,300),(548,860)],46),'5fc4c6',6,[(rect(560,-20,40,900),.5,8)])
def regret(t,u):cam(470,735,2.25,t,.09*u);room(t);man(470,1245,1,t,mood=0,look=0,mouth='smirk',arm=1,level=.8);pop()
def m1(t,u):stage(t,560,960,1,.04*u,0,mouth='grin' if t>S('laugh') else 'smirk',arm=1,level=.8,look=.3);hud('MINUTE 1',.03,0,t)
def m10(t,u):stage(t,560,960,1.05,.05*u,.1,mood=.3,mouth='smirk',arm=1,shake=.35,sweat=2,level=.8,look=.8);hud('MINUTE 10',.17,2,t)
def same(t,u):
    fill(rect(0,0,W,H),'f0dcae');shade(rect(0,1500,W,420),.4,60);n=.0
    line(poly([(120,820),(960,820)],False),16);shape(poly([(540,820),(450,1420),(630,1420)]),'c9803f',7,[(poly([(540,820),(545,1420),(640,1420)]),.7,14)])
    for x,l in((230,'MINUTE 1'),(850,'MINUTE 10')):
        line(poly([(x,820),(x-110,1080)],False),5);line(poly([(x,820),(x+110,1080)],False),5);shape(blob([(x-140,1080),(x+140,1080),(x+80,1140),(x-80,1140)],k=.3),'e9b44a',6,[(rect(x,1080,150,70),.7,10)]);glass(x,1028,.8,0,.2,t,1.0);label(x,740,l)
    if u>.64:
        z=1+.5*(1-ss(.64,.778,u));push(540,560,z,-6);shape(rect(-190,-80,380,130,14),'e2382f',8);text(0,18,'SAME',100,'fff7d8');pop()
def armshot(t,u):
    cam(850,860,1.9,t,.05*u,.35);room(t);man(470,1245,1,t,mood=.45,arm=1,shake=1.2,drop=.12*ss(0,.9,u),level=.8,ripple=1);pop()
    for i in range(3):y=600+i*250;line(blob([(930+18*sin(t*40),y),(990,y+30),(930,y+60),(990,y+90)],False),8)
def h1(t,u):stage(t,540,960,1,.05*u,.25,mood=.7,mouth='grit',arm=1,shake=1.4,drop=.2,sweat=5,level=.8,ripple=1,look=.6);hud('HOUR 1',1,6,t)
def h1b(t,u):cam(480,745,2.05,t,.07*u,.6);room(t);man(470,1245,1,t,mood=.8,mouth='grit',arm=1,shake=2,drop=.22,sweat=6,level=.8,ripple=1,look=1);pop()
def rim(t,u,z):fill(rect(0,0,W,H),'6f7f86');cam(540,960,1,t,.1*u);glass(540,1120,.93,3*sin(t*9),.35,t,z);pop()
def n1(t,u):rim(t,u,4.4)
def n2(t,u):cam(500,735,2.4,t,.09*u);room(t);man(470,1245,1,t,mood=.8,mouth='sad',arm=1,shake=.5,drop=.22,sweat=6,level=.8,look=1 if u<.35 else -1,blink=.35<u<.45);pop()
def spill(t,u):
    fill(rect(0,0,W,H),'17131a');y=300+1150*min(1,u/B)**2
    if u<B:push(540,y,1);shape(blob([(0,-190),(74,20),(0,110),(-74,20)],k=.55),'5fc4c6',8,[(blob([(10,-160),(80,20),(10,110)]),.7,14)]);fill(oval(-26,30,12,22),'ffffff');pop()
    else:
        q=min(1,(u-B)/.35)
        shape(oval(540,1460,120+340*q,24+52*q),'5fc4c6',8)
        for i in range(9):a=pi+pi*(i+.5)/9;r=130+430*q;shape(oval(540+r*cos(a),1440+r*.9*sin(a)+420*q*q,24*(1-.6*q),30*(1-.6*q)),'5fc4c6',6)
def crack(t,u):cam(500,800,1.6,t,.05*u);room(t);man(470,1245,1,t,mood=1,mouth='sad',arm=1,shake=.8,drop=.75,sweat=6,level=.35,look=-.2);pop()
def oneword(t,u):cam(470,740,2.35,t,.12*u);room(t);man(470,1245,1,t,mood=1,mouth='open' if t>S('word') else 'sad',arm=1,shake=.8,drop=.75,sweat=6,level=.35,look=0,blink=u<.5);pop()
def ask(t,u):cam(480,745,1.9,t,.06*u);room(t);man(470,1245,1,t,mood=.9,mouth='open' if t<S('question')+.35 else 'sad',look=-.5,sweat=5);pop()
def barrel_in(t,u):cam(470,790,1.75,t,.07*u);room(t);man(470,1245,1,t,mood=0,look=.5,mouth='open' if u<.5 else 'smirk');pop()

def feather(t,u):push(0,0,1,20);shape(blob([(0,0),(-46,-110),(0,-250),(46,-110)],k=.5),'fffdf6',6,[(blob([(0,0),(46,-110),(0,-250)]),.5,8)]);line(poly([(0,40),(0,-220)],False),5);pop()
def sock(t,u):push(0,0,1,-8);shape(blob([(-40,-190),(40,-190),(38,-70),(120,-30),(110,20),(0,16),(-44,-40)],k=.35),'e8e2d2',6,[(blob([(0,-190),(40,-190),(38,-70),(120,-30),(110,20),(10,10)]),.55,10)]);line(poly([(-40,-150),(40,-150)],False),10,'c8552b');pop()
SHOTS=[('crime',0,lunch,0),('crime','w3',eat,.72),('revenge',0,barrel,0),('revenge',2,barrel_in,0),('revenge','w8',give,0),('revenge','w11',fill_glass,0),('promise',0,regret,0),('promise',1,regret,.7),('trust',0,trust,0),
('time1',0,m1,0),('laugh',0,laugh(1.45),0),('laugh',1,laugh(1.8),0),('cocky',0,talk(2.2,mood=0,arm=1,level=.8),0),('time2',0,m10,0),('same',0,same,0),('arm',0,armshot,0),('time3',0,h1,0),('shakes',0,h1b,.15),
('nothing1',0,n1,.45),('nothing2',0,n2,.55),('sound',-1,spill,0),('crack',-1,crack,.6),('oneword',0,confession(ROWS,'redacted'),.1),('word',0,oneword,.8),('word',2,confession(ROWS),.1),('question',0,ask,.45),
('pick',0,vote(feather,sock),0),('a',0,vote(feather,sock,250),0),('b',0,vote(feather,sock,830),0),('b',3,vote(feather,sock),0)]
FX=[('crime','w3','whoosh'),('crime','w4','crunch'),('revenge',0,'whoosh',.8),('revenge',1,'thud'),('revenge','w8','whoosh',.6),('revenge','w11','pour'),('laugh',0,'whoosh'),('same',2,'stamp'),('arm',.3,'rattle'),('shakes',0,'rattle'),('sound',0,'splash'),('word',3,'stamp',.6),('a',0,'pop'),('b',0,'popb')]
