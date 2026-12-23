"""The thief ("Fernsby"): original character. Ginger quiff, round glasses, green check suit, bow tie."""
from ink import *
SKIN='f3c9a0';SUIT='2f9d68';SUIT2='23784f';HAIR='c8552b';SHIRT='fbf6ea';BOW='7b2d8b'
def check(p,s=1):
    G.c.save();G.c.clipPath(p,True)
    for x in range(-600,601,46):line(poly([(x,-200),(x,1300)],False),3,SUIT2)
    for y in range(-200,1300,46):line(poly([(-600,y),(600,y)],False),3,SUIT2)
    G.c.restore()
def head(mood=0,look=0,blink=0,mouth='smirk',sweat=0,tilt=0,t=0,chew=0):
    """origin = chin/neck joint, about 330 px tall. mood 0 smug .. 1 broken"""
    push(0,0,1,tilt)
    neck=rect(-42,-40,84,110,10);shape(neck,SKIN,5,[(rect(-60,-45,120,60),.75,14)])
    for sx in(-1,1):                                     # ears
        e=oval(sx*128,-175,30,42);shape(e,SKIN,5,[(oval(sx*122,-168,16,26),.6,8)])
    j=10*sin(chew)
    f=blob([(-118,-300),(0,-352),(118,-300),(126,-190),(108,-70),(62,-2+j),(0,14+j),(-62,-2+j),(-108,-70),(-126,-190)],k=.52)
    shape(f,SKIN,6,[(blob([(60,-360),(150,-300),(150,-60),(70,30),(78,-60),(98,-190)]),.62,20),(oval(0,30+j,90,30),.5,14)])
    if mood>.35:
        for sx in(-1,1):shade(oval(sx*56,-150,34,18),min(.8,mood*.8),7,f)
    # hair: quiff and sideburns
    d=mood*26
    h=blob([(-132,-215),(-136,-300),(-104,-372),(-30,-404+d),(40,-442+d*1.6),(128,-436+d*2.2),(98,-396+d),(136,-342),(134,-215),(112,-262),(84,-314),(10,-318),(-70,-306),(-108,-262)],k=.5)
    shape(h,HAIR,6,[(blob([(-140,-290),(-60,-330),(40,-335),(140,-300),(140,-210),(-140,-210)]),.6,12)])
    clip(h)
    for i in range(7):
        x=-92+i*30;line(blob([(x,-318-10*sin(i)),(x+16,-360),(x+50+i*3,-398+d*1.4-6*i)],False),3)
    pop()
    # eyes behind round glasses
    for sx in(-1,1):
        x=sx*56;y=-182
        w=oval(x,y,43,43);shape(w,'fffdf6',0)
        if blink>.5:line(poly([(x-24,y+4),(x+24,y+4)],False),6)
        else:
            r=9 if mood>.6 else 12
            fill(oval(x+look*13,y+3,r,r),INK)
            clip(w);lid=y-43+(38 if mood<.35 else 16)      # heavy smug lids
            q=rect(x-46,y-50,92,lid-y+50);fill(q,SKIN);line(poly([(x-46,lid),(x+46,lid+sx*(mood*10))],False),5);pop()
        line(w,7);b=mood
        line(blob([(x-34,y-62-sx*10*(1-b)+(-22*b if sx>0 else 6*b)),(x,y-74),(x+34,y-62+sx*10*(1-b)+(-22*b if sx<0 else 6*b))],False),11,'8d3517')
        line(poly([(x-26,y-24),(x-12,y-34)],False),5,'ffffff')
    line(blob([(-13,-184),(0,-192),(13,-184)],False),7)
    n=blob([(-9,-168),(-20,-112),(0,-98),(24,-108)],False);line(n,6)
    for i,(x,y) in enumerate([(-84,-122),(-66,-112),(-78,-100),(76,-122),(92,-110),(70,-104)]):fill(oval(x,y,3.4,3.4),'c98350',254)
    y=-56+j*.6
    if mouth=='smirk':
        m=blob([(-46,y+4),(-6,y+14),(40,y-2),(62,y-22)],False);line(m,7);line(blob([(58,y-34),(70,y-22),(66,y-8)],False),5)
    elif mouth=='grin':
        m=blob([(-62,y-14),(0,y+4),(66,y-22),(40,y+26),(0,y+36),(-40,y+24)]);shape(m,'fffdf6',6)
        for x in range(-40,60,20):line(poly([(x,y-6),(x,y+30)],False),3)
    elif mouth=='open':
        m=oval(0,y+6,26,24+6*sin(t*22));shape(m,'5a1720',6)
    elif mouth=='grit':
        m=rect(-50,y-14,100,34,12);shape(m,'fffdf6',6)
        for x in range(-34,50,17):line(poly([(x,y-13),(x+3*sin(t*50+x),y+19)],False),3)
        line(poly([(-50,y+3),(50,y+3)],False),3)
    elif mouth=='lick':
        shape(oval(0,y+4,40,22),'5a1720',6);shape(blob([(-20,y+6),(20,y+6),(26,y+56+8*sin(t*16)),(0,y+76+8*sin(t*16)),(-26,y+56+8*sin(t*16))],k=.5),'e8697a',5)
    elif mouth=='sad':line(blob([(-46,y+16),(-16,y-4),(18,y-2),(46,y+18)],False),7)
    elif mouth=='chew':
        shape(oval(52,y-18,34,28),SKIN,5,[(oval(66,y-8,24,20),.5,8)]);line(blob([(-30,y+4*sin(chew)),(0,y+8),(26,y+4)],False),7)
    fill(blob([(-16,y+36),(0,y+30),(16,y+36),(0,y+64)]),HAIR);line(blob([(-16,y+36),(0,y+30),(16,y+36),(0,y+64)]),4)
    for i in range(int(sweat)):
        x=[-100,96,-64,70,20,-110][i%6];q=(t*.55+i*.31)%1;yy=[-250,-235,-272,-262,-280,-150][i%6]+q*60
        dr=blob([(x,yy-16),(x+9,yy+4),(x,yy+13),(x-9,yy+4)]);shape(dr,'7fd6d0',4)
    pop()
def sleeve(pts,w=74):
    p=tube(pts,w);fill(p,SUIT);check(p);shade(tube([(x+8,y+w*.36) for x,y in pts],w*.5),.7,9,p);line(p,6)
def fist(x,y,r=0,s=1):
    push(x,y,s,r);shape(rect(-34,-40,30,80,8),SHIRT,5)
    p=blob([(-8,-36),(34,-42),(58,-20),(58,22),(34,42),(-8,36)]);shape(p,SKIN,6,[(rect(-10,8,80,50),.6,9)])
    for k in(-20,0,20):line(blob([(28,k-9),(52,k-8),(54,k+7),(30,k+8)],False),4)
    pop()
def glass(x,y,level=.72,tilt=0,ripple=0,t=0,s=1):
    push(x,y,s,tilt)
    g=poly([(-46,-128),(46,-128),(36,52),(-36,52)]);fill(g,'dff1ee',215)
    clip(g);top=52-180*level
    pts=[(-60,90)]+[(xx,top+ripple*9*sin(xx*.11+t*24)-xx*tan(radians(tilt))) for xx in range(-60,61,8)]+[(60,90)]
    w=poly(pts);fill(w,'5fc4c6');shade(rect(10,-120,40,190),.55,8,g);pop()
    line(poly([(-28,-108),(-22,26)],False),6,'ffffff');line(g,6);pop()
BARREL=None                                             # None = no barrel, else vertical offset (0 = sits on him)
WOOD,WOODD,HOOP='b9743f','6d3f22','59606b'
def barrel_back(dy):push(0,dy);shape(oval(0,-318,196,44),WOODD,6);pop()
def barrel_front(dy):
    push(0,dy);top=[(196*cos(pi*i/12),-318+44*sin(pi*i/12)) for i in range(13)];bot=[(-190*cos(pi*i/12),262+36*sin(pi*i/12)) for i in range(13)]
    side=lambda sx:[(sx*(196+46*sin(pi*q/10)-6*q/10),-318+58*q) for q in range(1,10)]
    p=poly(top+side(-1)+bot+side(1)[::-1]);fill(p,WOOD);clip(p)
    for i in range(1,8):                                # staves follow the belly
        a=pi*i/8;c=-cos(a);line(poly([(c*(196+46*sin(pi*q/12)-6*q/12),-318+44*sin(a)+(580-8*sin(a))*q/12) for q in range(13)],False),5,WOODD)
    for x,y,l in((-120,-150,60),(-30,40,80),(70,-60,50),(-90,170,50),(20,-190,46)):line(poly([(x,y),(x+4,y+l)],False),3,WOODD)
    pop()
    for y,h in((-232,38),(-70,40),(150,40)):            # iron hoops with rivets
        f=lambda yy:196+46*sin(pi*(yy+318)/580)-6*(yy+318)/580
        w0,w1=f(y)+5,f(y+h)+5;b=poly([(-w0*cos(pi*i/12),y+42*sin(pi*i/12)) for i in range(13)]+[(w1*cos(pi*i/12),y+h+42*sin(pi*i/12)) for i in range(13)]);shape(b,HOOP,5)
        for i in(3,6,9):shape(oval(-w0*cos(pi*i/12),y+h/2+42*sin(pi*i/12),6,6),'aab2ba',3)
    shade(poly([(70,-330),(260,-330),(260,320),(20,320),(110,0)]),.8,26,p);line(p,7)
    line(poly([(196*cos(pi*i/12),-318+44*sin(pi*i/12)) for i in range(13)],False),11,WOODD);pop()
def torso(br):
    tor=blob([(-150,-372+br),(-60,-404+br),(60,-404+br),(150,-372+br),(140,-190),(126,20),(-126,20),(-140,-190)],k=.42)
    fill(tor,SUIT);check(tor);shade(blob([(70,-420),(190,-390),(170,40),(60,40),(96,-150)]),.75,20,tor);line(tor,6)
    v=poly([(-52,-402+br),(52,-402+br),(0,-190)]);shape(v,SHIRT,5,[(poly([(10,-402),(60,-402),(0,-180)]),.5,8)])
    for sx in(-1,1):
        l=poly([(sx*52,-404+br),(sx*92,-330),(sx*66,-306),(sx*2,-184)]);fill(l,SUIT);shade(poly([(sx*40,-330),(sx*66,-306),(0,-184)]),.6,8,l);line(l,5)
    for yy in(-120,-50):shape(oval(4,yy,9,9),'f0c65a',4)
    line(poly([(0,-184),(2,18)],False),5)
    shape(poly([(-104,-268),(-58,-268),(-62,-296),(-76,-276),(-86,-300),(-98,-276)]),'fffdf6',4)
def man(x=540,y=1180,s=1,t=0,mood=0,arm=None,drop=0,shake=0,held=True,seat=False,level=.72,ripple=0,**k):
    """standing figure, origin = belt. arm = 0 hanging .. 1 held out to the right"""
    push(x,y,s)
    br=3*sin(t*2.1)
    for sx in(-1,1):                                     # legs and shoes
        p=tube([(sx*48,-20),(sx*56,190),(sx*62,420)],92,.4);fill(p,SUIT);check(p);shade(tube([(sx*48+24,-20),(sx*56+26,190),(sx*62+24,420)],50),.7,10,p);line(p,6)
        q=blob([(sx*62-46,408),(sx*62+46,408),(sx*(62+52)+20*sx,446),(sx*62+sx*70,466),(sx*62-sx*46,466),(sx*62-sx*50,440)],k=.3);shape(q,'4a3a34',6,[(rect(sx*62-90,440,200,40),.7,6)])
    if BARREL is not None:barrel_back(BARREL)
    torso(br)
    inb=BARREL is not None and BARREL>-60
    if BARREL is not None:barrel_front(BARREL)
    if inb:
        for sx in(-1,1):shape(oval(sx*205,-196,34,46),'2a1a12',5)
        sleeve([(-206,-196),(-268,-90),(-258,40)]);fist(-257,54,90,.95)
    else:sleeve([(-138,-336+br),(-182,-200),(-170,-60)]);fist(-168,-46,90,.95)
    if arm=='no':pass
    elif arm is None and inb:sleeve([(206,-196),(268,-90),(258,40)]);fist(257,54,90,.95)
    elif arm is None:sleeve([(138,-336+br),(182,-200),(170,-60)]);fist(168,-46,90,.95)
    else:
        j=shake*7*sin(t*47);a=radians(-4+drop*46+j*.35);sx,sy=132,-330+br;L1,L2=150,150;bend=.10+.22*drop
        ex,ey=sx+L1*cos(a+bend),sy+L1*sin(a+bend);hx,hy=ex+L2*cos(a-bend),ey+L2*sin(a-bend)+j
        if inb:sx,sy=206,-196;ex,ey=(sx+hx)/2+20,(sy+hy)/2+34
        sleeve([(sx,sy),(ex,ey),(hx,hy)])
        if held:glass(hx+44,hy+20,level,j*.7+drop*8,ripple,t)
        fist(hx,hy,degrees(a)*.4,.95)
    push(0,-404+br);head(mood,t=t,**k);pop()
    for sx in(-1,1):shape(blob([(0,-372+br),(sx*52,-404+br),(sx*56,-336+br)],k=.3),BOW,5,[(oval(sx*50,-350,20,20),.6,7)])
    shape(rect(-12,-388+br,24,30,7),BOW,5)
    pop()

def foot(x,y,kind,sx,t=0):
    """one foot seen from the front, origin = ankle. kind: shoe, sock (wet), bare"""
    push(x,y)
    if kind=='shoe':q=blob([(-46,-14),(46,-14),(sx*20+48,30),(sx*24+44,52),(sx*24-46,52),(sx*20-48,24)],k=.3);shape(q,'4a3a34',6,[(rect(-90,24,200,40),.7,6)])
    else:
        c=SKIN if kind=='bare' else 'dfe6ea'
        q=blob([(-36,-110),(36,-110),(44,-10),(sx*22+56,34),(sx*24+40,56),(sx*24-44,56),(sx*20-50,30),(-42,-10)],k=.35);shape(q,c,6,[(blob([(8,-110),(60,-100),(90,50),(0,56)]),.6,12)])
        if kind=='sock':
            for yy in(-100,-84):line(poly([(-36,yy),(36,yy)],False),7,'c8552b')
            for i in range(3):line(blob([(-30+i*8,-52+i*26),(0,-44+i*26),(28,-54+i*26)],False),4,'7f9099')
            for i in range(3):q_=(t*.9+i*.37)%1;shape(blob([(-30+i*32,56+q_*70),(-22+i*32,74+q_*70),(-30+i*32,82+q_*70),(-38+i*32,74+q_*70)]),'5fc4c6',3)
        else:
            for i in range(4):line(poly([(-34+i*22+sx*18,30),(-34+i*22+sx*18,52)],False),4)
    pop()
CW,CWD='a9713f','6d3f22'
def chair_back():
    for x in(-214,170):shape(rect(x,-640,46,720,14),CW,6,[(rect(x+24,-640,30,720),.7,8)])
    for y in(-610,-500,-390):shape(rect(-186,y,372,62,8),CW,6,[(rect(-190,y+36,380,30),.6,7)])
def seated(x=470,y=1290,s=1,t=0,mood=0,feet=('shoe','shoe'),shake=0,strap=True,wiggle=0,**k):
    """strapped to a wooden chair, origin = seat. feet = left, right as seen"""
    push(x,y,s);br=3*sin(t*2.1);j=shake*4*sin(t*47)
    for sx in(-1,1):shape(rect(sx*180-24,40,48,330,6),CW,6,[(rect(sx*180,40,30,330),.7,8)])
    chair_back();push(j,0);torso(br);pop()
    shape(rect(-214,8,428,58,10),CW,6,[(rect(-214,40,428,30),.6,7)])
    for sx,kd in((-1,feet[0]),(1,feet[1])):
        w_=wiggle*8*sin(t*31+sx);p=tube([(sx*62,-6),(sx*84,60),(sx*88,120)],116,.4);fill(p,SUIT);check(p);shade(tube([(sx*62+34,-6),(sx*84+34,60),(sx*88+34,120)],50),.7,10,p);line(p,6)
        end=330 if kd=='shoe' else 262
        p=tube([(sx*88,96),(sx*90,200),(sx*90,end)],88,.4);fill(p,SUIT);check(p);shade(tube([(sx*88+26,96),(sx*90+26,end)],44),.7,10,p);line(p,6)
        foot(sx*90+w_,(end+24) if kd=='shoe' else end+90,kd,sx,t)
    for sx in(-1,1):
        shape(rect(sx*212-34,-140,68,40,10),CW,6,[(rect(sx*212-34,-120,68,24),.6,6)]);shape(rect(sx*212-18,-104,36,120,4),CW,6,[(rect(sx*212,-104,20,120),.7,6)])
        sleeve([(sx*138,-336+br),(sx*224,-236),(sx*212,-160)]);fist(sx*212,-150,90,.95);shape(rect(sx*212-46,-196,92,30,6),'5b3a26',5)
    if strap:shape(rect(-160,-212+br,320,46,6),'5b3a26',6,[(rect(-160,-186,320,24),.6,6)]);shape(rect(-34,-220+br,68,62,8),'e9b44a',5);shape(rect(-16,-204+br,32,30,4),'5b3a26',4)
    push(j,-404+br);head(mood,t=t,**k);pop()
    for sx in(-1,1):shape(blob([(j,-372+br),(j+sx*52,-404+br),(j+sx*56,-336+br)],k=.3),BOW,5,[(oval(sx*50,-350,20,20),.6,7)])
    shape(rect(j-12,-388+br,24,30,7),BOW,5);pop()
