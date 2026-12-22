"""Chart setup on NQ1!: real TradingView captures with a moving camera, cursor, click rings and highlights. Nothing in the app is drawn."""
import cv2, numpy as np, sys
sys.path.insert(0,'/home/claude/ep1v')
from lib import *
import script
I={k:cv2.imread(f'/home/claude/ep1v/caps/{k}.png') for k in ('clean','sym','type','vol','tz','layout')}; IW,IH=1235,890
CX,CY,CW,CH=120,210,1124,810
WAV='/home/claude/ep1v/a15.wav'; TXT=[t for k,_,_,t in script.S if k=='N10'][0]
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def key(track,t):
    if t<=track[0][0]: return np.array(track[0][1:],float)
    for a,b in zip(track,track[1:]):
        if a[0]<=t<=b[0]: u=ease((t-a[0])/(b[0]-a[0])); return np.array(a[1:],float)*(1-u)+np.array(b[1:],float)*u
    return np.array(track[-1][1:],float)
FULL=(617.5,445,1235)
IMG=[(0,'clean'),(2.75,'sym'),(6.05,'clean'),(10.45,'type'),(12.6,'clean'),(13.0,'vol'),(15.45,'clean'),(18.0,'tz'),(19.75,'clean'),(21.5,'layout'),(24.55,'clean')]
CAM=[(0,*FULL),(1.4,*FULL),(2.4,330,225,620),(3.0,330,225,620),(3.7,530,255,940),(6.0,530,255,940),(6.9,*FULL),(9.0,*FULL),(10.0,700,230,620),(12.6,700,230,620),(13.4,330,570,640),(15.5,330,570,640),(16.4,*FULL),(16.6,*FULL),(17.6,885,638,700),(19.8,885,638,700),(20.7,1000,170,470),(24.5,1000,170,470),(25.4,*FULL),(40,*FULL)]
CUR=[(0,640,430),(1.5,640,430),(2.5,95,17),(3.0,95,17),(4.2,560,316),(6.1,560,316),(7.0,640,420),(9.1,640,420),(10.2,604,17),(10.6,604,17),(11.5,700,96),(12.7,700,96),(13.6,67,580),(14.3,67,580),(15.0,142,580),(15.6,142,580),(16.6,700,500),(17.7,1042,872),(18.1,1042,872),(19.0,1090,427),(19.9,1090,427),(21.2,1087,17),(21.6,1087,17),(22.4,1110,56),(23.4,1110,56),(23.9,1125,172),(24.6,1125,172),(25.4,700,430)]
CLICK=[2.7,6.0,10.4,12.55,15.4,17.95,19.7,21.45]
HI=[(3.3,6.0,247,292,988,343),(11.4,12.55,593,79,826,114),(14.4,15.4,128,567,157,593),(18.6,19.7,990,413,1200,441),(22.0,23.45,1070,44,1228,70),(23.5,24.5,1070,160,1228,185)]
ARROW=np.array([(0,0),(0,17),(4,13),(7,20),(10,19),(7,12),(12,12)],float)
def card(t):
    src=I[[n for tt,n in IMG if tt<=t][-1]]; cx,cy,cw=key(CAM,t); ch=cw*CH/CW
    if ch>IH: cw=IH*CW/CH; ch=IH
    cx=min(max(cx,cw/2),IW-cw/2); cy=min(max(cy,ch/2),IH-ch/2)
    sc=CW/cw; M=np.float32([[sc,0,-(cx-cw/2)*sc],[0,sc,-(cy-ch/2)*sc]])
    out=cv2.warpAffine(src,M,(CW,CH),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_CUBIC)
    P=lambda x,y:(int(M[0,0]*x+M[0,2]),int(M[1,1]*y+M[1,2]))
    for t0,t1,x0,y0,x1,y1 in HI:
        if t0<=t<=t1:
            a=min(1,(t-t0)/0.15); ov=out.copy(); cv2.rectangle(ov,P(x0,y0),P(x1,y1),(0,152,255),max(3,int(2.2*sc)),cv2.LINE_AA); out=cv2.addWeighted(ov,a,out,1-a,0)
    for tc in CLICK:
        if 0<=t-tc<0.45:
            u=(t-tc)/0.45; x,y=key(CUR,tc); ov=out.copy(); cv2.circle(ov,P(x,y),int((8+34*u)*max(1,sc*0.7)),(255,190,90),max(2,int(3*sc*0.6)),cv2.LINE_AA); out=cv2.addWeighted(ov,1-u,out,u,0)
    x,y=key(CUR,t); px,py=P(x,y); k=max(1.5,sc*1.1); pts=(ARROW*k+np.array([px,py])).astype(np.int32)
    cv2.fillPoly(out,[pts],(255,255,255),cv2.LINE_AA); cv2.polylines(out,[pts],True,(0,0,0),max(1,int(k*0.55)),cv2.LINE_AA)
    return out
_m=Image.new('L',(CW,CH),0); ImageDraw.Draw(_m).rounded_rectangle([0,0,CW-1,CH-1],20,fill=255); MASK=cv2.merge([np.array(_m)]*3)
STEPS=[(1.5,"Symbol: NQ1!"),(9.0,"Chart type: Candles"),(12.9,"Remove indicators"),(16.5,"Time zone: New York"),(20.0,"Save the layout")]
LINES=[(27.8,"Your market and hours"),(29.1,"Your stop for the day"),(30.2,"What you record after each session")]
_side={}
def side(t):
    """Everything outside the capture card; cached per state."""
    cur=sum(1 for s,_ in STEPS if s<=t); nl=sum(1 for s,_ in LINES if s<=t); w3=t>=26.1; k=(cur,nl,w3,t>=24.6)
    if k not in _side:
        im,d=base("Set up the chart",kicker="On the chart"); x=1300
        for i,(s,txt) in enumerate(STEPS[:cur]):
            y=230+i*86; act=(i==cur-1 and not k[3]); panel(d,[x,y,1800,y+70],outline=BLUE if act else LINE,width=3 if act else 2,r=16)
            d.text((x+24,y+35),str(i+1),font=font(30,'SemiBold'),fill=BLUE,anchor='lm'); d.text((x+66,y+35),txt,font=font(30,'SemiBold' if act else 'Regular'),fill=WHITE if act else MUTE,anchor='lm')
        if k[3] and not w3: d.text((x,690),"That's your chart for the year.",font=font(32,'SemiBold'),fill=ORANGE)
        if w3:
            d.text((x,680),"NOW WRITE YOUR THREE LINES",font=font(22,'SemiBold'),fill=BLUE)
            for i,(s,txt) in enumerate(LINES[:nl]): d.text((x,726+i*86),str(i+1),font=font(30,'SemiBold'),fill=ORANGE); para(d,(x+42,726+i*86),txt,30,WHITE,maxw=450,lh=1.2)
        ImageDraw.Draw(im).rounded_rectangle([CX-2,CY-2,CX+CW+1,CY+CH+1],20,outline=LINE,width=2)
        _side[k]=cv2.cvtColor(np.array(im.convert('RGB')),cv2.COLOR_RGB2BGR)
    return _side[k]
def frame(t):
    f=side(t).copy(); c=card(t); roi=f[CY:CY+CH,CX:CX+CW]; f[CY:CY+CH,CX:CX+CW]=np.where(MASK>127,c,roi); return f
class N10:
    def __init__(s): a,_=sf.read(WAV); s.wav=WAV; s.n=int(np.ceil((len(a)/SR+0.45)*FPS))
    def frames(s):
        for i in range(s.n): yield frame(i/FPS)
if __name__=="__main__":
    ts=(0.5,3.5,5.5,8,10.5,12,14,15.2,17,19,21.6,22.8,24,25.6,28.5,31.5); tiles=[cv2.resize(frame(t),(640,360)) for t in ts]
    cv2.imwrite('n10.jpg',np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,16,4)]),[1,88])
