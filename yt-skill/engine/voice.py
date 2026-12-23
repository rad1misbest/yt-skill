"""One recording of the whole script -> one clip per line, with word times. The thief's lines get their own sound.
Takes every mp3/wav in voice/ (one take is enough, several work too). Lines are found by their words, so order does not matter."""
import glob,json,os,re,subprocess,difflib,hashlib,numpy as np,soundfile as sf
R=48000
THIEF="rubberband=pitch=1.19:formant=shifted:tempo=0.97,highpass=f=170,equalizer=f=1300:t=q:w=1.1:g=6,equalizer=f=350:t=q:w=1:g=-4"
OTHER={'deep':"rubberband=pitch=0.82:formant=shifted,equalizer=f=140:t=q:w=1:g=3,equalizer=f=2600:t=q:w=1:g=2",'boyish':"rubberband=pitch=1.33:formant=preserved:tempo=0.95,highpass=f=150,equalizer=f=1000:t=q:w=1.2:g=5"}
NUM=dict(zip('0 1 2 3 4 5 6 7 8 9 10'.split(),'zero one two three four five six seven eight nine ten'.split()))
norm=lambda x:(lambda y:NUM.get(y,y))(re.sub(r"[^a-z0-9]",'',x.lower()))
def raw(f,r):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(r),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
def ff(x,af):
    p=subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(R),'-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True);return np.frombuffer(p.stdout,np.float32)
def words(files):
    key=hashlib.md5(b''.join(open(f,'rb').read() for f in files)).hexdigest();c='voice/words.json'
    if os.path.exists(c):
        d=json.load(open(c))
        if d['key']==key:return d['w']
    from faster_whisper import WhisperModel
    m=WhisperModel('small.en',device='cpu',compute_type='int8');out=[]
    for i,f in enumerate(files):
        sg,_=m.transcribe(raw(f,16000),word_timestamps=True,condition_on_previous_text=False);out+=[[i,w.word.strip(),w.start,w.end] for s in sg for w in s.words if w.end-w.start>.01 or norm(w.word) in('minute','hour','day')]
    json.dump(dict(key=key,w=out),open(c,'w'));return out
def run(ep):
    files=sorted(f for f in glob.glob('voice/*.*') if f.lower().endswith(('.mp3','.wav','.m4a')) and not os.path.basename(f).startswith('line-'))
    if not files:raise SystemExit('No recording in voice/')
    W=words(files);A=[raw(f,R) for f in files];used=set();hit={};lines=[(i,who,[norm(x) for x in t.replace('*','').split()]) for i,(_,who,_,t) in enumerate(ep.LINES)]
    for i,who,tk in sorted(lines,key=lambda q:-len(q[2])):          # longest first, each word used once
        best=None
        for n in range(max(1,len(tk)-1),len(tk)+2):
            for a in range(len(W)-n+1):
                if any(j in used for j in range(a,a+n)) or W[a][0]!=W[a+n-1][0]:continue
                q=difflib.SequenceMatcher(None,' '.join(tk),' '.join(norm(x[1]) for x in W[a:a+n])).ratio()
                lo=max([h[0] for k,h in hit.items() if k<i and W[h[0]][0]==W[a][0]],default=-1);hi=min([h[0] for k,h in hit.items() if k>i and W[h[0]][0]==W[a][0]],default=1e9)
                q-=.25*(not lo<a<hi)+a*1e-5
                if best is None or q>best[0]:best=(q,a,n)
        if not best or best[0]<.5:print('NOT FOUND:',ep.LINES[i][3]);continue
        hit[i]=(best[1],best[2],round(best[0],2));used|=set(range(best[1],best[1]+best[2]))
    out=[];miss=[i for i,_,_ in lines if i not in hit]
    if miss:raise SystemExit(f'{len(miss)} lines missing in the recording')
    for i,who,tk in lines:
        a,n,q=hit[i];f=W[a][0];x=A[f];s,e=W[a][2],W[a+n-1][3];ps=W[a-1][3] if a and W[a-1][0]==f else 0;nx=W[a+n][2] if a+n<len(W) and W[a+n][0]==f else len(x)/R
        env=lambda t0,t1:np.array([x[int(t*R):int(t*R)+480].std() if int(t*R)+480<=len(x) else 0 for t in np.arange(max(0,t0),max(t0+.01,t1),.01)])
        g0=max(0,ps-.05,s-.30);v=env(g0,s+.06);c0=g0+.01*(len(v)-1-int(np.argmin(v[::-1])))      # quietest point before and after = the cut
        g1=min(nx+.05,e+.45);v=env(e-.06,g1);c1=max(0,e-.06)+.01*int(np.argmin(v))+.01
        y=x[int(c0*R):int(c1*R)].copy();loud=np.where(np.convolve(abs(y),np.ones(480)/480,'same')>.012)[0];p,z=max(0,loud[0]-int(.02*R)),min(len(y),loud[-1]+int(.06*R));y=y[p:z];o=c0+p/R;r=1
        if who!='N':m=len(y);y=ff(y,OTHER.get(getattr(ep,'THIEF_VOICE',''),THIEF));r=len(y)/m
        d_=len(y)/R;B=.388889;over=(d_+.07)/B%1*B                    # a hair over a beat: speed up by at most 7 % and save the beat
        if who=='N' and over<.07*d_ and d_>B:t=d_/(d_-over-.005);y=ff(y,f'rubberband=tempo={t:.4f}');r/=t
        y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.11;k=int(.008*R);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);sf.write(f'voice/line-{i:02d}.wav',y,R);d=len(y)/R
        st=[max(0,(w_[2]-o)*r) for w_ in W[a:a+n]]
        if n!=len(tk):st=[st[0]+(d-st[0])*j/len(tk) for j in range(len(tk))]
        st[0]=0;out.append(dict(d=round(d,3),match=q,words=[dict(s=round(u,3),e=round(v,3)) for u,v in zip(st,st[1:]+[d])]))
    json.dump(out,open('voice/lines.json','w'),indent=1);print(len(out),'lines cut from',len(files),'file(s), lowest match',min(o['match'] for o in out),'| speech',round(sum(o['d'] for o in out),1),'s')
def track(tl):
    v=np.zeros(int(tl['end']*R))
    for i,l in enumerate(tl['lines']):
        y,_=sf.read(f'voice/line-{i:02d}.wav');a=int(l['s']*R);n=min(len(y),len(v)-a);v[a:a+n]+=y[:n]
    return v
