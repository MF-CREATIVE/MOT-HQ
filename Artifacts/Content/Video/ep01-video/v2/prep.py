import sys, subprocess, json, soundfile as sf, numpy as np
sys.path.insert(0,'/home/claude/ep1'); sys.path.insert(0,'/home/claude/short8')
import warpx, tighten
TICK=('H1','H3','B1','B4','C1'); D={}
for k in ('H1','H2','H3','H4','B1','B2','B4','C1','C2'):
    raw=f'/home/claude/ep2v/shots/{k}'
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw+'.mp4','-ac','1','-ar','44100',raw+'.wav'],check=True)
    if k in TICK:
        src=f'/home/claude/ep2v/v_{k}.wav'; n,pts=warpx.warp2(raw,src,f'S{k}'); a,_=sf.read(src,dtype='float32'); m=int(n/24*44100)
        sf.write(f'S{k}.wav',np.pad(a,(0,max(0,m-len(a))))[:m],44100); D[k]=n
    else:
        D[k]=int(round(tighten.run(0,raw+'.mp4',raw+'.wav',f'S{k}')*24))
    print(k,D[k],round(D[k]/24,2),flush=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','SC2.mp4','-vf','hflip','-crf','12','SC2f.mp4'],check=True); subprocess.run(['mv','SC2f.mp4','SC2.mp4'])
json.dump(D,open('frames.json','w'))
