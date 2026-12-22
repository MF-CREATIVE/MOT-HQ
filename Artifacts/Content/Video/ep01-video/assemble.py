import sys, cv2, numpy as np, soundfile as sf, subprocess, json
sys.path.insert(0,'/home/claude/ep1v')
from lib import *
import scenes, n10, script
OUTRO=2.8
LOGO_BGRA=cv2.cvtColor(np.array(LOGO),cv2.COLOR_RGBA2BGRA)
def put_logo(f):
    h,w=LOGO_BGRA.shape[:2]; x,y=W-w-90,60; al=LOGO_BGRA[:,:,3:4]/255.0; f[y:y+h,x:x+w]=(f[y:y+h,x:x+w]*(1-al)+LOGO_BGRA[:,:,:3]*al).astype(np.uint8)
def norm(a,target=0.085):
    m=np.abs(a)>0.01; r=np.sqrt(np.mean(a[m]**2)) if m.any() else 1; return a*(target/r)
def shot(k):
    cap=cv2.VideoCapture(f'/home/claude/ep1v/cam/C{k}.mp4')
    while True:
        ok,f=cap.read()
        if not ok: break
        if f.shape[:2]!=(H,W): f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4)
        put_logo(f); yield f
def outro():
    px=LOGO.convert('RGB').getpixel((2,2)); im=Image.new('RGB',(W,H),px); big=LOGO.resize((int(LOGO.width*2.6),int(LOGO.height*2.6)),Image.LANCZOS); im.paste(big,((W-big.width)//2,(H-big.height)//2-30),big)
    d=ImageDraw.Draw(im); d.text((W//2,H//2+110),"Mind over ticks.",font=font(44),fill=MUTE,anchor='mm'); return cv2.cvtColor(np.array(im.convert('RGB')),cv2.COLOR_RGB2BGR)
def main(out,only=None):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','video_only.mp4'],stdin=subprocess.PIPE)
    aud=[]; total=0; marks=[]
    for i,(k,spk,kind,txt) in enumerate(script.S):
        if only and k not in only: continue
        if k[0]=='N':
            sc=n10.N10() if k=='N10' else scenes.scene(k); n=0
            for f in sc.frames(): p.stdin.write(f.tobytes()); n+=1
            a,_=sf.read(f'/home/claude/ep1v/a{i}.wav',dtype='float32')
        else:
            n=0
            for f in shot(k): p.stdin.write(f.tobytes()); n+=1
            a,_=sf.read(f'/home/claude/ep1v/cam/S{k}.wav',dtype='float32')
        m=int(round(n/FPS*SR)); a=norm(a if a.ndim==1 else a.mean(1)); aud.append(np.pad(a,(0,max(0,m-len(a))))[:m]); marks.append((k,round(total/FPS,2))); total+=n; print(k,n,round(total/FPS,2),flush=True)
    o=outro()
    for j in range(int(OUTRO*FPS)): p.stdin.write(cv2.convertScaleAbs(o,alpha=min(1,j/(0.35*FPS))).tobytes())
    p.stdin.close(); p.wait(); sf.write('audio.wav',np.concatenate(aud),SR); json.dump(marks,open('marks.json','w'))
    subprocess.run(['ffmpeg','-v','error','-y','-i','video_only.mp4','-i','audio.wav','-filter_complex',f'[1:a]apad=pad_dur={OUTRO},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],check=True)
if __name__=="__main__": main(sys.argv[1],sys.argv[2].split(',') if len(sys.argv)>2 else None)
