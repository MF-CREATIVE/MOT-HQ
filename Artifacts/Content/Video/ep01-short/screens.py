"""Screen steps for the episode 1 short: real TradingView captures with a moving camera, cursor, click rings and highlights.
Every picture of the app is a capture; nothing in the app is drawn. Times are seconds within each step's own voice line."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,24; CW,CH,CX,CY=1040,1000,20,330; F="/home/claude/fonts/inter/extras/ttf/"
I={k:cv2.imread(k+'.png') for k in ('base','type','vol','nov','tz','clean','layout')}; IW,IH=1211,757
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def key(track,t):
    """track: [(time,value...)] -> eased value at t"""
    if t<=track[0][0]: return np.array(track[0][1:],float)
    for a,b in zip(track,track[1:]):
        if a[0]<=t<=b[0]: u=ease((t-a[0])/(b[0]-a[0])); return np.array(a[1:],float)*(1-u)+np.array(b[1:],float)*u
    return np.array(track[-1][1:],float)
FULL=(640,400,1280)                      # camera: centre x, centre y, width of the capture shown
STEPS={
 1:dict(wav='a3.wav',
   img=[(0,'base'),(2.75,'type'),(4.05,'base'),(5.05,'vol'),(5.95,'nov')],
   cam=[(0,400,378,787),(0.9,400,378,787),(2.0,315,215,530),(4.2,315,215,530),(4.9,300,470,500),(6.3,300,470,500),(7.2,440,378,787),(9.2,440,372,750)],
   cur=[(0,490,400),(1.2,490,400),(2.5,285,17),(3.0,285,17),(3.75,360,62),(4.3,360,62),(4.95,90,491),(5.3,90,491),(5.8,187,491),(6.3,187,491),(7.0,310,320)],
   click=[2.7,4.0,5.9], hi=[(3.4,4.05,273,44,516,81)]),
 2:dict(wav='a4.wav',
   img=[(0,'nov'),(2.6,'tz'),(4.25,'clean')],
   cam=[(0,440,378,787),(0.8,440,378,787),(1.9,760,540,600),(2.6,760,540,600),(3.2,818,378,787),(4.3,818,378,787),(5.0,720,610,520),(7.2,720,615,490)],
   cur=[(0,530,400),(1.0,530,400),(2.3,830,738),(2.8,830,738),(3.7,930,444),(4.4,930,444),(5.2,880,700)],
   click=[2.55,4.2], hi=[(3.5,4.25,792,429,1008,459),(4.8,7.2,776,727,876,750)]),
 3:dict(wav='a5.wav',
   img=[(0,'clean'),(2.75,'layout')],
   cam=[(0,440,378,787),(0.9,440,378,787),(1.9,905,200,530),(5.3,905,200,530),(6.2,440,378,787),(7.9,440,372,750)],
   cur=[(0,530,400),(1.0,530,400),(2.5,976,17),(3.0,976,17),(3.7,1040,58),(5.3,1040,58),(6.0,775,310)],
   click=[2.7,3.85], hi=[(3.4,5.3,970,44,1147,73)], end_img=(5.45,'clean')),
 4:dict(wav='a6.wav', img=[(0,'clean')], cam=[(0,440,378,787),(4.8,440,370,720)], cur=[], click=[], hi=[]),
}
for s in STEPS.values():
    if 'end_img' in s: s['img'].append(s.pop('end_img'))
ARROW=np.array([(0,0),(0,17),(4,13),(7,20),(10,19),(7,12),(12,12)],float)
def card(step,t):
    s=STEPS[step]; name=[n for tt,n in s['img'] if tt<=t][-1]; src=I[name]; cx,cy,cw=key(s['cam'],t); ch=cw*CH/CW
    cx=min(max(cx,cw/2),IW-cw/2); cy=min(max(cy,ch/2),IH-ch/2) if ch<=IH else IH/2
    sc=CW/cw; M=np.float32([[sc,0,-(cx-cw/2)*sc],[0,sc,-(cy-ch/2)*sc]])
    out=cv2.warpAffine(src,M,(CW,CH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(14,10,8))
    P=lambda x,y:(int(M[0,0]*x+M[0,2]),int(M[1,1]*y+M[1,2]))
    for t0,t1,x0,y0,x1,y1 in s['hi']:
        if t0<=t<=t1:
            a=min(1,(t-t0)/0.15); p0,p1=P(x0,y0),P(x1,y1); ov=out.copy(); cv2.rectangle(ov,p0,p1,(255,150,60),max(3,int(2.2*sc)),cv2.LINE_AA); out=cv2.addWeighted(ov,a,out,1-a,0)
    for tc in s['click']:
        if 0<=t-tc<0.45:
            u=(t-tc)/0.45; x,y=key(s['cur'],tc); ov=out.copy(); cv2.circle(ov,P(x,y),int((8+34*u)*max(1,sc*0.7)),(255,190,90),max(2,int(3*sc*0.6)),cv2.LINE_AA); out=cv2.addWeighted(ov,1-u,out,u,0)
    if s['cur']:
        x,y=key(s['cur'],t); px,py=P(x,y); k=max(1.6,sc*1.15); pts=(ARROW*k+np.array([px,py])).astype(np.int32)
        cv2.fillPoly(out,[pts],(255,255,255),cv2.LINE_AA); cv2.polylines(out,[pts],True,(0,0,0),max(1,int(k*0.55)),cv2.LINE_AA)
    return out
# rounded-corner mask and frame chrome
mask=Image.new('L',(CW,CH),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,CW-1,CH-1],28,fill=255); MASK=(np.array(mask)/255.0)[:,:,None]
def background():
    g=np.linspace(0,1,H)[:,None,None]; bg=(np.array([2,1,0])*(1-g)+np.array([45,19,9])*g)*np.ones((H,W,3)); return bg.astype(np.uint8)
BG=background()
def chip(n,text,active):
    Z=1.5; fb=ImageFont.truetype(F+'Inter-SemiBold.ttf',int(30*Z)); w,h=int(330*Z),int(54*Z); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,w-1,h-1],int(12*Z),fill=(16,30,62,235) if active else (10,18,38,200),outline=(60,110,220,255) if active else (30,48,90,255),width=2)
    d.text((int(26*Z),h//2),str(n),font=fb,fill=(90,150,255,255),anchor="lm"); d.text((int(70*Z),h//2),text,font=fb,fill=(255,255,255,255) if active else (150,160,185,255),anchor="lm"); return np.array(im)
CHIPS={(n,a):chip(n,t,a) for n,t in ((1,'Candles'),(2,'New York time'),(3,'Save layout')) for a in (0,1)}
def put(frame,rgba,x,y,a=1.0):
    h,w=rgba.shape[:2]; al=rgba[:,:,3:4]/255.0*a; frame[y:y+h,x:x+w]=(frame[y:y+h,x:x+w]*(1-al)+rgba[:,:,2::-1]*al).astype(np.uint8)
def frame(step,t,done):
    """done: number of steps already introduced (chips shown); the current one is lit."""
    f=BG.copy(); c=card(step,t); roi=f[CY:CY+CH,CX:CX+CW]; f[CY:CY+CH,CX:CX+CW]=(c*MASK+roi*(1-MASK)).astype(np.uint8)
    cv2.rectangle(f,(CX,CY),(CX+CW,CY+CH),(0,0,0),0)
    for n in (1,2,3):
        if n<=done:
            a=min(1,(t-0.05)/0.25) if (n==done and step==n) else 1.0; ch=CHIPS[(n,1 if n==step else 0)]; put(f,ch,(W-ch.shape[1])//2,1400+(n-1)*100,max(0,a))
    return f
if __name__=="__main__":
    import soundfile as sf
    tiles=[]
    for st,ts in ((1,(0.5,2.9,3.7,5.4,6.1,8.5)),(2,(0.5,2.4,3.0,3.9,4.6,6.5)),(3,(0.5,2.4,3.0,4.5,5.0,7.0)),(4,(0.5,4.0))):
        for t in ts: tiles.append(cv2.resize(frame(st,t,min(st,3)),(270,480)))
    while len(tiles)%10: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite('screens_test.jpg',np.vstack([np.hstack(tiles[i:i+10]) for i in range(0,len(tiles),10)]),[cv2.IMWRITE_JPEG_QUALITY,88])
