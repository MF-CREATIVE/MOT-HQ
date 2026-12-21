"""Animated chart in the Founder's TradingView look. Only the newest candle moves, tick by tick.
frame(t) -> BGR image. price path of the live candle is given as keyframes [(time, price)]."""
import numpy as np, cv2, random
W,H=1124,572
UP=(255,98,41); DOWN=(242,238,236); VUP=(170,72,24); VDN=(48,24,120)      # BGR
PL,PR,PT,PB,VB=16,960,40,400,548
def history(n=24,seed=11):
    random.seed(seed); o=100.0; cs=[]
    for i in range(n):
        c=o+random.gauss(0.22,0.95); hi=max(o,c)+abs(random.gauss(0,0.45)); lo=min(o,c)-abs(random.gauss(0,0.45))
        cs.append([o,hi,lo,c,random.uniform(0.25,0.6)]); o=c
    return cs
class Chart:
    def __init__(self, keys, closed=(), lo=None, hi=None, seed=11):
        self.h=history(seed=seed); self.keys=keys; self.closed=list(closed)   # closed: extra finished candles after history
        self.open=(self.closed[-1][3] if self.closed else self.h[-1][3])
        allp=[c[2] for c in self.h+self.closed]+[c[1] for c in self.h+self.closed]+[p for _,p in keys]
        self.lo=(min(allp)-3) if lo is None else lo; self.hi=(max(allp)+4) if hi is None else hi
        g=np.linspace(0,1,H)[:,None]; self.bg=np.dstack([(8+34*g)*np.ones((1,W)),(3+12*g)*np.ones((1,W)),(2+6*g)*np.ones((1,W))]).astype(np.uint8)
        rng=np.random.RandomState(3); self.noise=rng.randn(4000)
    def Y(self,p): return int(PB-(p-self.lo)/(self.hi-self.lo)*(PB-PT))
    def price(self,t):
        ks=self.keys
        if t<=ks[0][0]: p=ks[0][1]
        elif t>=ks[-1][0]: p=ks[-1][1]
        else:
            for (t0,p0),(t1,p1) in zip(ks,ks[1:]):
                if t0<=t<=t1:
                    u=(t-t0)/(t1-t0); u=u*u*(3-2*u); p=p0+(p1-p0)*u; break
        k=int(t*9)                       # ~9 ticks a second, like a busy tape
        return p+0.35*self.noise[k%4000]
    def frame(self,t):
        im=self.bg.copy(); cs=self.h+self.closed; n=len(cs)+1; slots=n+4; step=(PR-PL-20)/slots; bw=step*0.62
        X=lambda i: int(PL+10+step*(i+0.5))
        def dotted(y,col,x0=PL,x1=PR+12):
            for x in range(x0,x1,12): cv2.line(im,(x,y),(x+5,y),col,2)
        dotted(self.Y(self.h[6][3]),(110,150,60)); dotted(self.Y(self.h[12][1]),(60,50,150)); 
        for k,col in ((4,(120,115,110)),(10,(50,40,170))): cv2.line(im,(X(k),PT-20),(X(k),VB),col,1)
        def candle(i,o,h,l,c,v,live=False):
            x=X(i); up=c>=o; col=UP if up else DOWN; w=int(bw*(1.5 if i>=len(self.h) else 1)/2)
            cv2.line(im,(x,self.Y(h)),(x,self.Y(l)),col,3)
            y0,y1=sorted((self.Y(o),self.Y(c))); y1=max(y1,y0+3)
            if up: cv2.rectangle(im,(x-w,y0),(x+w,y1),col,-1)
            else:
                cv2.rectangle(im,(x-w,y0),(x+w,y1),(24,10,6),-1); cv2.rectangle(im,(x-w,y0),(x+w,y1),col,3)
            cv2.rectangle(im,(x-w,int(VB-v*120)),(x+w,VB),VUP if up else VDN,-1)
        for i,c in enumerate(cs): candle(i,*c)
        # the live candle: high and low are the extremes seen so far
        ts=np.arange(self.keys[0][0],max(t,self.keys[0][0])+1e-6,1/9.0); ps=[self.price(x) for x in ts]+[self.price(t)]
        o=self.open; p=ps[-1]; hi=max(max(ps),o); lo=min(min(ps),o)
        vol=min(1.0,0.55+0.45*(t-self.keys[0][0])/max(1e-6,self.keys[-1][0]-self.keys[0][0]))
        candle(len(cs),o,hi,lo,p,vol,True)
        cv2.line(im,(PR+12,PT-30),(PR+12,VB+4),(80,50,40),2); cv2.line(im,(PL,VB+4),(PR+12,VB+4),(80,50,40),2)
        f=cv2.FONT_HERSHEY_DUPLEX
        for k in range(6):
            pp=self.lo+(self.hi-self.lo)*(k+0.6)/6.2; y=self.Y(pp)
            if abs(y-self.Y(p))<24: continue
            cv2.putText(im,f"{22000+int((pp-100)*12.5)//25*25:,}.00",(PR+22,y+7),f,0.62,(175,135,120),1,cv2.LINE_AA)
        y=self.Y(p); dotted(y,(0,152,255))
        cv2.rectangle(im,(PR+14,y-15),(W-6,y+15),(0,152,255),-1); cv2.putText(im,f"{22000+(p-100)*12.5:,.2f}",(PR+20,y+8),f,0.66,(10,10,10),2,cv2.LINE_AA)
        cv2.putText(im,"NQ1! - 5 - CME",(PL+6,26),f,0.7,(230,110,70),1,cv2.LINE_AA)
        return im
if __name__=="__main__":
    c=Chart([(0,112),(2.5,131),(4.5,134),(8,118)])
    fr=[c.frame(t) for t in (0,2.5,4.5,6,8)]
    cv2.imwrite('chart_test.jpg',cv2.resize(np.hstack(fr),None,fx=0.3,fy=0.3,interpolation=cv2.INTER_AREA))
