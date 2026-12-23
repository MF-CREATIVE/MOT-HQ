"""Dense lip-sync retime: align the shot's own (re-voiced) audio to the approved recording syllable by syllable with DTW,
then show, at each moment of the recording, the picture that went with the matching moment of the shot's audio."""
import numpy as np, soundfile as sf, json, cv2, subprocess, sys
HOP=0.01
def feats(path):
    a,sr=sf.read(path,dtype='float32'); a=a if a.ndim==1 else a.mean(1); n=int(0.025*sr); h=int(HOP*sr); a=np.append(a[0],a[1:]-0.97*a[:-1])
    idx=np.arange(0,len(a)-n,h)[:,None]+np.arange(n)[None,:]; S=np.abs(np.fft.rfft(a[idx]*np.hanning(n),1024))**2
    f=np.linspace(0,sr/2,513); mel=lambda x:2595*np.log10(1+x/700); edges=700*(10**(np.linspace(mel(80),mel(7600),42)/2595)-1); FB=np.zeros((40,513))
    for i in range(40): l,c,r=edges[i:i+3]; FB[i]=np.clip(np.minimum((f-l)/(c-l),(r-f)/(r-c)),0,None)
    M=np.log(S@FB.T+1e-8); e=M.mean(1); from scipy.fftpack import dct
    C=dct(M,norm='ortho')[:,1:14]; C=(C-C.mean(0))/(C.std(0)+1e-6); en=(e-e.mean())/(e.std()+1e-6); return np.hstack([C,2*en[:,None]]),e
def path(src,raw):
    A,ea=feats(src); B,eb=feats(raw); D=np.sqrt(((A[:,None,:]-B[None,:,:])**2).sum(2)); n,m=D.shape; INF=1e9; C=np.full((n+1,m+1),INF); C[0,0]=0
    for i in range(1,n+1):
        c=np.minimum(np.minimum(C[i-1,:-1],C[i-1,1:]+0.6),INF)                # diag, src advances alone
        row=np.full(m+1,INF)
        for j in range(1,m+1): row[j]=D[i-1,j-1]+min(c[j-1],row[j-1]+0.6)     # ... raw advances alone
        C[i]=row
    i,j=n,m; P=[]
    while i>0 and j>0:
        P.append((i-1,j-1)); o=np.argmin([C[i-1,j-1],C[i-1,j]+0.6,C[i,j-1]+0.6]); i,j=(i-1,j-1) if o==0 else ((i-1,j) if o==1 else (i,j-1))
    P=np.array(P[::-1]); g=np.zeros(n)
    for i in range(n): g[i]=P[P[:,0]==i,1].mean()
    k=np.ones(9)/9; g=np.convolve(np.pad(g,4,mode='edge'),k,'valid'); return np.maximum.accumulate(g)*HOP+0.0125, ea, eb   # raw time for each src hop
def score(g,ea,eb):
    w=np.interp(g/HOP,np.arange(len(eb)),eb); z=lambda v:(v-v.mean())/(v.std()+1e-9); n=min(len(w),len(ea)); return float(np.mean(z(w[:n])*z(ea[:n])))
def remap(k,src,raw,inp,out):
    """inp: video whose frames follow the old phrase map S{k}.map.json; out: same frames re-ordered by the dense map."""
    g,ea,eb=path(src,raw); mp=json.load(open(f'S{k}.map.json')); S,G=np.array(mp['S']),np.array(mp['G'])
    old=np.interp(np.arange(len(ea))*HOP,S,G); so,sn=score(old,ea,eb),score(g,ea,eb)
    cap=cv2.VideoCapture(inp); fr=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        fr.append(f)
    n=len(fr); h,w=fr[0].shape[:2]; tl=len(ea)*HOP; idx=[]
    for i in range(n):
        t=(i+0.5)/24
        r=np.interp(t,np.arange(len(g))*HOP,g) if t<tl else g[-1]+(t-tl)          # raw time wanted now
        j=int(np.clip(np.interp(r,G,S)*24,0,n-1)) if r<=G[-1] else n-1              # which existing frame shows that raw time
        idx.append(j)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for j in idx: p.stdin.write(fr[j].tobytes())
    p.stdin.close(); p.wait(); d=np.abs(np.array(idx)-np.arange(n)); return round(so,3),round(sn,3),int(d.max()),round(float(d.mean()),1)
if __name__=="__main__":
    for k in sys.argv[1:]: print(k,remap(k,f'/home/claude/ep2v/v_{k}.wav',f'/home/claude/ep2v/shots/{k}.wav',f'S{k}.mp4',f'/tmp/dtw_{k}.mp4'),flush=True)

def direct(k,src,ref,inp,out,tail=0.35):
    """Mot's shots: play the clean recording, and for each moment of it show the frame that went with the matching moment
    of the shot's own audio (ref, which runs 1:1 with inp's frames). Used because the lip-sync model's audio carries music."""
    g,ea,eb=path(src,ref); cap=cv2.VideoCapture(inp); fr=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        fr.append(f)
    a,sr=sf.read(src); tl=len(a)/sr; n=int(round((tl+tail)*24)); h,w=fr[0].shape[:2]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(n):
        t=(i+0.5)/24; r=np.interp(t,np.arange(len(g))*HOP,g) if t<len(g)*HOP else g[-1]+(t-len(g)*HOP); p.stdin.write(fr[int(np.clip(r*24,0,len(fr)-1))].tobytes())
    p.stdin.close(); p.wait(); a=a if a.ndim==1 else a.mean(1); m=int(n/24*sr); sf.write(f'S{k}.wav',np.pad(a,(0,max(0,m-len(a))))[:m].astype('float32'),sr)
    return n,round(score(g,ea,eb),3)

def onset(p):
    a,sr=sf.read(p); a=a if a.ndim==1 else a.mean(1); n=int(0.01*sr); e=np.sqrt(np.array([np.mean(a[i:i+n]**2) for i in range(0,len(a)-n,n)])+1e-12); return float(np.argmax(e>0.2*e.max())*0.01)
def offset(k,src,ref,inp,out,tail=0.35):
    """One-word lines: line the word's start in the new recording up with the word's start in the shot."""
    d=onset(ref)-onset(src); cap=cv2.VideoCapture(inp); fr=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        fr.append(f)
    a,sr=sf.read(src); a=a if a.ndim==1 else a.mean(1); n=int(round((len(a)/sr+tail)*24)); h,w=fr[0].shape[:2]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fr[int(np.clip(((i+0.5)/24+d)*24,0,len(fr)-1))].tobytes())
    p.stdin.close(); p.wait(); m=int(n/24*sr); sf.write(f'S{k}.wav',np.pad(a,(0,max(0,m-len(a))))[:m].astype('float32'),sr); return n,round(d,2)
