"""Animated chart in the Founder's TradingView look, v2: a full session of realistic price action,
and a live edge that prints real candles. On a 5-second chart a bar closes every 5 seconds of real
time, so nothing is sped up: the newest candle moves tick by tick, closes, and the next opens at that close."""
import numpy as np, cv2
W,H=1124,572
UP=(255,98,41); DOWN=(242,238,236); VUP=(170,72,24); VDN=(48,24,120)      # BGR
PL,PR,PT,PB,VB=14,968,38,410,550
def history(seed=7):
    r=np.random.RandomState(seed)
    regimes=[(16,0.05,0.85),(7,-0.80,0.90),(4,0.15,1.3),(13,0.04,0.50),(12,0.48,0.62),(5,-0.34,0.58),(9,0.02,0.34),(6,0.70,0.70)]
    o=100.0; cs=[]
    for n,drift,vol in regimes:
        for _ in range(n):
            body=drift+r.randn()*vol
            if r.rand()<0.12: body*=0.12                       # dojis
            c=o+body; uw=r.exponential(vol*0.55); lw=r.exponential(vol*0.55)
            if r.rand()<0.07: uw*=3.0                           # the odd long rejection wick
            if r.rand()<0.07: lw*=3.0
            hi=max(o,c)+uw; lo=min(o,c)-lw
            v=min(0.85,0.10+0.16*(hi-lo)+abs(r.randn())*0.07)
            cs.append([o,hi,lo,c,v]); o=c
    return cs
class Live:
    def __init__(self, keys, closes, dur, first_start=-3.0, seed=5, hist_seed=7):
        """keys: [(t, price offset from the live candle's open)]. closes: times at which a bar closes."""
        self.h=history(hist_seed); self.O=self.h[-1][3]; self.dur=dur; self.closes=list(closes); self.t0=first_start
        self.dt=1/12.0; n=int(dur/self.dt)+3; r=np.random.RandomState(seed)
        ks=[(t,self.O+p) for t,p in keys]; ts=np.arange(n)*self.dt; base=np.interp(ts,[k[0] for k in ks],[k[1] for k in ks])
        noise=np.zeros(n)
        for i in range(1,n): noise[i]=0.72*noise[i-1]+r.randn()*0.42      # jittery tape around the path
        self.p=np.round((base+noise)*4)/4                                   # prices move in ticks
        allp=[c[1] for c in self.h]+[c[2] for c in self.h]+list(self.p)
        self.lo=min(allp)-2.0; self.hi=max(allp)+2.5
        g=np.linspace(0,1,H)[:,None]; self.bg=np.dstack([(8+34*g)*np.ones((1,W)),(3+12*g)*np.ones((1,W)),(2+6*g)*np.ones((1,W))]).astype(np.uint8)
    def Y(self,p): return int(round(PB-(p-self.lo)/(self.hi-self.lo)*(PB-PT)))
    def live_candles(self,t):
        k=min(int(t/self.dt),len(self.p)-1); bounds=[0.0]+[c for c in self.closes if c<=t]+[None]; out=[]; o=self.O
        for a,b in zip(bounds,bounds[1:]):
            i0=int(a/self.dt); i1=k if b is None else int(b/self.dt)
            seg=self.p[i0:i1+1]; c=seg[-1]; hi=max(seg.max(),o); lo=min(seg.min(),o)
            if a==0.0: lo=min(lo,self.O-0.75)                              # it dipped a touch before the scene began
            start=self.t0 if a==0.0 else a
            end=(b if b is not None else t); vol=min(1.6,0.12+0.055*(end-start)+0.11*(hi-lo))
            out.append([o,hi,lo,c,vol]); o=c
        return out, self.p[k]
    def frame(self,t):
        im=self.bg.copy(); live,p=self.live_candles(t); cs=self.h+live
        slots=len(self.h)+len(self.closes)+1+4; step=(PR-PL-16)/slots; w=max(2,int(step*0.34))
        X=lambda i: int(PL+8+step*(i+0.5))
        def dotted(y,col,x1=PR+10):
            for x in range(PL,x1,12): cv2.line(im,(x,y),(x+5,y),col,2)
        hh=max(c[1] for c in self.h[:60]); ll=min(c[2] for c in self.h[16:40])
        dotted(self.Y(hh),(60,50,150)); dotted(self.Y(ll),(110,150,60)); 
        zy=self.Y(ll); ov=im.copy(); cv2.rectangle(ov,(PL,zy-7),(PR+10,zy+7),(110,150,40),-1); cv2.addWeighted(ov,0.16,im,0.84,0,im)
        for k,col in ((16,(120,115,110)),(40,(50,40,170))): cv2.line(im,(X(k),PT-18),(X(k),VB),col,1)
        for i,(o,h,l,c,v) in enumerate(cs):
            x=X(i); up=c>=o; col=UP if up else DOWN
            cv2.line(im,(x,self.Y(h)),(x,self.Y(l)),col,2)
            y0,y1=sorted((self.Y(o),self.Y(c))); y1=max(y1,y0+2)
            if up: cv2.rectangle(im,(x-w,y0),(x+w,y1),col,-1)
            else:
                cv2.rectangle(im,(x-w,y0),(x+w,y1),(22,9,5),-1); cv2.rectangle(im,(x-w,y0),(x+w,y1),col,2)
            cv2.rectangle(im,(x-w,int(VB-v*118)),(x+w,VB),VUP if up else VDN,-1)
        cv2.line(im,(PR+10,PT-28),(PR+10,VB+4),(80,50,40),2); cv2.line(im,(PL,VB+4),(PR+10,VB+4),(80,50,40),2)
        f=cv2.FONT_HERSHEY_DUPLEX; price=lambda q: round((22000+(q-100)*12.5)*4)/4
        y=self.Y(p)
        P0=int(np.ceil(price(self.lo+0.6)/50)*50)
        for pv in range(P0,int(price(self.hi)),50):
            yy=self.Y(100+(pv-22000)/12.5)
            if abs(yy-y-7)<34 or yy<PT-10: continue
            cv2.putText(im,f"{pv:,.2f}",(PR+20,yy+7),f,0.60,(175,135,120),1,cv2.LINE_AA)
        dotted(y,(0,152,255))
        nxt=min([c for c in self.closes if c>t]+[self.closes[-1]+5.0 if self.closes else 5.0]); left=max(0,int(np.ceil(nxt-t)))
        cv2.rectangle(im,(PR+12,y-16),(W-6,y+30),(0,152,255),-1)
        cv2.putText(im,f"{price(p):,.2f}",(PR+18,y+5),f,0.64,(10,10,10),2,cv2.LINE_AA)
        cv2.putText(im,f"00:{left:02d}",(PR+18,y+25),f,0.52,(10,10,10),1,cv2.LINE_AA)       # bar-close countdown
        cv2.putText(im,"NQ1! - 5S - CME",(PL+6,24),f,0.66,(230,110,70),1,cv2.LINE_AA)
        return im
