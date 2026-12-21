"""TradingView-accurate candle chart renderer in the Founder's colours.
Geometry follows the open-source TradingView Lightweight Charts rules (bar spacing, optimal candle
width, wick/body parity, whole-pixel snapping, autoscale with scale margins). All drawing is on whole
device pixels with no antialiasing except text. Sizes are in CSS px times `pr` (device pixel ratio)."""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFont
import livechart2 as L
F="/home/claude/fonts/inter/extras/ttf/"
UP=(41,98,255); DOWN=(219,219,219); VUP=(36,86,223); VDN=(83,13,37)
TXT=(4,62,136); LINE=(6,48,108); LEG=(0,59,128); VAL=(219,219,219); TAG=(255,152,0); TAGTXT=(19,19,19)
BG_TOP=(0,1,2); BG_BOT=(9,19,45)
TICK=0.25
def to_price(q): return round((22000+(q-100)*12.5)/TICK)*TICK
def candle_width(spacing,pr):
    if 2.5<=spacing<=4: w=math.floor(3*pr)
    else:
        coeff=1-0.2*math.atan(max(4,spacing)-4)/(math.pi*0.5)
        w=max(math.floor(pr),min(math.floor(spacing*coeff*pr),math.floor(spacing*pr)))
    wick=math.floor(pr)
    if w>=2 and (wick%2)!=(w%2): w-=1
    return w,wick
def nice_step(span_per_px,min_px):
    raw=span_per_px*min_px; mag=10**math.floor(math.log10(raw))
    for m in (1,2,2.5,5,10):
        s=m*mag
        if s>=raw and abs(s/TICK-round(s/TICK))<1e-9: return s
    return 10*mag
class TVChart:
    def __init__(self, live, css_w, css_h, pr=1, spacing=6.0, right_offset=5, start_clock=(9,41,20), interval=5,
                 scale_w=None, time_h=26, margin_top=0.10, margin_bot=0.30, vol_frac=0.20, font=12):
        self.live=live; self.pr=pr; self.W=int(css_w*pr); self.H=int(css_h*pr); self.sp=spacing; self.ro=right_offset
        _f=ImageFont.truetype(F+"Inter-Medium.ttf",int(font*pr))
        if scale_w is None: scale_w=math.ceil(_f.getlength("22,888.88")/pr)+16
        self.sw=int(scale_w*pr); self.th=int(time_h*pr); self.pw=self.W-self.sw; self.ph=self.H-self.th
        self.mt=margin_top; self.mb=margin_bot; self.vf=vol_frac; self.clock=start_clock; self.iv=interval
        self.f=ImageFont.truetype(F+"Inter-Regular.ttf",int(font*pr)); self.fb=ImageFont.truetype(F+"Inter-Medium.ttf",int(font*pr))
        self.fs=ImageFont.truetype(F+"Inter-Regular.ttf",int((font-1)*pr))
        g=np.linspace(0,1,self.H)[:,None,None]; self.bg=(np.array(BG_TOP)+(np.array(BG_BOT)-np.array(BG_TOP))*g).round().astype(np.uint8)*np.ones((1,self.W,1),np.uint8)
        self.bw,self.ww=candle_width(spacing,pr); self.border=max(1,math.floor(pr))
        self.nlive=len(live.closes)+1
    def frame(self,t):
        pr=self.pr; im=self.bg.copy(); lv,_=self.live.live_candles(t)
        cs=[[to_price(o),to_price(h),to_price(l),to_price(c),v] for o,h,l,c,v in self.live.h+lv]
        for i in range(1,len(cs)): cs[i][0]=cs[i-1][3]                      # every bar opens at the prior close
        for c in cs: c[1]=max(c[1],c[0],c[3]); c[2]=min(c[2],c[0],c[3])
        base=len(cs)-1                                                       # newest bar index
        X=lambda i: self.pw/pr-(base+self.ro-i+0.5)*self.sp-1               # css x of bar centre (Lightweight Charts)
        vis=[i for i in range(len(cs)) if X(i)+self.sp/2>0]
        hi=max(cs[i][1] for i in vis); lo=min(cs[i][2] for i in vis)
        if hi==lo: hi+=TICK; lo-=TICK
        ph=self.ph/pr; top=ph*self.mt; usable=ph*(1-self.mt-self.mb)
        Y=lambda p: top+(hi-p)/(hi-lo)*usable                               # css y
        vmax=max(cs[i][4] for i in vis); vh=ph*self.vf
        for i in vis:
            o,h,l,c,v=cs[i]; up=c>=o; col=UP if up else DOWN; cx=round(X(i)*pr)
            bl=cx-self.bw//2; br=bl+self.bw-1; wl=cx-self.ww//2; wr=wl+self.ww-1
            ty=round(min(Y(o),Y(c))*pr); by=round(max(Y(o),Y(c))*pr); hy=round(Y(h)*pr); ly=round(Y(l)*pr)
            def rect(x0,y0,x1,y1,cc):
                x0=max(0,x0); x1=min(self.pw-1,x1)
                if x1>=x0 and y1>=y0: im[max(0,y0):y1+1,x0:x1+1]=cc
            rect(wl,hy,wr,ty-1,col); rect(wl,by+1,wr,ly,col)                 # wicks sit outside the body
            rect(bl,ty,br,by,col)
            if not up and by-ty+1>2*self.border and self.bw>2*self.border:  # hollow: border only, chart shows through
                b=self.border; im[ty+b:by-b+1,max(0,bl+b):min(self.pw-1,br-b)+1]=self.bg[ty+b:by-b+1,max(0,bl+b):min(self.pw-1,br-b)+1]
            vy=round((ph-v/vmax*vh)*pr); rect(bl,vy,br,self.ph-1,VUP if up else VDN)
        b=self.border; im[:self.ph,self.pw:self.pw+b]=LINE; im[self.ph:self.ph+b,:self.pw+b]=LINE
        img=Image.fromarray(im); d=ImageDraw.Draw(img)
        fmt=lambda p: f"{p:,.2f}"; pad=int(8*pr); asc=self.f.getbbox("0")[3]
        last=cs[-1][3]; yl=round(Y(last)*pr)
        nxt=min([c for c in self.live.closes if c>t+1e-9]+[self.live.closes[-1]+self.iv]); left=max(0,math.ceil(nxt-t-1e-6))
        th=int(34*pr); t0=yl-int(10*pr)
        step=nice_step((hi-lo)/usable,26); p=math.ceil((lo-(hi-lo)*self.mb/(1-self.mt-self.mb))/step)*step
        while True:
            y=Y(p)
            if y<8: break
            yy=round(y*pr)
            if y<ph-8 and not (t0-int(9*pr)<yy<t0+th+int(9*pr)):
                d.text((self.pw+b+pad,yy),fmt(p),font=self.f,fill=TXT,anchor="lm")
            p+=step
        d.rectangle([self.pw+b,t0,self.W-1,t0+th-1],fill=TAG)
        d.text((self.pw+b+pad,yl),fmt(last),font=self.fb,fill=TAGTXT,anchor="lm")
        d.text((self.pw+b+pad,yl+int(14*pr)),f"00:{left:02d}",font=self.fs,fill=TAGTXT,anchor="lm")
        # time axis: a label on every whole minute
        H0,M0,S0=self.clock; base_s=H0*3600+M0*60+S0
        for i in vis:
            s=base_s+(i-len(self.live.h))*self.iv
            if s%60==0:
                x=round(X(i)*pr)
                if int(22*pr)<x<self.pw-int(22*pr): d.text((x,self.ph+self.th//2+b),f"{s//3600:02d}:{s%3600//60:02d}",font=self.f,fill=TXT,anchor="mm")
        o,h,l,c,_=cs[-1]; x=int(8*pr); y=int(14*pr)
        for txt,col,f in (("NQ1! \u00b7 5S \u00b7 CME  ",LEG,self.fb),("O",LEG,self.f),(fmt(o)+" ",VAL,self.f),("H",LEG,self.f),(fmt(h)+" ",VAL,self.f),("L",LEG,self.f),(fmt(l)+" ",VAL,self.f),("C",LEG,self.f),(fmt(c),VAL,self.f)):
            d.text((x,y),txt,font=f,fill=col,anchor="lm"); x+=int(d.textlength(txt,font=f))
        return np.asarray(img)
def beat_live():
    keys=[(0,11.5),(0.8,13.5),(1.5,15.5),(2.0,16.0),(2.8,17.2),(3.6,16.6),(4.2,15.0),(5.0,12.2),(5.6,13.0),(6.4,9.5),(7.0,8.2),(7.8,8.9),(8.5,6.0),(9.05,5.2)]
    return L.Live([(t,p*0.72) for t,p in keys],closes=[2.0,7.0],dur=9.05)
if __name__=="__main__":
    c=TVChart(beat_live(),540,304,pr=2)
    print('body',c.bw,'wick',c.ww,'border',c.border,'px at pr=2; spacing',c.sp*2)
    Image.fromarray(c.frame(4.6)).save('tv_still.png')
    Image.fromarray(c.frame(8.9)).crop((560,40,1080,420)).resize((1040,760),Image.NEAREST).save('tv_zoom.png')
