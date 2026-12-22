import sys, cv2, numpy as np, soundfile as sf, subprocess
import screens as SC
FPS=24; W,H=1080,1920; SR=44100; OUTRO=2.6
logo=cv2.cvtColor(cv2.imread('/home/claude/final/overlay.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA); outro=cv2.imread('/home/claude/final/outro.png')
def nframes(wav,pad): a,_=sf.read(wav); return int(np.ceil((len(a)/SR+pad)*FPS))
SEQ=[('shot','A'),('shot','B'),('step',1),('step',2),('step',3),('step',4),('shot','C'),('shot','D')]
def clip_frames(k):
    cap=cv2.VideoCapture(f'C{k}.mp4')
    while True:
        ok,f=cap.read()
        if not ok: break
        yield f if f.shape[:2]==(H,W) else cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4)
def norm(a,target=0.085):
    r=np.sqrt(np.mean(a[np.abs(a)>0.01]**2)) if np.any(np.abs(a)>0.01) else 1; return a*(target/r)
def main(out,screens_only=False):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','video_only.mp4'],stdin=subprocess.PIPE)
    aud=[]; total=0
    for kind,k in SEQ:
        if kind=='shot':
            if screens_only: continue
            n=0
            for f in clip_frames(k): SC.put(f,logo,0,0); p.stdin.write(f.tobytes()); n+=1
            a,_=sf.read(f'S{k}.wav',dtype='float32')
        else:
            wav=SC.STEPS[k]['wav']; n=nframes(wav,0.12 if k<4 else 0.25); a,_=sf.read(wav,dtype='float32')
            for i in range(n):
                f=SC.frame(k,i/FPS,min(k,3)); SC.put(f,logo,0,0); p.stdin.write(f.tobytes())
        m=int(round(n/FPS*SR)); a=norm(a if a.ndim==1 else a.mean(1)); aud.append(np.pad(a,(0,max(0,m-len(a))))[:m]); total+=n; print(kind,k,n,round(total/FPS,2))
    for j in range(int(OUTRO*FPS)):
        a=min(1,j/(0.35*FPS)); p.stdin.write((outro*a).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); sf.write('audio.wav',np.concatenate(aud),SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','video_only.mp4','-i','audio.wav','-filter_complex',f'[1:a]apad=pad_dur={OUTRO},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],check=True)
if __name__=="__main__": main(sys.argv[1],len(sys.argv)>2)
