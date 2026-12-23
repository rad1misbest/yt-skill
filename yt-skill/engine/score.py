"""The score. Same sound in every episode, laid out from the line tags. Reads timeline.json and the episode's SHOTS and FX.
The opening pulse is synthesised too, unless the video folder holds music/pulse.wav."""
import json,os,subprocess,sys,numpy as np,soundfile as sf
from scipy import signal
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.getcwd()]
import kit;TL=kit.load();import episode as ep;import voice
from kit import S,at
R=48000;B=TL['beat'];END=TL['end'];N=int(END*R);rng=np.random.default_rng(11);TAGS=[l['tag'] for l in TL['lines']];has=lambda t:t in TAGS;OWN=os.environ.get('OWN')
HK=np.zeros((N,2));dry=np.zeros((N,2));wet=np.zeros((N,2));fx=np.zeros((N,2));T=lambda d:np.arange(int(d*R))/R
hz=lambda n:440*2**((n-69)/12);sos=lambda k,f,t,o=2:signal.butter(o,f,t,fs=R,output='sos')
def add(b,at,x,g=1,p=0):
    i=int(at*R)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n<=0:return
    x=x[:n].copy();k=min(n//2,96);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);b[i:i+n]+=g*x[:,None]*np.sqrt([1-p,1+p])
flt=lambda x,f,t,o=2:signal.sosfilt(sos(o,f,t),x)
nz=lambda d:rng.normal(size=int(d*R))
def glide(hold=.40,g0=330,f=49.0,drive=1.25):
    """808-style kick: fast fall in pitch, then a held low note with its own overtones"""
    t=T(hold);fr=f+(g0-f)*np.exp(-t/.030);ph=2*np.pi*np.cumsum(fr)/R
    y=np.tanh(drive*np.sin(ph)+.18)-np.tanh(.18);y=flt(y,1500,'low')
    env=np.clip(t/.002,0,1)*(.62+.38*np.exp(-t/.09))*np.clip((hold-t)/.035,0,1)
    return y*env*1.15+.12*flt(nz(hold),[1500,7000],'band')*np.exp(-t/.010)
def hit(f=49.8,hold=.345,top=278,tau=.027,h2=.08):
    """almost pure tone: sharp start near 280 Hz, on the low note after 0.1 s, slow fade, short gap before the next one"""
    t=T(hold);fr=f+(top-f)*np.exp(-t/tau);w_=2*np.pi*np.cumsum(fr)/R-.6;s=hold/.345
    A=np.interp(t,[0,.002,.02,.06,.11,.18*s,.25*s,.31*s,hold],[0,1,.9,.83,1.05,.76,.71,.53,0]);return A*(np.sin(w_)+h2*np.sin(2*w_))+.05*flt(nz(hold),[500,2500],'band')*np.exp(-t/.006)
dB=lambda v:10**(v/20)
H=lambda at,g=1,f=49.8,hold=.345:add(HK,at,hit(f,hold),g)
def snare(at,g=1,air=1):                # short burst of noise on beats 2 and 4
    d=.34;t=T(d);y=sum(flt(nz(d),[lo,hi],'band',3)*dB(v)*np.sqrt(24000/(hi-lo))*.75 for lo,hi,v in((300,1000,-12),(1000,3000,-13),(3000,7000,-9*air),(7000,15000,-13*air)));add(HK,at,y*np.clip(t/.002,0,1)*np.exp(-t/.075),g*1.0)
def tone(at,end,f,v,f1=None,puls=0,fade=.03):  # held tone, v = dB under the hits
    d=end-at;t=T(d);fr=f*((f1 or f)/f)**(t/d);p_=2*np.pi*np.cumsum(fr)/R;y=np.sin(p_)+.12*np.sin(2*p_)
    if puls:y=y*(.72+.28*np.cos(2*np.pi*t/puls))
    add(HK,at,y*np.clip(t/fade,0,1)*np.clip((d-t)/.008,0,1),dB(v))
def bell(at,g=1):                       # glassy mark on a time card
    t=T(1.1)
    for f,v,q in((1660,-20,3.2),(2490,-26,4),(3910,-29,5)):add(HK,at,np.sin(2*np.pi*f*t)*np.exp(-q*t),g*dB(v),.15)
def clock(a_,b_):                       # the clock: dry tick every third of a second
    k=0
    while a_+k/3<b_:
        t=T(.06);add(HK,a_+k/3,(np.sin(2*np.pi*2477*t)+.3*np.sin(2*np.pi*3646*t))*np.exp(-t/.0095),dB(-10 if k%2==0 else -12.5),.12 if k%2 else -.12);k+=1
def slide_up(at,d,a_,b_,v=-27):t=T(d);p_=2*np.pi*np.cumsum(a_*(b_/a_)**(t/d))/R;add(HK,at,np.sin(p_)*np.sin(np.pi*np.clip(t/d,0,1)*.95)**.7,dB(v))
def beatpairs(a_,b_,g):                 # heart: single, then a quick pair
    t=a_
    while t<b_-.1:
        H(t,g,65,.2)
        if t+.27<b_-.1:H(t+.27,g*.7,65,.2)
        if t+.42<b_-.1:H(t+.42,g*.85,65,.2)
        t+=2*B

ONS=[];_H=H
def H(at_,g=1,f=49.8,hold=.345):ONS.append(at_);_H(at_,g,f,hold)
E=lambda t:S(t)+TL['lines'][TAGS.index(t)]['beats']*B
# 1. hook: grab on the second shot, slide, pulse until two beats into "Trust me", one hit that falls through
CUTS=sorted(at(a,o) for a,o,_,_ in ep.SHOTS);grab=CUTS[1];t0=S('revenge')+2*B;cut=S('trust')+2*B;n_=int(round((cut-t0)/B))
H(grab,1.1,50,.56);snare(grab,1.0)
d_=.75;t=T(d_);fr=np.interp(t,[0,.3,.42,d_],[36,38.5,44,50]);add(HK,t0-.02-d_,np.sin(2*np.pi*np.cumsum(fr)/R)*np.interp(t,[0,.03,.25,.45,.72,d_],[0,.55,.5,.7,1.05,0]),1.0);H(t0-.02-d_,.35);snare(t0-.02-d_,.6)
loop=next((p for p in('music/pulse.wav','../../music/pulse.wav') if os.path.exists(p)),None)
if OWN or not loop:
    for k in range(n_):H(t0+k*B,1);snare(t0+k*B,1 if k%2 else .28,1 if k%2 else 1.5)
else:
    q,r_=sf.read(loop,always_2d=True);q=np.repeat(q,2,1)[:,:2] if q.shape[1]==1 else q[:,:2];g_=np.gcd(r_,R);q=signal.resample_poly(q,R//g_,r_//g_,axis=0);js=loop[:-3]+'json';i0=int((json.load(open(js))['offset'] if os.path.exists(js) else 0)*R);q=q[i0:i0+int(n_*B*R)].copy();lowband=lambda x:signal.sosfiltfilt(sos(3,[35,70],'band'),x);h_=np.zeros(int(n_*B*R))
    for k in range(n_):j=int(k*B*R);z=hit()[:len(h_)-j];h_[j:j+len(z)]+=z
    q*=lowband(h_).std()/lowband(q.mean(1)).std();q[:140]*=np.linspace(0,1,140)[:,None];q[-240:]*=np.linspace(1,0,240)[:,None];i=int(t0*R);HK[i:i+len(q)]+=q
t=T(.34);fr=22+256*np.exp(-t/.065);add(HK,cut,np.sin(2*np.pi*np.cumsum(fr)/R-.6)*np.interp(t,[0,.002,.05,.22,.30,.34],[0,1,.85,.85,.5,0]),1.0);snare(cut,1.0);ONS.append(cut)
# 2. time labels, laugh, the cocky line
times=[x for x in TAGS if x.startswith('time')];stop=S('crack')-B;not1=[x for x in TAGS if x.startswith('nothing')]
for i,x in enumerate(times):
    H(S(x),.38+.05*min(i,2),49,.7);bell(S(x),1 if i<2 else .8)
    if i:slide_up(S(x)-.38,.36,240+40*min(i,3),560+90*min(i,3),-22.5)
for q in range(3):H(S('laugh')+q*B,.24,62,.24);tone(S('laugh')+q*B,S('laugh')+q*B+.24,233,-23)
for j,n in enumerate((71,74,70,75,71,74,69,72)):q=S('cocky')+.06+j*.095;t=T(.09);add(HK,q,(np.sin(2*np.pi*hz(n)*t)+.7*np.sin(2*np.pi*hz(n)*2*t))*np.exp(-t/.03),dB(-24),(-.3,.3)[j%2])
# 3. the ladder: clock all the way, colour changes with every time label
clock(S(times[1])+.02,stop-.02);edge=times[1:]+[not1[0]]
for i,(a,b) in enumerate(zip(edge,edge[1:])):
    x,y=E(a),S(b)
    if i%3==0:tone(x,y-.12,311,-19,None,2*B);beatpairs(x,y-.1,.19)
    elif i%3==1:tone(S(a)+.1,y,55,-15,None,.5,.08);tone(S(a)+.02,y,208,-21);tone(S(a)+.02,y,220,-24)
    else:tone(x,y-.05,116.5,-21,None,B);tone(x,y-.05,277,-25,294);beatpairs(x,y-.1,.24)
for x in TAGS:                          # sepia pages: the room tone gives way to two bells
    if x.startswith('history'):bell(S(x),.9);bell(S(x)+4*B,.5)
# 4. nothing, nothing: a far heart, then five beats of build, then a dead stop
z=S(not1[-1]);m=int(round((stop-z)/B));tone(S(not1[0]),z,116.5,-28)
for q in(S(not1[0]),S(not1[0])+1.5*B):H(q,.17,62,.2);H(q+.15,.13,62,.2)
for k in range(m):
    H(z+k*B,.46,57,.3);snare(z+k*B,.30 if k%2 else 0)
    H(z+k*B+(.20 if k%5==3 else .15),.34 if k%5 else 0,57,.2)
tone(z,stop,57,-17);tone(z,stop,208,-20);tone(z,stop,269,-25,370);tone(z,stop,360,-26,498)
# 5. the word and the vote
z0=S('word');z1=S('question');y0=S('pick');y1=END-.16
H(z0,.6,55,.36);bell(z0,1.1)
for f,v in((92.5,-15),(185,-20),(220,-24)):tone(z0+.02,z1,f,v)
H(z1,.2,60,.24);bell(z1,.6)
for f,v in((104,-18),(208,-24)):tone(y0,y1,f,v,None,0,.12)
H(S('a'),.2,60,.25);H(S('b'),.26,60,.25);H(S('b')+1.5*B,.18,60,.25);H(y1,.35,60,.05)
# a soft hit on every other cut of the ladder, as in the original
for c in CUTS:
    if S(times[1])<c<S(not1[0])+.1 and min(abs(c-o) for o in ONS)>.12:H(c,.28,57,.24)
# --- effects that belong to visible actions
shp=lambda u:np.sin(np.pi*u)**2
def noise(d,lo,hi,sh):return flt(nz(d),[lo,hi],'band')*sh(T(d)/d)
def pop(q,f=420,g=.25):t=T(.1);add(fx,q,np.sin(2*np.pi*(f*t+f*2*t*t))*np.exp(-34*t),g)
def bub(f,k,d=.18):t=T(d);return np.sin(2*np.pi*(f*t+k*t*t))*np.exp(-24*t)
def gig(f,d=.105):                      # one 'hee': a short breath, then a voiced vowel falling in pitch
    t=T(d);x=signal.sawtooth(2*np.pi*np.cumsum(f*(1.12-.22*t/d))/R);y=flt(x,[260,620],'band')+.9*flt(x,[2100,2900],'band')+.35*flt(x,[3100,3900],'band')
    return y*np.clip((t-.012)/.014,0,1)*np.clip((d-t)/.045,0,1)+.25*flt(nz(d),[1800,6000],'band')*np.exp(-t/.018)
FXL=dict(
 whoosh=lambda q,g:add(fx,q-.1,noise(.26,500,3800,shp),.10*g),
 pop=lambda q,g:pop(q,420,.25*g),popb=lambda q,g:pop(q,560,.25*g),
 crunch=lambda q,g:[add(fx,q+j*.022,noise(.05,900,5200,lambda u:np.exp(-7*u)),.11*g) for j in range(5)],
 thud=lambda q,g:add(fx,q,glide(.3,210,70,1.6)*np.exp(-T(.3)/.07)+.5*flt(nz(.3),[300,1800],'band')*np.exp(-T(.3)/.03),.40*g),
 stamp=lambda q,g:add(fx,q,glide(.25,260,90,1.4)*np.exp(-T(.25)/.05)+.6*flt(nz(.25),[700,4200],'band')*np.exp(-T(.25)/.02),.32*g),
 pour=lambda q,g:add(fx,q,noise(.62,400,2400,lambda u:np.sin(np.pi*u)**.5),.07*g),
 rattle=lambda q,g:[add(fx,q+i*.05,noise(.03,800,2300,lambda u:np.exp(-6*u)),.08*g) for i in range(17)],
 drip=lambda q,g:(add(fx,q,bub(900,5200),.30*g),add(wet,q,bub(900,5200),.2*g)),
 splash=lambda q,g:(add(fx,q,bub(760,4200),.38*g),add(wet,q,bub(760,4200),.25*g),add(fx,q+.02,noise(.5,700,5200,lambda u:np.exp(-8*u)),.2*g)),
 squelch=lambda q,g:[(add(fx,q+o,bub(f,k,.16),.34*g),add(wet,q+o,bub(f,k,.16),.2*g),add(fx,q+o,noise(.13,350,1900,shp),.24*g)) for o,f,k in((0,240,900),(.11,180,2100))],
 rip=lambda q,g:add(fx,q,noise(.3,1500,7000,lambda u:u*(1-u)*4*(np.sin(u*90)>-.2)),.14*g),
 click=lambda q,g:[add(fx,q+o,flt(nz(.05),[1200,6500],'band')*np.exp(-T(.05)/.007)+.5*np.sin(2*np.pi*310*T(.05))*np.exp(-T(.05)/.012),.42*k*g) for o,k in((0,.7),(.055,1))],
 whirr=lambda q,g:add(fx,q,(flt(signal.sawtooth(2*np.pi*np.cumsum(95+45*np.clip(T(.7)/.25,0,1)+4*np.sin(2*np.pi*13*T(.7)))/R),[180,2600],'band')+.3*noise(.7,900,4200,lambda u:1+0*u))*np.sin(np.pi*np.clip(T(.7)/.7,0,1))**.6,.07*g),
 giggle=lambda q,g:[(add(fx,q+i*.135,gig(f),.55*g),add(wet,q+i*.135,gig(f),.25*g)) for i,f in enumerate((520,600,560,470))],
 lick=lambda q,g:add(fx,q,noise(.24,600,2600,shp)*(1+np.sin(2*np.pi*38*T(.24))),.13*g))
for a,o,n,*g in ep.FX:FXL[n](at(a,o),g[0] if g else 1)
d=1.7;t=T(d);ir=np.stack([flt(nz(d),[180,3800],'band')*np.exp(-4.6*t)*np.clip(t/.012,0,1) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=np.stack([signal.fftconvolve(wet[:,c_],ir[:,c_])[:N] for c_ in(0,1)],1)
mus=signal.sosfiltfilt(sos(1,18,'high'),HK*.8,axis=0);mus=np.where(abs(mus)>.9,np.sign(mus)*(.9+np.tanh((abs(mus)-.9)*3)/30),mus);mix=mus+fx*.42+rv*.12
if TL['voice']:                         # voice 6 dB under the bass hits, as measured on the original; only the music above 150 Hz makes room
    v=voice.track(TL)[:N];v=np.pad(v,(0,N-len(v)));bp=lambda x,a,b:signal.sosfiltfilt(sos(3,[a,b],'band'),x)
    def loud(x):e=np.sqrt(signal.fftconvolve(x**2,np.ones(4800)/4800,'same').clip(0));return np.percentile(e[e>e.max()*.05],85)
    i0,i1=int(t0*R),int(cut*R);v=v*loud(bp(mus.mean(1)[i0:i1],30,75))*10**(-6.0/20)/loud(bp(v,250,5000));v=np.tanh(v*1.1)/1.1
    e=signal.sosfiltfilt(sos(1,6,'low'),abs(v)).clip(0);e=np.clip(e/np.percentile(e[e>e.max()*.1],60),0,1)[:,None];lo_=signal.sosfiltfilt(sos(2,150,'low'),mix,axis=0);mix=lo_+(mix-lo_)*(1-.5*e)+v[:,None]
out=('own-' if OWN else '')+'mix.wav';tm='tmp-'+out;sf.write(tm,mix/abs(mix).max()*.9,R)
p=subprocess.run(['ffmpeg','-hide_banner','-i',tm,'-af','loudnorm=I=-14:TP=-1.5:LRA=20:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(p[p.rindex('{'):p.rindex('}')+1])
gain=min(-14-float(j['input_i']),8);subprocess.run(['ffmpeg','-loglevel','error','-y','-i',tm,'-af',f'volume={gain:.2f}dB,alimiter=limit=0.70:level=false:latency=1','-ar','48000',out],check=True);os.remove(tm)
print(out,'pulse hits',n_,'gain',round(gain,1))
