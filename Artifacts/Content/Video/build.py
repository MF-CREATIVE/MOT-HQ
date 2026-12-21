"""Final assembly: composited scenes + coded inserts + branding, streamed frame by frame."""
import sys, cv2, numpy as np, subprocess, soundfile as sf
sys.path.insert(0,'/home/claude/short8'); sys.path.insert(0,'/home/claude/short4')
import full2
from PIL import Image, ImageDraw, ImageFont
FPS=24; W,H=720,1280; SR=44100; OUTRO=1.95; CUT=0.25
F="/home/claude/fonts/inter/extras/ttf/"; S=full2.S; D=full2.D
# --- journal page insert (Tick's line): words appear as he says them
jim=cv2.imread('/home/claude/short5/journal.png'); b,g,r=[jim[:,:,i].astype(int) for i in range(3)]
ink=((b-r)>8)&((r+g+b)/3<215); ink[:, :140]=False; ink[:, 700:]=False; ink[:300]=False; ink[1000:]=False
ink=cv2.dilate(ink.astype(np.uint8),np.ones((15,15),np.uint8))>0
blank=cv2.inpaint(jim,ink.astype(np.uint8)*255,9,cv2.INPAINT_TELEA)
col=blank[:,474:480].mean(axis=1).astype(np.uint8); fill=np.repeat(col[:,None,:],jim.shape[1],axis=1)
hz=np.zeros(jim.shape[:2],bool); hz[850:1110,505:700]=True; hz[925:1110,486:700]=True; hz[893:1110,498:700]=True
blank[hz]=fill[hz]; jim[hz]=fill[hz]
JW=[(330,520,0.12,0.85),(560,750,1.08,1.45),(790,990,1.68,2.20)]; JDUR=2.50
def journal(t):
    f=blank.copy()
    for y0,y1,t0,t1 in JW:
        u=(t-t0)/(t1-t0)
        if u>0: x=int(150+370*min(u,1)); f[y0:y1,150:x]=jim[y0:y1,150:x]
    k=t/JDUR; w=int(540-24*k); h=int(w*H/W); cx=345-w//2+15; cy=640-h//2
    return cv2.resize(f[cy:cy+h,cx:cx+w],(W,H),interpolation=cv2.INTER_CUBIC)
# --- lesson chips (Mot's line): the three items appear as he names them
def chip(n,text,accent=False):
    w,h=(360,74) if not accent else (430,74); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,w-1,h-1],16,fill=(41,98,255,238) if accent else (8,16,38,232),outline=(41,98,255,255),width=2)
    fb=ImageFont.truetype(F+"Inter-ExtraBold.ttf",38)
    if n: d.text((26,h//2),str(n),font=fb,fill=(90,150,255,255),anchor="lm"); d.text((70,h//2),text,font=fb,fill=(255,255,255,255),anchor="lm")
    else: d.text((w//2,h//2),text,font=fb,fill=(255,255,255,255),anchor="mm")
    return np.asarray(im)
CH=[(chip(1,"Entry"),6.00,0),(chip(2,"Stop"),7.12,1),(chip(3,"Target"),8.15,2),(chip(0,"No plan, no click.",True),8.87,3)]
def put(frame,rgba,x,y,a):
    h,w=rgba.shape[:2]; al=(rgba[:,:,3:4].astype(np.float32)/255)*a; roi=frame[y:y+h,x:x+w].astype(np.float32)
    frame[y:y+h,x:x+w]=(rgba[:,:,2::-1]*al+roi*(1-al)).astype(np.uint8)
def chips(frame,t):
    for rgba,t0,row in CH:
        if t>=t0:
            a=min(1,(t-t0)/0.18); put(frame,rgba,36-int((1-a)*24),820+row*88,a)
logo=cv2.cvtColor(cv2.imread('/home/claude/short3/overlay.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA); outro=cv2.imread('/home/claude/short8/outro.png')
def recolor_button(f):                       # the reversal shot predates the green button
    roi=f[560:700,430:580]; hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV); h,s,v=[hsv[:,:,i].astype(np.int32) for i in range(3)]
    skin=((h>=6)&(h<=20)&(s>50)&(s<190)&(v>140)).astype(np.uint8)      # Mot's hand hangs in front of the button
    skin=cv2.dilate(cv2.morphologyEx(skin,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((5,5),np.uint8))>0
    sel=((h<=5)|(h>=164))&(s>55)&(v>55)&(~skin)
    hsv[:,:,0][sel]=68; f[560:700,430:580]=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
def frames(path):
    cap=cv2.VideoCapture(path)
    while True:
        ok,f=cap.read()
        if not ok: break
        yield f if f.shape[:2]==(H,W) else cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4)
def main(KA,C5,KB,out):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','video_only.mp4'],stdin=subprocess.PIPE)
    i=0; last=None; total=int(round((full2.END-CUT)*FPS)); VEND=full2.END-CUT
    for src,kind in ((KA,'A'),(C5,'5'),(KB,'B')):
        for f in frames(src):
            if i>=total: break
            t=i/FPS; f=f.copy()
            if kind=='5': recolor_button(f)
            if S[6]<=t<S[7]: chips(f,t-S[6])
            if S[7]<=t<S[7]+JDUR: f=journal(t-S[7])
            fade=min(1,(VEND-t)/0.25)
            put(f,logo,0,0,1.0); f=(f*max(fade,0)).astype(np.uint8); p.stdin.write(f.tobytes()); i+=1
    for j in range(int(OUTRO*FPS)):
        a=min(1,j/(0.35*FPS)); p.stdin.write((outro*a).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print('video frames',i,'of',total)
    # audio: tightened per-shot tracks in order, Tick's first word replaced by the rebuilt name
    from patch import bursts, replace, rms
    au=[]
    for n in (1,2,3,4,5,6,7,8):
        a,_=sf.read(f'/home/claude/short8/T{n}.wav',dtype='float32'); m=int(round(D[n]*SR)); a=np.pad(a,(0,max(0,m-len(a))))[:m]
        if n==1:
            nm,_=sf.read('/home/claude/short4/name_p1.wav',dtype='float32'); b=bursts('/home/claude/short8/T1.wav',drop=25,gap=6)
            t0=max(0,b[0][0]-0.04); seg=a[int(b[0][0]*SR):int(b[0][1]*SR)]; nm=nm*min(rms(seg)/rms(nm)*1.15,3.0)
            L=min(len(nm)/SR,b[1][0]-t0-0.05); a2=replace(a,t0,t0+L,nm[:int(L*SR)]); a=a2[:m] if len(a2)>=m else np.pad(a2,(0,m-len(a2)))
        au.append(a)
    sf.write('audio.wav',np.concatenate(au)[:int(VEND*SR)],SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','video_only.mp4','-i','audio.wav','-filter_complex',f'[1:a]apad=pad_dur={OUTRO},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],check=True)
if __name__=="__main__": main(*sys.argv[1:5])
