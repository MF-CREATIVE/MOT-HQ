"""Retime a shot so the picture follows the approved recording, instead of slowing the recording to follow the picture.
The video model speaks slower than the recording and adds pauses. Each phrase of the picture is played at the speed
that makes it land on the same phrase of the recording, so the voice is the recording itself, untouched."""
import sys, numpy as np, soundfile as sf, subprocess, cv2
sys.path.insert(0,'/home/claude/short7'); sys.path.insert(0,'/home/claude/short4'); sys.path.insert(0,'/home/claude/short10')
import comp, align
from patch import bursts
FPS=24; SR=44100
def anchors(src_wav,guide_wav,gap=36):
    a,a0,st=align.env(src_wav); b,b0,_=align.env(guide_wav); path=align.dtw(a,b); ia=np.array([p[0] for p in path]); ib=np.array([p[1] for p in path])
    s2g=lambda t: b0+st*float(np.median(ib[ia==min(len(a)-1,max(0,int(round((t-a0)/st))))]))
    pts=[(0.0,0.0)]
    for p0,p1 in bursts(src_wav,drop=25,gap=gap):
        for t in (p0,p1):
            g=s2g(t)
            if t>pts[-1][0]+0.02 and g>pts[-1][1]+0.02: pts.append((t,g))
    return pts
def warp(video,src_wav,guide_wav,out,tail=0.30,lead=0.0):
    fr,_=comp.read(video); x,_=sf.read(src_wav,dtype='float32'); pts=anchors(src_wav,guide_wav)
    end_s=bursts(src_wav,drop=25,gap=8)[-1][1]+tail; gdur=len(fr)/FPS
    pts.append((end_s,min(gdur,pts[-1][1]+tail*1.3)))
    S=np.array([p[0] for p in pts]); G=np.array([p[1] for p in pts]); n=int(round(end_s*FPS)); H,W=fr[0].shape[:2]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out+'.mp4'],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fr[min(len(fr)-1,int(np.interp((i+0.5)/FPS,S,G)*FPS))].tobytes())
    p.stdin.close(); p.wait(); a=x[:int(n/FPS*SR)]; a=np.pad(a,(0,int(n/FPS*SR)-len(a))); sf.write(out+'.wav',a,SR)
    sp=np.diff(G)/np.diff(S); return n/FPS,[(round(s,2),round(g,2)) for s,g in pts],[round(v,2) for v in sp]
if __name__=="__main__":
    d,pts,sp=warp(*sys.argv[1:5]); print('duration',d); print('anchors',pts); print('picture speed per span',sp)
