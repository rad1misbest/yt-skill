"""Flat colour + ink line + diagonal hatch shadows. Two canvases: colour and shade.
Every object also paints 0 into the shade canvas, so shadows are hidden by what is in front."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib'))
import skia as sk,numpy as np
from math import *
W,H=1080,1920
INK='15110f'
def C(c,a=255):return sk.Color(int(c[:2],16),int(c[2:4],16),int(c[4:6],16),int(a))
class G:
    hatch=True;ink=True
def begin(bg='f1e4cb'):
    G.a=np.zeros((H,W,4),np.uint8);G.s=np.zeros((H,W,4),np.uint8)
    G.A=sk.Surface(G.a,colorType=sk.kRGBA_8888_ColorType);G.S=sk.Surface(G.s,colorType=sk.kRGBA_8888_ColorType)
    G.c=G.A.getCanvas();G.d=G.S.getCanvas();G.c.clear(C(bg));G.d.clear(sk.ColorBLACK)
def push(x=0,y=0,s=1,r=0,sy=None):
    for c in(G.c,G.d):c.save();c.translate(x,y);c.rotate(r);c.scale(s,s if sy is None else sy)
def pop():
    for c in(G.c,G.d):c.restore()
def poly(pts,close=True):
    p=sk.Path();p.moveTo(*pts[0]);[p.lineTo(*q) for q in pts[1:]]
    if close:p.close()
    return p
def blob(pts,close=True,k=.5):
    """smooth curve through points (Catmull-Rom)"""
    n=len(pts);p=sk.Path();p.moveTo(*pts[0]);g=lambda i:pts[i%n] if close else pts[max(0,min(n-1,i))]
    for i in range(n if close else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);u=k/3*2
        p.cubicTo(b[0]+(c[0]-a[0])*u/2,b[1]+(c[1]-a[1])*u/2,c[0]-(d[0]-b[0])*u/2,c[1]-(d[1]-b[1])*u/2,*c)
    if close:p.close()
    return p
def oval(x,y,a,b):p=sk.Path();p.addOval(sk.Rect.MakeLTRB(x-a,y-b,x+a,y+b));return p
def rect(x,y,w,h,r=0):p=sk.Path();p.addRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r);return p
def tube(pts,w,k=.5):
    """constant width limb as a filled path"""
    q=sk.Paint(Style=sk.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=sk.Paint.kButt_Cap,StrokeJoin=sk.Paint.kRound_Join)
    d=sk.Path();q.getFillPath(blob(pts,False,k),d);return sk.Simplify(d) or d
def fill(p,c,a=255):
    G.c.drawPath(p,sk.Paint(AntiAlias=True,Color=C(c,a)))
    if a==255:G.d.drawPath(p,sk.Paint(AntiAlias=True,Color=sk.ColorBLACK))
def line(p,w=5,c=INK,a=255):
    if G.ink or c!=INK:G.c.drawPath(p,sk.Paint(AntiAlias=True,Color=C(c,a),Style=sk.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=sk.Paint.kRound_Cap,StrokeJoin=sk.Paint.kRound_Join))
def shade(p,v=.6,blur=18,clip=None):
    """v 0..1 = how dense the hatching gets"""
    G.d.save()
    if clip is not None:G.d.clipPath(clip,True)
    q=sk.Paint(AntiAlias=True,Color=sk.Color(255,255,255,int(255*v)))
    if blur:q.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,blur))
    G.d.drawPath(p,q);G.d.restore()
def shape(p,c,w=5,sh=()):
    fill(p,c)
    for q in sh:shade(q[0],q[1],q[2] if len(q)>2 else 18,p)
    if w:line(p,w)
def clip(p):
    for c in(G.c,G.d):c.save();c.clipPath(p,True)
_f={}
FONTS={'seguibl.ttf':['C:/Windows/Fonts/seguibl.ttf','/System/Library/Fonts/Supplemental/Arial Black.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'],
 'georgiab.ttf':['C:/Windows/Fonts/georgiab.ttf','/System/Library/Fonts/Supplemental/Georgia Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']}
def font(size,f='seguibl.ttf'):
    k=(size,f)
    if k not in _f:
        p=next((q for q in FONTS.get(f,[f]) if os.path.exists(q)),None)
        if not p:raise SystemExit(f'No font for {f}. Add a path to FONTS in ink.py.')
        _f[k]=sk.Font(sk.Typeface.MakeFromFile(p),size)
    return _f[k]
def text(x,y,s,size,c='ffffff',f='seguibl.ttf',edge=0,ec='15110f',anchor=.5):
    ft=font(size,f);x-=ft.measureText(s)*anchor
    if edge:G.c.drawString(s,x,y,ft,sk.Paint(AntiAlias=True,Color=C(ec),Style=sk.Paint.kStroke_Style,StrokeWidth=edge,StrokeJoin=sk.Paint.kRound_Join))
    G.c.drawString(s,x,y,ft,sk.Paint(AntiAlias=True,Color=C(c)))
_y,_x=np.mgrid[0:H,0:W].astype(np.float32)
_u=(_x*.62+_y*.785)/8.5;TRI=abs((_u%1)-.5)*2
_r=np.hypot((_x-W/2)/(W*.62),(_y-H*.46)/(H*.56))
def finish(dark=0):
    """dark 0..1 = noir mode: grey wash plus hatching that closes in from the edges"""
    G.A.flushAndSubmit();G.S.flushAndSubmit()
    im=G.a[:,:,:3].astype(np.float32)
    if dark:
        g=im.mean(2,keepdims=True);im=im*(1-.45*dark)+g*.45*dark;im*=(1-.38*dark)
    if G.hatch:
        S=G.s[:,:,0].astype(np.float32)/255
        if dark:S=np.maximum(S,np.clip((_r-.55)*1.5,0,1)*dark)
        a=np.clip((S*.92-TRI)*4.2+.35,0,1)*(S>.02)
        im*=(1-.2*S)[:,:,None]
        im=im*(1-a[:,:,None])+np.array([21,17,15],np.float32)*a[:,:,None]
    out=np.clip(im,0,255).astype(np.uint8);G.a[:,:,:3]=out;G.a[:,:,3]=255
    G.A=sk.Surface(G.a,colorType=sk.kRGBA_8888_ColorType);G.c=G.A.getCanvas()   # captions go on top, no hatch
def result():G.A.flushAndSubmit();return G.a[:,:,:3].copy()
