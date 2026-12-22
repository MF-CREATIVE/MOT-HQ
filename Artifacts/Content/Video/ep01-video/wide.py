"""The monitor prop: the captured brand-styled chart re-laid to the monitor's own shape.
Only the candle area is widened (the same as a wider bar spacing in TradingView); the legend, price scale, time labels and
watermark keep their real proportions. clutter=True adds Tick's nine indicators, computed from the chart's own candles."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
F="/home/claude/fonts/inter/extras/ttf/"; S=2
CAP=cv2.imread('/home/claude/ep1v/caps/clean.png'); PX0,PX1,PY0,PYL,PY1,AY1=52,1135,40,70,830,856; SX1=1192
def wide(aspect,clutter=False):
    cap=cv2.resize(CAP,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); s=lambda v:int(v*S)
    Hh=s(AY1-PY0); Ww=int(Hh*aspect); scale_w=s(SX1-PX1); pane_w=Ww-scale_w; sx=pane_w/s(PX1-PX0)
    out=np.zeros((Hh,Ww,3),np.uint8)
    pane=cap[s(PY0):s(PY1),s(PX0):s(PX1)].copy(); bgcol=pane[:,-6:-2].mean(1,keepdims=True).astype(np.uint8)       # background, row by row
    wm=(s(6),s(752),s(44),s(786)); wmimg=pane[wm[1]:wm[3],wm[0]:wm[2]].copy(); pane[wm[1]:wm[3],wm[0]:wm[2]]=bgcol[wm[1]:wm[3]]
    leg=pane[:s(PYL-PY0),:s(740)].copy(); pane[:s(PYL-PY0)]=bgcol[:s(PYL-PY0)]
    st=cv2.resize(pane,(pane_w,pane.shape[0]),interpolation=cv2.INTER_CUBIC); out[:st.shape[0],:pane_w]=st
    lw=min(leg.shape[1],pane_w); out[:leg.shape[0],:lw]=leg[:,:lw]; out[wm[1]:wm[3],wm[0]:wm[2]]=wmimg
    out[:s(PY1-PY0),pane_w:]=cap[s(PY0):s(PY1),s(PX1):s(SX1)]
    # time axis: each label moves to its widened position, unstretched
    ax=cap[s(PY1):s(AY1),s(PX0):s(SX1)]; axbg=ax[:,2:6].mean(1,keepdims=True).astype(np.uint8); strip=np.repeat(axbg,Ww,axis=1)
    txt=(ax.astype(int)-axbg.astype(int)).max(2).max(0)>40; xs=np.where(txt[:s(PX1-PX0)])[0]
    if len(xs):
        g=[[xs[0],xs[0]]]
        for v in xs[1:]:
            if v-g[-1][1]>s(9): g.append([v,v])
            else: g[-1][1]=v
        for a,b in g:
            c=(a+b)/2*sx; w=b-a+1; x0=int(c-w/2)
            if 0<=x0 and x0+w<=pane_w: strip[:,x0:x0+w]=ax[:,a:b+1]
    out[s(PY1-PY0):,:]=strip
    if clutter: out=indicators(out,pane_w,s(PYL-PY0),s(PY1-PY0),wm)
    return out
def indicators(img,pane_w,ytop,ybot,wm):
    p=img[ytop:ybot,:pane_w].astype(np.int32); b,g,r=p[:,:,0],p[:,:,1],p[:,:,2]
    up=(b>200)&(r<110)&(g<150); dn=(r>170)&(g>170)&(b>170)
    dn[max(0,wm[1]-ytop-4):, :wm[2]+8]=False
    act=(up|dn).sum(0); xs=np.where(act>0)[0]; runs=[]; a=p0=xs[0]
    for v in xs[1:]:
        if v-p0>2: runs.append((a,p0)); a=v
        p0=v
    runs.append((a,p0)); cx=[]; cy=[]
    for a,bb in runs:
        if bb-a<3: continue
        su=up[:,a:bb+1]; sd=dn[:,a:bb+1]; isup=su.sum()>=sd.sum(); m=su if isup else sd; rows=np.where(m.sum(1)>=max(2,(bb-a+1)*0.5))[0]
        if len(rows)==0: rows=np.where(m.sum(1)>0)[0]
        cx.append((a+bb)/2); cy.append(ytop+(rows.min() if isup else rows.max()))
    cx=np.array(cx); cy=np.array(cy,float); n=len(cy)
    def ema(v,k):
        o=np.empty_like(v); o[0]=v[0]; al=2/(k+1)
        for i in range(1,len(v)): o[i]=al*v[i]+(1-al)*o[i-1]
        return o
    sma=lambda v,k:np.array([v[max(0,i-k+1):i+1].mean() for i in range(len(v))]); sd_=lambda v,k:np.array([v[max(0,i-k+1):i+1].std() for i in range(len(v))])
    im=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)).convert('RGBA'); ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    def line(yv,col,w=3): d.line(list(zip(cx,yv)),fill=col,width=w,joint='curve')
    m20=sma(cy,20); s20=sd_(cy,20)
    d.polygon(list(zip(cx,m20-2*s20))+list(zip(cx[::-1],(m20+2*s20)[::-1])),fill=(33,150,243,26))
    line(m20-2*s20,(33,150,243,255)); line(m20+2*s20,(33,150,243,255)); line(m20,(255,109,0,255))
    line(ema(cy,9),(255,235,59,255)); line(ema(cy,21),(233,30,99,255)); line(sma(cy,50),(156,39,176,255)); line(sma(cy,100),(0,230,118,255))
    line(np.cumsum(cy)/np.arange(1,n+1),(255,255,255,230)); line(m20-1.5*sd_(cy,10),(0,188,212,200),2); line(m20+1.5*sd_(cy,10),(0,188,212,200),2)
    f=ImageFont.truetype(F+'Inter-Regular.ttf',12*S); Hp=ybot
    def box(y0,y1,vals,col,label,mid,extra=None):
        d.rectangle([0,y0,pane_w,y1],fill=(2,6,16,238),outline=(40,60,110,255)); v=(vals-vals.min())/(np.ptp(vals)+1e-9); Y=lambda q:y1-6-q*(y1-y0-12)
        for q in mid: d.line([0,Y(q),pane_w,Y(q)],fill=(120,123,134,150),width=1)
        d.line(list(zip(cx,Y(v))),fill=col,width=3)
        if extra is not None: e=(extra-vals.min())/(np.ptp(vals)+1e-9); d.line(list(zip(cx,Y(e))),fill=(255,109,0,255),width=3)
        d.text((14,y0+6),label,font=f,fill=(209,212,220,255))
    dl=-np.diff(cy,prepend=cy[0]); gain=sma(np.maximum(dl,0),14); loss=sma(np.maximum(-dl,0),14); rsi=100-100/(1+gain/(loss+1e-9)); macd=-(ema(cy,12)-ema(cy,26))
    ph=int((Hp-ytop)*0.16); box(Hp-2*ph,Hp-ph,rsi,(126,87,194,255),'RSI 14 close',(0.3,0.7)); box(Hp-ph,Hp,macd,(41,98,255,255),'MACD 12 26 close 9',(0.5,),ema(macd,9))
    for i,(t,c) in enumerate([('EMA 9 close',(255,235,59)),('EMA 21 close',(233,30,99)),('SMA 50 close',(156,39,176)),('SMA 100 close',(0,230,118)),('BB 20 2',(33,150,243)),('KC 20 1.5',(0,188,212)),('VWAP Session',(255,255,255))]):
        y=ytop+6+i*19*S; d.rectangle([10,y,150*S,y+18*S],fill=(0,0,0,150)); d.text((16,y+2),t,font=f,fill=c+(255,))
    print('candles read',n); return cv2.cvtColor(np.array(Image.alpha_composite(im,ov).convert('RGB')),cv2.COLOR_RGB2BGR)
if __name__=="__main__":
    a=wide(2.05,True); b=wide(2.05,False); cv2.imwrite('wide_test.jpg',cv2.resize(np.vstack([a,b]),None,fx=0.42,fy=0.42,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,90]); print(a.shape)
