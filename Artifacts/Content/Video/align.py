"""Put the approved voice recording back under the picture.
The video model re-voices the line (it can drift in pitch, tone and words). Its mouth timing is good, so we keep its
timing and lay the original recording over it: each phrase of the recording is placed where the model spoke that phrase
and gently time-stretched to the same length. The model's own audio is used only as a timing guide."""
import sys, subprocess, numpy as np, soundfile as sf, parselmouth
sys.path.insert(0,'/home/claude/short4'); from patch import bursts
SR=44100
def env(path,step=0.01):
    s=parselmouth.Sound(path); it=s.to_intensity(time_step=step); v=it.values[0]; v=np.clip(v-(v.max()-35),0,None); return v/ (v.max()+1e-9), it.xs()[0], step
def dtw(a,b):
    n,m=len(a),len(b); D=np.full((n+1,m+1),np.inf); D[0,0]=0
    for i in range(1,n+1):
        c=np.abs(a[i-1]-b); lo=max(1,int(i*m/n)-int(0.35*m)); hi=min(m,int(i*m/n)+int(0.35*m))
        for j in range(lo,hi+1): D[i,j]=c[j-1]+min(D[i-1,j],D[i,j-1],D[i-1,j-1])
    i,j=n,m; path=[]
    while i>0 and j>0:
        path.append((i-1,j-1)); k=np.argmin((D[i-1,j-1],D[i-1,j],D[i,j-1])); i,j=(i-1,j-1) if k==0 else ((i-1,j) if k==1 else (i,j-1))
    return path[::-1]
def stretch(x,ratio):                       # ratio = out_len / in_len, pitch preserved
    sf.write('/tmp/s_in.wav',x,SR); t=1/ratio; t=min(max(t,0.5),2.0)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/s_in.wav','-af',f'atempo={t:.5f}','/tmp/s_out.wav'],check=True); y,_=sf.read('/tmp/s_out.wav',dtype='float32'); return y
def align(src_wav,guide_wav,out_wav,gap=8):
    a,a0,st=env(src_wav); b,b0,_=env(guide_wav); path=dtw(a,b); ia=np.array([p[0] for p in path]); ib=np.array([p[1] for p in path])
    s2g=lambda t: b0+st*float(np.median(ib[ia==min(len(a)-1,max(0,int(round((t-a0)/st))))]))
    x,_=sf.read(src_wav,dtype='float32'); g,_=sf.read(guide_wav,dtype='float32'); out=np.zeros(len(g),np.float32); rep=[]
    for p0,p1 in bursts(src_wav,drop=25,gap=gap):
        p0=max(0,p0-0.03); p1=p1+0.05; t0=s2g(p0); t1=s2g(p1); L=max(0.08,t1-t0); r=L/(p1-p0); r=min(max(r,0.80),1.25)
        seg=stretch(x[int(p0*SR):int(p1*SR)],r); n=int(0.012*SR); seg[:n]*=np.linspace(0,1,n); seg[-n:]*=np.linspace(1,0,n)
        i=int(t0*SR); seg=seg[:max(0,len(out)-i)]; out[i:i+len(seg)]+=seg; rep.append((round(p0,2),round(p1,2),round(t0,2),round(t0+len(seg)/SR,2),round(r,2)))
    sf.write(out_wav,out,SR); return rep
if __name__=="__main__":
    for r in align(*sys.argv[1:4]): print(r)
