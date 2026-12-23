from cast import *
def room(t=0,lamp=0,cx=0):
    fill(rect(0,0,W,H),'f1e4cb')
    for x in(-40,250,540,830,1120):line(poly([(x,1080),(x,1500)],False),4,'8c8f86')
    fill(rect(0,1090,W,420),'cfd8cc');line(poly([(0,1090),(W,1090)],False),6);line(poly([(0,1116),(W,1116)],False),4)
    for x in(40,330,620,910):q=rect(x,1160,220,290);line(q,4);shade(rect(x,1160,26,290),.6,5,q)
    fill(rect(0,1500,W,420),'c79a6b');line(poly([(0,1500),(W,1500)],False),7)
    for i in range(-5,14):line(poly([(540+(i*130-520)*.8,1500),(540+(i*130-520)*2.1,1920)],False),4)
    shade(poly([(0,0),(230,0),(0,900)]),.5,60);shade(rect(0,1470,W,60),.45,18)
    fr=rect(90,560,190,240);shape(fr,'8a5a34',6);shape(rect(112,582,146,196),'8cc6c0',5);shape(blob([(112,778),(150,700),(190,740),(230,680),(258,778)],k=.4),'4f8f68',4)
    push(890,0,1,2.2*sin(t*1.3));line(poly([(0,-20),(0,330)],False),6);shape(blob([(-110,430),(-60,350),(0,326),(60,350),(110,430)],k=.35),'2d6a5b',6,[(rect(10,320,130,130),.8,16)]);shape(oval(0,436,34,16),'fff2a8',5);pop()
def plant(x,y,s=1,t=0):
    push(x,y,s)
    for i in range(7):
        a=(i-3)*20+2*sin(t*1.7+i);push(0,-100,1,a);p=blob([(-14,0),(-24,-130),(0,-260-20*(i%2)),(24,-130),(14,0)]);shape(p,'4d9a57',5,[(rect(0,-280,40,290),.6,8)]);line(poly([(0,0),(0,-220)],False),3);pop()
    shape(poly([(-74,-110),(74,-110),(54,40),(-54,40)]),'c9603c',6,[(poly([(10,-110),(80,-110),(60,50),(10,50)]),.7,12)]);pop()
def shadowman(x,y):shade(oval(x+90,y,250,34),.95,14);shade(blob([(x+130,y-1000),(x+300,y-960),(x+330,y-500),(x+280,y-40),(x+120,y-40)]),.62,26)
def clock(x,y,lab,frac,s=1,t=0):
    push(x,y,s)
    for sx in(-1,1):shape(oval(sx*52,-92,26,20),'3b3b3b',5)
    shape(oval(0,0,96,96),'3b3b3b',6);shape(oval(0,0,76,76),'fffaf0',4)
    if frac>0:
        p=sk.Path();p.moveTo(0,0);p.arcTo(sk.Rect.MakeLTRB(-72,-72,72,72),-90,min(359,360*frac),False);p.close();fill(p,'e2382f')
    for i in range(12):a=i*pi/6;line(poly([(62*cos(a),62*sin(a)),(72*cos(a),72*sin(a))],False),5)
    a=2*pi*frac-pi/2;line(poly([(0,0),(54*cos(a),54*sin(a))],False),8);b=floor(t*4)/4*2*pi-pi/2;line(poly([(0,0),(64*cos(b),64*sin(b))],False),4,'e2382f');fill(oval(0,0,8,8),INK)
    label(0,142,lab);pop()
def label(x,y,s,c='15110f',size=40):
    if not s:return
    w=font(size,'georgiab.ttf').measureText(s)+34;fill(rect(x-w/2,y-34,w,54,5),c);text(x,y+8,s,size,'fffaf0','georgiab.ttf')
def gauge(x,y,v,s=1,t=0,word='REGRET'):
    """v 0..10"""
    push(x,y,s);p=sk.Path();p.addArc(sk.Rect.MakeLTRB(-128,-128,128,128),180,180);p.lineTo(128,26);p.lineTo(-128,26);p.close();shape(p,'e9b44a',6)
    q=sk.Path();q.moveTo(0,0);q.arcTo(sk.Rect.MakeLTRB(-106,-106,106,106),180,180,False);q.close();shape(q,'fdf1e4',4)
    r=sk.Path();r.moveTo(0,0);r.arcTo(sk.Rect.MakeLTRB(-106,-106,106,106),315,45,False);r.close();fill(r,'e2382f')
    for i in range(11):a=pi+i*pi/10;line(poly([(88*cos(a),88*sin(a)),(104*cos(a),104*sin(a))],False),5)
    a=pi+pi*min(10,max(0,v+.12*sin(t*19)))/10;line(poly([(0,0),(86*cos(a),86*sin(a))],False),9);fill(oval(0,0,13,13),INK)
    label(0,66,f'{word} {int(round(v))}','c92a22' if v>7 else '15110f');pop()
def glove(x,y,r=0,s=1):
    """the viewer's own hand: grey sleeve and glove, always from the right edge"""
    push(x,y,s,r);p=poly([(40,-52),(900,-120),(900,120),(40,52)]);shape(p,'5d5a66',6,[(poly([(40,4),(900,10),(900,130),(40,60)]),.8,14)])
    shape(rect(20,-60,46,120,10),'8b8794',6);g=blob([(28,-50),(-40,-58),(-86,-30),(-92,10),(-60,44),(28,50)]);shape(g,'9a96a3',6,[(rect(-100,10,140,60),.7,10)])
    for k in(-26,-4,18):line(blob([(-88,k),(-50,k-8),(-30,k)],False),4)
    pop()
def sandwich(x,y,s=1,bites=0,r=0):
    push(x,y,s,r)
    cut=sk.Path()
    for i in range(int(bites)):cut.addPath(oval(150-(i//3)*74,-70+(i%3)*66,52,46))
    if bites:cut.addPath(oval(186,28,34,34))
    def S(p,c,sh=()):
        p=sk.Op(p,cut,sk.kDifference_PathOp) if bites else p;clip(rect(-184,-136,368,252));shape(p,c,6,sh);pop()
    S(blob([(-160,34),(160,34),(166,80),(120,100),(-120,100),(-166,80)],k=.4),'dc9f58',[(rect(-170,70,340,40),.7,9)])
    S(blob([(-176,34)]+[(-176+i*32,18+(18 if i%2 else 0)) for i in range(1,11)]+[(176,34),(120,48),(-120,48)],k=.5),'76b84c')
    S(rect(-164,-6,328,28,10),'e0524a');S(poly([(-170,-24),(170,-24),(150,-2),(70,-4),(30,24),(-10,-4),(-150,-2)]),'f6c945')
    S(blob([(-164,-22),(-166,-70),(-100,-118),(0,-128),(100,-118),(166,-70),(164,-22)],k=.42),'e6ad66',[(blob([(40,-130),(170,-100),(170,-10),(60,-10)]),.65,16)])
    if not bites:
        for a,b in[(-80,-88),(-30,-104),(24,-92),(76,-86),(-4,-70),(-110,-62)]:fill(oval(a,b,9,5),'fff3cf')
    pop()
