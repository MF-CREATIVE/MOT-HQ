"""Trim each shot to its speech and shorten long pauses by playing them faster (no jump cuts).
Done before the screen is keyed and the chart is laid on, so the chart itself is never sped up."""
import sys, cv2, numpy as np, soundfile as sf, subprocess, json
sys.path.insert(0,'/home/claude/short4'); sys.path.insert(0,'/home/claude/short7')
from patch import bursts
import comp
FPS=24; SR=44100; CAP=0.36; LEAD=0.20; TAIL=0.30
def plan(wav,dur):
    b=bursts(wav,drop=25,gap=6); a=max(0,b[0][0]-LEAD); e=min(dur,b[-1][1]+TAIL)
    segs=[]; t=a                                   # (src_start, src_end, out_len)
    for i in range(len(b)-1):
        g0,g1=b[i][1],b[i+1][0]
        if g1-g0>CAP:
            segs.append((t,g0,g0-t)); segs.append((g0,g1,CAP)); t=g1
    segs.append((t,e,e-t)); return segs
def run(n,src,wav,out,crop=None,size=None):
    fr,_=comp.read(src); dur=len(fr)/FPS; segs=plan(wav,dur); au,_=sf.read(wav,dtype='float32')
    vid=[]; aud=[]; tout=0.0
    for s0,s1,L in segs:
        k=int(round((tout+L)*FPS))-int(round(tout*FPS))
        for j in range(k):
            ts=s0+(j+0.5)/max(k,1)*(s1-s0); vid.append(fr[min(len(fr)-1,int(ts*FPS))])
        m=int(round(L*SR)); seg=au[int(s0*SR):int(s1*SR)]
        if len(seg)>m+8:                              # a shortened pause: keep its two ends, crossfade the middle away
            h=m//2; x=int(0.03*SR); head=seg[:h+x].copy(); tail=seg[-(m-h):].copy()
            w=np.linspace(1,0,x,dtype=np.float32); head[-x:]*=w; tail[:x]=tail[:x]*(1-w)+head[-x:]; seg=np.concatenate([head[:-x],tail])
        seg=np.pad(seg,(0,max(0,m-len(seg))))[:m]; aud.append(seg); tout+=L
    H,W=vid[0].shape[:2]
    if crop:
        fx,fy,fw,fh=crop; x0,y0,w,h=int(W*fx),int(H*fy),int(W*fw),int(H*fh); vid=[cv2.resize(f[y0:y0+h,x0:x0+w],(W,H),interpolation=cv2.INTER_LANCZOS4) for f in vid]
    if size: vid=[cv2.resize(f,size,interpolation=cv2.INTER_LANCZOS4) for f in vid]; W,H=size
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out+'.mp4'],stdin=subprocess.PIPE)
    for f in vid: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); a=np.concatenate(aud)[:int(len(vid)/FPS*SR)]; a=np.pad(a,(0,int(len(vid)/FPS*SR)-len(a))); sf.write(out+'.wav',a,SR)
    return len(vid)/FPS
if __name__=="__main__":
    D={}
    CROP={2:(0.125,0.0,0.75,0.75),7:(0.125,0.0,0.75,0.75)}
    for n in (1,2,3,4,6,7,8): D[n]=run(n,f'L{n}.mp4',f'L{n}.wav',f'T{n}',crop=CROP.get(n))
    D[5]=run(5,'/home/claude/short7/G_B1.mp4','L5.wav','T5')
    json.dump(D,open('dur.json','w')); print(D,'A',sum(D[n] for n in (1,2,3,4)),'B',sum(D[n] for n in (6,7,8)),'total',sum(D.values()))
