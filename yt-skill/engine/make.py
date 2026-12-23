"""python make.py <step> from the episode folder (the one with episode.py)
  folder [PATH]  show or set the folder where all videos are saved (works from anywhere)
  prompt         VOICE-PROMPT.md: one text for one recording
  voice          cut the recording in voice/ into lines
  sheet          timeline and contact sheet
  sound          timeline and mix.wav
  render NAME    everything into finished/NAME.mp4 in the video folder (captions only when voice/ is empty). Add own for the synthesised pulse, novoice for captions only"""
import sys,os,subprocess,json,re
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.getcwd()];PY=sys.executable
CONF=os.path.join(os.path.expanduser('~'),'.yt-skill.json')
def folder(p=None):
    """The choice lives in the home folder, so it survives an update of the skill and is never shared with it."""
    if p:
        p=os.path.abspath(os.path.expanduser(p))
        for d in('episodes','finished'):os.makedirs(os.path.join(p,d),exist_ok=True)
        f=os.path.join(p,'series.json')
        if not os.path.exists(f):json.dump({"crime_line":"This guy just ___ your lunch.","season":1,"confession_rows":[],"episodes":[]},open(f,'w',encoding='utf-8'),indent=2)
        json.dump({'folder':p},open(CONF,'w',encoding='utf-8'))
    q=json.load(open(CONF,encoding='utf-8')).get('folder') if os.path.exists(CONF) else None
    return q if q and os.path.isdir(q) else None
if sys.argv[1:2]==['folder']:print(folder(' '.join(sys.argv[2:])) or 'NOT SET');sys.exit()
import timeline
def tl(v=True):
    import episode as ep;end,b=timeline.build(ep,v);print(len(ep.LINES),'lines',b,'beats',round(end,1),'s',sum(len(l[3].split()) for l in ep.LINES),'words');return end
def prompt():
    import episode as ep;P=[];cur=[]
    for tag,who,_,x in ep.LINES:
        if cur and(tag.startswith(('time','nothing','sound','crack','question','pick')) ):P.append(' '.join(cur));cur=[]
        cur.append(x.replace('*',''))
    P.append(' '.join(cur));txt='\n\n'.join(P)
    open('VOICE-PROMPT.md','w',encoding='utf-8').write(f"# Voice prompt: {ep.TITLE}\n\nOne voice, one take, one file. The thief's lines are part of the text. The skill cuts them out and changes their sound.\n\n**Voice:** any dry, calm, slightly amused narrator at a brisk pace\n\n**Text to paste:**\n\n```\n{txt}\n```\n\nSave the file into `voice/`. Any name works. Voice only, no music.\n");print(txt,'\n\ncharacters',len(txt))
def go(cmds):
    ps=[subprocess.Popen(c) for c in cmds];bad=[p.args for p in ps if p.wait()]
    if bad:raise SystemExit(f'failed: {bad}')
a=sys.argv[1:] or ['help'];s=a[0];v='novoice' not in a;env=os.environ
if 'own' in a:env['OWN']='1'
if s=='help':print(__doc__)
if s=='prompt':prompt()
if s=='voice':
    import voice,episode;voice.run(episode)
if s=='sheet':tl(v);go([[PY,HERE+'/film.py','sheet','contact-sheet.jpg']])
if s=='still':go([[PY,HERE+'/film.py','still',*a[1:]]])
if s=='sound':tl(v);go([[PY,HERE+'/score.py']])
if s=='render':
    base=folder()
    if not base:raise SystemExit('No video folder yet. Run: make.py folder "<path>"')
    n=os.path.join(base,'finished',a[1]);tl(v);K=8;go([[PY,HERE+'/film.py','part',f'tmp-{k}.mp4',str(k),str(K)] for k in range(K)]+[[PY,HERE+'/score.py']])
    open('tmp-list.txt','w').write(''.join(f"file 'tmp-{k}.mp4'\n" for k in range(K)));mix='own-mix.wav' if 'own' in a else 'mix.wav'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i','tmp-list.txt','-i',mix,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',n+'.mp4'],check=True)
    [os.remove(f'tmp-{k}.mp4') for k in range(K)];os.remove('tmp-list.txt');go([[PY,HERE+'/check.py',n+'.mp4']]);print('saved:',n+'.mp4')
