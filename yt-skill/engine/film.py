"""Renderer. Run through make.py, from the episode folder."""
import subprocess,sys,os,time
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.getcwd()]
from kit import *
import kit
from PIL import Image
load();import episode as ep
END=TL.d['end'];SHOTS=sorted([(round(at(a,o)*30)/30,f,k) for a,o,f,k in ep.SHOTS],key=lambda q:q[0])
GR=[]
for l in TL.d['lines']:
    g=[]
    for x in l['words']:
        if g and x['w']!='of' and(x['k'] or g[-1]['k'] or len(g)>=3 or sum(len(q['w']) for q in g)+len(x['w'])>13):GR.append(g);g=[]
        g.append(x)
    if g:GR.append(g)
def caption(t):
    for i,g in enumerate(GR):
        a=g[0]['s'];b=min(g[-1]['e']+.12,GR[i+1][0]['s'] if i+1<len(GR) else 99)
        if a<=t<b:
            tx=[x['w'].upper() if x['k'] else x['w'] for x in g];z=.86+.14*min(1,(t-a)/.08);G.c.save();G.c.translate(W/2,CAPY);G.c.scale(z,z);ft=font(84);x=-ft.measureText(' '.join(tx))/2
            for q,s in zip(g,tx):text(x,0,s,84,'ffd21f' if q['k'] else 'ffffff',edge=22,anchor=0);x+=ft.measureText(s+' ')
            G.c.restore();return
def frame(t):
    begin();getattr(ep,'before',lambda t:None)(t);s=[q for q in SHOTS if q[0]<=t+1e-6][-1];s[1](t,t-s[0]);finish(s[2]);caption(t);return result()
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':[Image.fromarray(frame(float(t))).save(f'still-{t}.png') for t in sys.argv[2:]]
    if m=='sheet':
        T=[.03]+[q[0]+((SHOTS[i+1][0] if i+1<len(SHOTS) else END)-q[0])*.62 for i,q in enumerate(SHOTS)];im=Image.new('RGB',(8*216,-(-len(T)//8)*384))
        for i,t in enumerate(T):im.paste(Image.fromarray(frame(t)).resize((216,384),Image.LANCZOS),(i%8*216,i//8*384))
        im.save(sys.argv[2],quality=92);print(len(SHOTS),'shots, average',round(END/len(SHOTS),2),'s, length',END)
    if m=='part':
        k,N=int(sys.argv[3]),int(sys.argv[4]);n=round(END*FPS)
        ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','16',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(n*k//N,n*(k+1)//N):ff.stdin.write(frame(i/FPS).tobytes())
        ff.stdin.close();assert ff.wait()==0
