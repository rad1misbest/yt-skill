"""Do the cuts of a finished film land on the bass hits? python cuts_on_beat.py film.mp4"""
import sys,subprocess,numpy as np
from scipy import signal
p=sys.argv[1];v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-vf','scale=36:64','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,64,36,3).astype(int)
d=np.abs(np.diff(v,axis=0)).mean((1,2,3));cuts=[(i+1)/30 for i in range(1,len(d)-1) if d[i]>9 and d[i]>1.5*max(d[i-1],d[i+1])]
R=16000;a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32)
f=signal.sosfiltfilt(signal.butter(3,[150,420],'band',fs=R,output='sos'),a);e=np.sqrt(signal.sosfiltfilt(signal.butter(2,40,'low',fs=R,output='sos'),f**2).clip(0));g=np.gradient(e);pk,_=signal.find_peaks(g,distance=int(.09*R),height=g.max()*.04);h=pk/R
o=[(round(c,2),round(1000*(h[np.argmin(abs(h-c))]-c))) for c in cuts];print('within 40 ms:',sum(abs(x)<=40 for _,x in o),'of',len(o));print('frames',len(v),'seconds',round(len(a)/R,2))
q=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='ignore').stderr;print([l.strip() for l in q.splitlines() if l.strip().startswith(('I:','Peak:'))][-2:])
