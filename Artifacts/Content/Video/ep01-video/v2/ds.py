"""Design system for the narrated sections: type, colour, grid and drawing primitives. 1920x1080."""
import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'/home/claude/ep1v')
import lib as L1
from lib import Scene, cue_times, chunks, W, H, FPS, SR
_l=np.array(L1.LOGO.convert('RGB')).astype(np.int16); _a=np.clip((_l.max(2)-14)*5,0,255).astype(np.uint8); _ys,_xs=np.where(_a>40)
LOGO=Image.fromarray(np.dstack([_l.astype(np.uint8),_a]))
LOGO=LOGO.crop((_xs.min(),_ys.min(),_xs.max()+1,_ys.max()+1)); LOGO=LOGO.resize((int(LOGO.width*40/LOGO.height),40),Image.LANCZOS)
M=128                                   # outer margin
WHITE=(245,247,250); SOFT=(205,210,217); MUTE=(139,147,156); DIM=(92,99,110); BLUE=(29,155,240); LBLUE=(92,200,255); ORANGE=(255,152,0); RED=(244,33,46); CANDLE=(41,98,255)
CARD=(11,13,16); EDGE=(38,43,56); RULE=(30,34,45)
X='/home/claude/fonts/x/'
FP={'h':(X+'Lexend.ttf',600),'hm':(X+'Lexend.ttf',400),'m':(X+'SometypeMono.ttf',500),'mb':(X+'SometypeMono.ttf',700),'b':(X+'Manrope.ttf',500),'bm':(X+'Manrope.ttf',600),'bs':(X+'Manrope.ttf',700)}
_f={}
def F(kind,size):
    k=(kind,size)
    if k not in _f:
        p,w=FP[kind]; f=ImageFont.truetype(p,size)
        if w: f.set_variation_by_axes([w])
        _f[k]=f
    return _f[k]
TRACK={'h':-0.034,'hm':-0.026,'m':0.0,'mb':0.0,'b':-0.004,'bm':-0.006,'bs':-0.008}
def tw(text,kind,size,track=None):
    tr=(TRACK[kind] if track is None else track)*size; return F(kind,size).getlength(text)+tr*max(0,len(text)-1)
def T(d,xy,text,kind='b',size=36,fill=WHITE,anchor='l',track=None):
    """Tracked text. xy is the left/centre/right point on the text's vertical middle."""
    f=F(kind,size); tr=(TRACK[kind] if track is None else track)*size; w=tw(text,kind,size,track); x,y=xy
    x={'l':x,'m':x-w/2,'r':x-w}[anchor]
    if abs(tr)<0.01: d.text((x,y),text,font=f,fill=fill,anchor='lm'); return w
    for i,ch in enumerate(text): d.text((x+f.getlength(text[:i])+tr*i,y),ch,font=f,fill=fill,anchor='lm')
    return w
def wrap(text,kind,size,maxw):
    out=[]; line=''
    for w_ in text.split():
        t=(line+' '+w_).strip()
        if tw(t,kind,size)<=maxw: line=t
        else: out.append(line); line=w_
    out.append(line); return out
def P(d,xy,text,kind='b',size=34,fill=SOFT,maxw=700,lh=1.42,anchor='l'):
    x,y=xy
    for ln in wrap(text,kind,size,maxw): T(d,(x,y+size*0.6),ln,kind,size,fill,anchor); y+=int(size*lh)
    return y
_bg=None
def bg():
    global _bg
    if _bg is None: _bg=Image.new('RGB',(W,H),(0,0,0))
    return _bg.copy()
SECTIONS=['The order','The skill','The plan','The tests','Learn first','Ignore','Keep score','The scoreboard','Your plan','On the chart','Limits','Recap']
AX=H-66
def base(title=None,kicker=None,sec=None):
    im=bg(); im.paste(LOGO,(W-M-LOGO.width,80),LOGO); d=ImageDraw.Draw(im)
    if kicker:
        w=T(d,(M,100),f"{(sec or 0)+1:02d}",'mb',24,LBLUE) if sec is not None else 0; T(d,(M+w+(18 if w else 0),100),kicker.upper(),'m',24,MUTE,track=0.1)
    if title: T(d,(M-4,180),title,'h',78,WHITE)
    if sec is not None:                     # footer drawn like a chart's time axis: one tick per section, filled up to now
        n=len(SECTIONS); x0,x1=M,W-M-420; step=(x1-x0)/(n-1); d.line([x0,AX,x1,AX],fill=RULE,width=2); d.line([x0,AX,x0+step*sec,AX],fill=BLUE,width=2)
        for i in range(n): x=x0+step*i; d.line([x,AX-(9 if i==sec else 5),x,AX+(9 if i==sec else 5)],fill=BLUE if i<=sec else EDGE,width=3 if i==sec else 2)
        xs=x0+step*sec; lab=SECTIONS[sec].upper(); wl=tw(lab,'m',17,0.1); T(d,(min(max(xs-wl/2,x0),x1-wl),AX+28),lab,'m',17,LBLUE,track=0.1)
        T(d,(W-M,AX),"HOW TO START DAY TRADING",'m',17,DIM,'r',track=0.1)
    return im,d
def card(d,box,fill=CARD,outline=EDGE,r=8,width=2): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def chip(d,xy,text,fill=CARD,fg=SOFT,outline=EDGE,kind='m',size=24,padx=20,h=50):
    x,y=xy; w=tw(text,kind,size)+2*padx; d.rounded_rectangle([x,y,x+w,y+h],6,fill=fill,outline=outline,width=2); T(d,(x+padx,y+h/2),text,kind,size,fg); return x+w
def pic(im,arr,box,radius=8,shadow=False):
    a=cv2.imread(arr) if isinstance(arr,str) else arr; x0,y0,x1,y1=box; bw,bh=x1-x0,y1-y0; h,w=a.shape[:2]; s=max(bw/w,bh/h); a=cv2.resize(a,(int(w*s+1),int(h*s+1)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    ox=(a.shape[1]-bw)//2; oy=(a.shape[0]-bh)//2; p=Image.fromarray(cv2.cvtColor(a[oy:oy+bh,ox:ox+bw],cv2.COLOR_BGR2RGB)); m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle([0,0,bw-1,bh-1],radius,fill=255)
    if shadow:
        sh=Image.new('RGBA',(bw+160,bh+160),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([80,96,bw+80,bh+96],radius,fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(34)); im.paste(sh,(x0-80,y0-80),sh)
    im.paste(p,(x0,y0),m); ImageDraw.Draw(im).rounded_rectangle(box,radius,outline=EDGE,width=2)
def num(d,xy,n,size=30,fill=LBLUE): T(d,xy,f"{n:02d}",'mb',size,fill)
def check(d,xy,s=30,fill=BLUE,ok=True):
    x,y=xy; d.ellipse([x,y,x+s,y+s],fill=fill if ok else None,outline=fill,width=3)
    if ok: d.line([x+s*0.27,y+s*0.52,x+s*0.44,y+s*0.69,x+s*0.74,y+s*0.33],fill=WHITE,width=max(3,s//9),joint='curve')
def strike(d,xy,text,kind='bm',size=38):
    w=T(d,xy,text,kind,size,DIM); d.line([xy[0]-8,xy[1]+2,xy[0]+w+8,xy[1]+2],fill=RED,width=4)
