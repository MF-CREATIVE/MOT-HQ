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
WHITE=(244,247,255); SOFT=(200,210,232); MUTE=(146,160,194); DIM=(88,102,140); BLUE=(41,98,255); LBLUE=(122,162,255); ORANGE=(255,152,0); RED=(240,96,108)
CARD=(11,20,42); EDGE=(30,44,84); RULE=(26,38,72)
FP={'h':('/home/claude/fonts/x/SpaceGrotesk.ttf',700),'hm':('/home/claude/fonts/x/SpaceGrotesk.ttf',500),'m':('/home/claude/fonts/x/JetBrainsMono.ttf',500),'mb':('/home/claude/fonts/x/JetBrainsMono.ttf',700),
    'b':('/home/claude/fonts/inter/extras/ttf/Inter-Regular.ttf',None),'bm':('/home/claude/fonts/inter/extras/ttf/Inter-Medium.ttf',None),'bs':('/home/claude/fonts/inter/extras/ttf/Inter-SemiBold.ttf',None)}
_f={}
def F(kind,size):
    k=(kind,size)
    if k not in _f:
        p,w=FP[kind]; f=ImageFont.truetype(p,size)
        if w: f.set_variation_by_axes([w])
        _f[k]=f
    return _f[k]
TRACK={'h':-0.022,'hm':-0.015,'m':0.04,'mb':0.04,'b':0,'bm':0,'bs':-0.006}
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
    if _bg is None:
        g=np.linspace(0,1,H)[:,None,None]; a=(np.array([3,5,12])*(1-g)+np.array([8,16,38])*g)*np.ones((H,W,3))
        yy,xx=np.mgrid[0:H,0:W]; glow=np.exp(-(((xx-260)/900)**2+((yy+120)/620)**2))[:,:,None]*np.array([10,26,70]); a=a+glow
        a[::54,:,:]+=2.2; a[:,::54,:]+=2.2                                    # faint chart-paper grid
        _bg=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    return _bg.copy()
SECTIONS=['The order','The skill','The plan','The tests','Learn first','Ignore','Keep score','The scoreboard','Your plan','On the chart','Limits','Recap']
def base(title=None,kicker=None,sec=None):
    im=bg(); im.paste(LOGO,(W-M-LOGO.width,84),LOGO); d=ImageDraw.Draw(im)
    if kicker: d.rectangle([M,100,M+34,104],fill=BLUE); T(d,(M+50,102),kicker.upper(),'m',24,LBLUE,track=0.14)
    if title: T(d,(M-3,176),title,'h',74,WHITE)
    if sec is not None:
        d.line([M,H-78,W-M,H-78],fill=RULE,width=2); T(d,(M,H-48),f"{sec+1:02d}",'mb',20,LBLUE); T(d,(M+38,H-48),f"/ {len(SECTIONS):02d}",'m',20,DIM); T(d,(W-M,H-48),"HOW TO START DAY TRADING",'m',18,DIM,'r',track=0.16)
        for i in range(len(SECTIONS)): x=M+150+i*26; d.rounded_rectangle([x,H-51,x+18,H-45],3,fill=BLUE if i==sec else (LBLUE if i<sec else RULE))
    return im,d
def card(d,box,fill=CARD,outline=EDGE,r=24,width=2): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def chip(d,xy,text,fill=CARD,fg=SOFT,outline=EDGE,kind='m',size=24,padx=20,h=50):
    x,y=xy; w=tw(text,kind,size)+2*padx; d.rounded_rectangle([x,y,x+w,y+h],h//2,fill=fill,outline=outline,width=2); T(d,(x+padx,y+h/2),text,kind,size,fg); return x+w
def pic(im,arr,box,radius=22,shadow=True):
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
