"""LINES of the episode -> timeline.json. Every line starts on a beat. With voice/lines.json the lengths come from the voice."""
import json,math,os,sys
def syl(x):import re;return max(1,len(re.findall('[aeiouy]+',re.sub('e$','',x.lower()))))
def build(ep,voice=True):
    B=.388889;V=json.load(open('voice/lines.json')) if voice and os.path.exists('voice/lines.json') else None;out=[];b=0
    for i,(tag,who,beats,txt) in enumerate(ep.LINES):
        s=b*B if i else .05;toks=[x for x in txt.split()];key=[x.startswith('*') for x in toks];clean=[x.replace('*','') for x in toks];slot=beats*B
        if V:
            v=V[i];n=max(beats,math.ceil((v['d']+.07-(0 if i else -.05))/B));ws=[dict(w=c,s=round(s+x['s'],3),e=round(s+x['e'],3),k=k) for c,x,k in zip(clean,v['words'],key)];d=v['d']
        else:
            n=beats;wt=[syl(c)+.6 for c in clean];d=min(slot-(.05 if i==0 else 0),sum(wt)*.17+.1);ws=[];c0=s
            for c,x,k in zip(clean,wt,key):e=c0+d*x/sum(wt);ws.append(dict(w=c,s=round(c0,3),e=round(e,3),k=k));c0=e
        if who=='T':ws[0]['w']='"'+ws[0]['w'];ws[-1]['w']+='"'
        out.append(dict(tag=tag,who=who,s=round(s,4),e=round(s+d,4),beats=n,words=ws));b+=n
    end=round(b*B*30)/30;json.dump(dict(beat=B,end=end,voice=bool(V),lines=out),open('timeline.json','w'),indent=1);return end,b
