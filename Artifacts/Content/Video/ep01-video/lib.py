"""Slide engine for the long video: every information scene is drawn in code, one cached picture per build step."""
import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/home/claude/fix')
from rewarp import bursts
import soundfile as sf
W,H,FPS,SR=1920,1080,24,44100
F="/home/claude/fonts/inter/extras/ttf/"
WHITE=(255,255,255); BLUE=(90,150,255); ORANGE=(255,152,0); MUTE=(150,165,195); DIM=(90,105,140); PANEL=(10,18,38); LINE=(30,48,90); RED=(235,90,100); GREEN=(80,200,140)
_f={}
def font(size,w='Regular'):
    k=(size,w)
    if k not in _f: _f[k]=ImageFont.truetype(F+f'Inter-{w}.ttf',size)
    return _f[k]
def bg():
    g=np.linspace(0,1,H)[:,None,None]; a=(np.array([0,1,2])*(1-g)+np.array([9,19,45])*g)*np.ones((H,W,3)); return Image.fromarray(a.astype(np.uint8))
_ov=cv2.imread('/home/claude/final/overlay.png',cv2.IMREAD_UNCHANGED); _ys,_xs=np.where(_ov[:,:,3]>10)
LOGO=Image.fromarray(cv2.cvtColor(_ov[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1],cv2.COLOR_BGRA2RGBA)); LOGO=LOGO.resize((int(LOGO.width*64/LOGO.height),64),Image.LANCZOS)
def base(title=None,kicker=None):
    im=bg(); im.paste(LOGO,(W-LOGO.width-90,60),LOGO); d=ImageDraw.Draw(im)
    if kicker: d.text((120,70),kicker.upper(),font=font(26,'SemiBold'),fill=BLUE)
    if title: d.text((120,108),title,font=font(64,'SemiBold'),fill=WHITE)
    return im,d
def wrap(d,text,f,maxw):
    out=[]; line=''
    for w in text.split():
        t=(line+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: line=t
        else: out.append(line); line=w
    out.append(line); return out
def para(d,xy,text,size=40,fill=WHITE,w='Regular',maxw=800,lh=1.32,anchor='la'):
    f=font(size,w); x,y=xy
    for ln in wrap(d,text,f,maxw): d.text((x,y),ln,font=f,fill=fill,anchor=anchor); y+=int(size*lh)
    return y
def panel(d,box,fill=PANEL,outline=LINE,r=22,width=2): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def pic(im,path_or_arr,box,radius=18):
    a=cv2.imread(path_or_arr) if isinstance(path_or_arr,str) else path_or_arr; x0,y0,x1,y1=box; bw,bh=x1-x0,y1-y0; h,w=a.shape[:2]; s=max(bw/w,bh/h); a=cv2.resize(a,(int(w*s+1),int(h*s+1)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    ox=(a.shape[1]-bw)//2; oy=(a.shape[0]-bh)//2; p=Image.fromarray(cv2.cvtColor(a[oy:oy+bh,ox:ox+bw],cv2.COLOR_BGR2RGB)); m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle([0,0,bw-1,bh-1],radius,fill=255); im.paste(p,(x0,y0),m); ImageDraw.Draw(im).rounded_rectangle(box,radius,outline=LINE,width=2)
import json, os, re
_NUM={'1':'one','2':'two','3':'three','4':'four','5':'five','8':'eight','10':'ten','50':'fifty','60':'sixty','62':'sixty-two','100':'hundred'}
def _norm(t): return [ _NUM.get(w,w) for w in re.sub(r"[^a-z0-9' ]"," ",t.lower().replace("-"," ")).split() ]
def chunks(wav):
    """Speech split at its pauses, each piece transcribed: [(start, end, words)]. Cached beside the recording."""
    c=wav+'.chunks.json'
    if os.path.exists(c): return json.load(open(c))
    sys.path.insert(0,'/home/claude/asr'); from tr import tr
    b=bursts(wav,drop=25,gap=30); out=[]
    for a0,a1 in b:
        if a1-a0<0.12: continue
        out.append((float(a0),float(a1),_norm(tr(wav,max(0,a0-0.1),a1+0.15))))
    json.dump(out,open(c,'w')); return out
def cue_times(wav,text,phrases):
    """When each phrase starts: found in the transcript of the pause-to-pause piece that holds it."""
    ch=chunks(wav); out=[]; ci=0
    a,_=sf.read(wav); b=bursts(wav,drop=25,gap=8); s0,s1=b[0][0],b[-1][1]; low=text.lower(); pos=0
    for p in phrases:
        key=_norm(p)[:3]; t=None
        for j in range(ci,len(ch)):
            w=ch[j][2]
            for n in (3,2):
                kk=key[:n]
                hit=[i for i in range(len(w)-len(kk)+1) if w[i:i+len(kk)]==kk]
                if hit and len(kk)>=min(2,len(key)): t=ch[j][0]+(hit[0]/max(1,len(w)))*(ch[j][1]-ch[j][0]); ci=j; break
            if t is not None: break
        i=low.find(p.lower(),pos); pos=max(pos,i)
        if t is None: t=s0+(i/len(text))*(s1-s0); print('   cue by position:',p)
        out.append(float(max(out[-1]+0.25 if out else 0,t-0.1)))
    return out
class Scene:
    """render(k) -> PIL image for k cues passed. frames() yields the scene with short cross-fades at each cue."""
    def __init__(s,wav,text,phrases,render,tail=0.45):
        s.wav=wav; s.cues=cue_times(wav,text,phrases) if phrases else []; s.render=render; a,_=sf.read(wav); s.n=int(np.ceil((len(a)/SR+tail)*FPS)); s._c={}
    def img(s,k):
        if k not in s._c: s._c[k]=cv2.cvtColor(np.array(s.render(k).convert('RGB')),cv2.COLOR_RGB2BGR)
        return s._c[k]
    def frames(s):
        for i in range(s.n):
            t=i/FPS; k=sum(1 for c in s.cues if c<=t)
            if k>0 and t-s.cues[k-1]<0.3: u=(t-s.cues[k-1])/0.3; yield cv2.addWeighted(s.img(k),u,s.img(k-1),1-u,0)
            else: yield s.img(k)
