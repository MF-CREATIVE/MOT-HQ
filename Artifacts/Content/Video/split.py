"""Cut a keyed clip back into its shots at the original frame counts. The edit model returns clips slightly short with
cuts a few frames early, so each cut is found near where it should be and each shot is stretched back to its length."""
import sys, cv2, numpy as np, subprocess, json
def split(keyed,counts,names):
    cap=cv2.VideoCapture(keyed); small=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        small.append(cv2.resize(f,(64,114)).astype(np.int16))
    N=len(small); tot=sum(counts); diff=[0]+[float(np.abs(small[i]-small[i-1]).mean()) for i in range(1,N)]
    cuts=[0]; c=0
    for n in counts[:-1]:
        c+=n; e=int(round(c*N/tot)); lo=max(cuts[-1]+5,e-10); hi=min(N-2,e+10); k=lo+int(np.argmax(diff[lo:hi+1])); cuts.append(k)
    cuts.append(N); print(keyed,'frames',N,'of',tot,'cuts',cuts,'cut strength',[round(diff[k],1) for k in cuts[1:-1]])
    cap=cv2.VideoCapture(keyed); W=int(cap.get(3)); H=int(cap.get(4)); idx=-1; cur=None
    for (k0,k1),n,name in zip(zip(cuts,cuts[1:]),counts,names):
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','8','-pix_fmt','yuv420p',name],stdin=subprocess.PIPE)
        for j in range(n):
            want=min(k1-1,k0+int(round(j*(k1-k0)/n)))
            while idx<want: ok,cur=cap.read(); idx+=1
            p.stdin.write(cur.tobytes())
        p.stdin.close(); p.wait()
if __name__=="__main__":
    F=json.load(open('/home/claude/final/frames.json'))
    grp=[int(x) for x in sys.argv[2].split(',')]; split(sys.argv[1],[F[str(n)] for n in grp],[f'K{n}.mp4' for n in grp])
