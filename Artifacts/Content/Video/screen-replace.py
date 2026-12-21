"""Screen replacement: lay a coded chart onto a flat green monitor in rendered footage.
Per shot, the screen shape is the union of green seen in that shot; the chart is fitted column by column
to that shape (so it follows a curved screen); per frame, only pixels that are green right now take the chart,
so characters in front stay in front."""
import cv2, numpy as np, subprocess, sys
KEY="green"
def green(f):
    """Mask of the key colour (name kept for history): pure green, or magenta when KEY == 'magenta'."""
    b,g,r=[f[:,:,i].astype(np.int16) for i in range(3)]
    if KEY=="magenta": return ((r>110)&(b>110)&(g*1.6+12<np.minimum(r,b))).astype(np.uint8)
    return ((g>80)&(g>r*1.45+10)&(g>b*1.45+10)).astype(np.uint8)
def despill(g,spill):
    if KEY=="magenta":
        # Fringe pixels are a mix of key colour and whatever stands in front. Anything in the band whose red and blue
        # sit above green the way magenta's do is pulled back to neutral; skin (green close to red) is left alone.
        b,gg,r=[g[:,:,i].astype(np.int16) for i in range(3)]
        sel=spill&(r>gg+14)&(gg<0.62*r)&(b>0.30*r)
        lim=gg+6
        g[:,:,2][sel]=np.clip(np.minimum(r,lim),0,255)[sel].astype(np.uint8)
        g[:,:,0][sel]=np.clip(np.minimum(b,lim+10),0,255)[sel].astype(np.uint8)
    else:
        gg=g[:,:,1]; lim=np.maximum(g[:,:,0],g[:,:,2]); sel=spill&(gg>lim); gg[sel]=lim[sel]
def read(path):
    cap=cv2.VideoCapture(path); fr=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        fr.append(f)
    return fr, cap.get(cv2.CAP_PROP_FPS)
def shots(fr,thr=28):
    cuts=[0]
    for i in range(1,len(fr)):
        a=cv2.resize(fr[i-1],(64,114)).astype(np.int16); b=cv2.resize(fr[i],(64,114)).astype(np.int16)
        if np.abs(a-b).mean()>thr: cuts.append(i)
    return list(zip(cuts,cuts[1:]+[len(fr)]))
def composite(src,make_chart,out,fps=24,chart_t0=0.0,ref_h=278,log=print,cuts=None,aspect=None):
    """make_chart(css_w, css_h, pr) -> object with .frame(t) returning an RGB image of about (css_w*pr, css_h*pr)."""
    fr,_=read(src); H,W=fr[0].shape[:2]; nout=0
    pipe=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    sh=shots(fr) if not cuts else list(zip([0]+list(np.cumsum(cuts)[:-1]),list(np.cumsum(cuts))))
    for a,b in sh:
        a,b=int(a),int(b)
        ms=[green(f) for f in fr[a:b]]; U=np.zeros((H,W),np.uint8)
        for m in ms: U|=m
        U=cv2.morphologyEx(U,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
        n,lab,st,_=cv2.connectedComponentsWithStats(U)
        if n<2 or st[1:,cv2.CC_STAT_AREA].max()<0.01*H*W:
            for f in fr[a:b]: pipe.stdin.write(f.tobytes()); nout+=1
            log('shot',a,b,'no screen'); continue
        k=1+int(np.argmax(st[1:,cv2.CC_STAT_AREA])); ky0=int(st[k,cv2.CC_STAT_TOP]); ky1=ky0+int(st[k,cv2.CC_STAT_HEIGHT])
        # The monitor is every piece of key colour level with the biggest piece: a character standing in front
        # splits the screen into pieces, and the chart has to span all of them, as it would behind a real person.
        keepc=[i for i in range(1,n) if st[i,cv2.CC_STAT_AREA]>=0.0004*H*W and st[i,cv2.CC_STAT_TOP]<ky1 and st[i,cv2.CC_STAT_TOP]+st[i,cv2.CC_STAT_HEIGHT]>ky0]
        U=np.isin(lab,keepc).astype(np.uint8)
        xs=np.where(U.any(axis=0))[0]; ys_=np.where(U.any(axis=1))[0]; x0=int(xs.min()); w=int(xs.max())-x0+1; y0=int(ys_.min()); h=int(ys_.max())-y0+1
        if aspect and h<0.9*H and w<aspect*h*0.93 and x0+int(aspect*h)<=W+40:      # right side hidden all shot: the monitor still goes on behind
            w=min(W-x0,int(aspect*h))
        cols=np.arange(x0,x0+w); valid=np.array([U[:,x].any() for x in cols]); top=np.array([np.argmax(U[:,x]) for x in cols],float); bot=np.array([H-1-np.argmax(U[::-1,x]) for x in cols],float)
        top[~valid]=np.nan; bot[~valid]=np.nan
        cut_top=np.nanmin(top)<=2; cut_bot=np.nanmax(bot)>=H-3
        # A screen edge is a gentle curve. Characters standing in front bite into it, always inward,
        # so fit one-sidedly: keep only the columns that reach the true edge.
        for arr,sign,cut in ((top,-1,cut_top),(bot,1,cut_bot)):
            if cut: arr[:]=(0 if sign<0 else H-1); continue
            keep=valid.copy()
            for _ in range(8):
                p=np.polyfit(cols[keep],arr[keep],2); res_=np.where(valid,(arr-np.polyval(p,cols))*sign,-99)
                keep=res_>-1.5
                if keep.sum()<max(12,len(cols)//8): break
            fit=np.polyval(p,cols)
            if abs(fit[-1]-fit[0])>0.10*len(cols) or np.ptp(fit)>0.12*len(cols):   # not a screen edge, just whoever stands in front
                fit[:]=np.nanmin(arr) if sign<0 else np.nanmax(arr)
            arr[:]=np.clip(fit,0,H-1)
        vis_h=float(np.median(bot-top))+1
        full_h=vis_h*(1.0 if not (cut_top or cut_bot) else 1.35)       # part of the screen is out of frame: it is bigger than what we see
        base=H/1280.0                                             # 1.0 at 720p, 1.5 at 1080p: same chart layout, drawn with more pixels
        mag=max(1.0,full_h/(ref_h*base))*base; mag=min(mag,max(base,w/230.0))
        # Where can the newest candle sit so nobody stands in front of it? Find the right-most stretch of
        # screen columns that stay clear for the whole shot.
        hgt=np.maximum(bot-top+1,1); vis=np.zeros(len(cols))
        for m in ms: vis+=np.array([m[int(top[i]):int(bot[i])+1,x].sum() for i,x in enumerate(cols)])/hgt
        clear=(vis/len(ms))>0.80; live_x=None; best=(0,0); i=0
        while i<len(cols):
            if clear[i]:
                j=i
                while j<len(cols) and clear[j]: j+=1
                if j-i>best[1]-best[0]: best=(i,j)
                i=j
            else: i+=1
        if best[1]-best[0]>int(54*mag) and best[1]<len(cols)-int(70*mag): live_x=(best[1]-int(10*mag))/mag      # else the chart's own right margin already clears everyone
        ch=make_chart(w/mag,vis_h/mag,mag,live_x); log('shot',a,b,'screen',w,int(vis_h),'mag',round(mag,2),'cut',cut_top,cut_bot,'live_x',None if live_x is None else round(live_x))
        probe=ch.frame(0); ch_h,ch_w=probe.shape[:2]
        mapx=np.zeros((H,W),np.float32); mapy=np.zeros((H,W),np.float32); ys=np.arange(H)[:,None]
        mapx[:,x0:x0+w]=((cols-x0+0.5)/w*ch_w-0.5)[None,:]
        mapy[:,x0:x0+w]=((ys-top[None,:]+0.5)/(bot-top+1)[None,:]*ch_h-0.5)
        inside=np.zeros((H,W),np.uint8); inside[:,x0:x0+w]=((ys>=np.floor(top)[None,:]-3)&(ys<=np.ceil(bot)[None,:]+3)).astype(np.uint8)
        for j,f in enumerate(fr[a:b]):
            cf=cv2.cvtColor(ch.frame(max(0,chart_t0+(a+j)/fps)),cv2.COLOR_RGB2BGR)
            warped=cv2.remap(cf,mapx,mapy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            m=cv2.dilate(ms[j],np.ones((3,3),np.uint8)); stray=(m>0)&(inside==0); m=m&inside
            al=cv2.GaussianBlur(m.astype(np.float32),(0,0),0.8)[:,:,None]
            g=f.copy(); spill=cv2.dilate(m,np.ones((15,15),np.uint8))>0          # take green fringe off whatever stands in front
            despill(g,spill)
            g[stray]=(22,12,8)                                           # any green outside the screen becomes dark bezel
            pipe.stdin.write((warped*al+g*(1-al)).astype(np.uint8).tobytes()); nout+=1
    pipe.stdin.close(); pipe.wait(); return nout
