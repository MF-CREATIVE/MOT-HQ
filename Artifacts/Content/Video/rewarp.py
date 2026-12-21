"""Re-time Tick's shots to the recordings with the burst detector fixed.
Bug found 21 Dec: bursts() dropped a phrase that was still open at the end of the file (trailing silence shorter than
the gap), so with gap=36 the LAST phrase of lines 3, 5 and 7 had no anchor. The picture for that phrase was never shown:
the mouth idled in slow motion while the voice spoke."""
import sys, numpy as np, parselmouth, json
sys.path.insert(0,'/home/claude/short7'); sys.path.insert(0,'/home/claude/short4'); sys.path.insert(0,'/home/claude/short10')
import warp as Wp
def bursts(wav, drop=22, gap=10):
    s=parselmouth.Sound(wav); it=s.to_intensity(time_step=0.005); t=it.xs(); v=it.values[0]; thr=v.max()-drop
    segs=[]; st=None; run=0
    for i,x in enumerate(v):
        if x>thr:
            if st is None: st=i
            run=0
        elif st is not None:
            run+=1
            if run>=gap: segs.append((t[st],t[i-gap])); st=None; run=0
    if st is not None: segs.append((t[st],t[len(v)-1-run]))          # the fix: close a phrase still open at the end
    return [b for b in segs if b[1]-b[0]>0.05]
Wp.bursts=bursts
RAW={1:'/home/claude/final/L1',3:'/home/claude/short8/L3',5:'/home/claude/short9/L5',7:'/home/claude/short9/L7'}
if __name__=="__main__":
    for n in [int(x) for x in sys.argv[1:]]:
        src=f'/home/claude/final/src{n}.wav'; raw=RAW[n]
        print(n,'rec phrases',[(round(a,2),round(b,2)) for a,b in bursts(src,drop=25,gap=36)])
        print(n,'raw phrases',[(round(a,2),round(b,2)) for a,b in bursts(raw+'.wav',drop=25,gap=36)])
        d,pts,sp=Wp.warp(raw+'.mp4',src,raw+'.wav',f'N{n}')
        print(n,'duration',d,'frames',round(d*24)); print('   anchors',[(float(a),float(b)) for a,b in pts]); print('   speed',[float(s) for s in sp])

def warp2(n,out,tail=0.30):
    """As warp.warp, plus: each phrase boundary is snapped to the nearest matching boundary in the rendered speech,
    so a phrase starts when the mouth starts (the envelope match alone could start it up to 0.6 s early)."""
    import soundfile as sf, subprocess, comp
    src=f'/home/claude/final/src{n}.wav'; raw=RAW[n]; FPS=24; SR=44100
    fr,_=comp.read(raw+'.mp4'); x,_=sf.read(src,dtype='float32'); pts=Wp.anchors(src,raw+'.wav')
    rb=bursts(raw+'.wav',drop=25,gap=8); rs=np.array([b[0] for b in rb]); re_=np.array([b[1] for b in rb])
    sb=bursts(src,drop=25,gap=36); starts={round(b[0],3) for b in sb}
    new=[pts[0]]
    for t,g in pts[1:]:
        if round(t,3) in starts: c=rs[np.argmin(np.abs(rs-g))]; lim=0.7
        else: c=re_[np.argmin(np.abs(re_-g))]; lim=0.3
        if abs(c-g)<lim and c>new[-1][1]+0.02: g=float(c)
        new.append((t,g))
    last=bursts(src,drop=25,gap=8)[-1][1]
    if new[-1][0]>last>new[-2][0]+0.05: new[-1]=(last,new[-1][1])      # a click after the last word is not speech
    pts=new; end_s=last+tail; gdur=len(fr)/FPS
    end_s=round(end_s*FPS)/FPS if False else end_s
    pts.append((end_s,min(gdur,pts[-1][1]+tail*1.3)))
    S=np.array([p[0] for p in pts]); G=np.array([p[1] for p in pts]); nfr=int(round(end_s*FPS)); H,W=fr[0].shape[:2]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out+'.mp4'],stdin=subprocess.PIPE)
    for i in range(nfr): p.stdin.write(fr[min(len(fr)-1,int(np.interp((i+0.5)/FPS,S,G)*FPS))].tobytes())
    p.stdin.close(); p.wait()
    json.dump({'S':S.tolist(),'G':G.tolist()},open(out+'.map.json','w'))
    return nfr,[(round(float(a),2),round(float(b),2)) for a,b in pts]
