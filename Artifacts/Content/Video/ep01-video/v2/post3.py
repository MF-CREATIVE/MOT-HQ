import sys, json, cv2, subprocess
sys.path.insert(0,'/home/claude/ep2v'); sys.path.insert(0,'/home/claude/final'); sys.path.insert(0,'/home/claude/short7'); sys.path.insert(0,'/home/claude/fix')
import split as SP, comp2 as comp, wide, dtw, band
comp.KEY='magenta'; CL=[False]
class Still:
    def __init__(s,w,h,pr): im=cv2.cvtColor(wide.wide(w/h,CL[0]),cv2.COLOR_BGR2RGB); s.im=cv2.resize(im,(max(2,int(w*pr)),max(2,int(h*pr))),interpolation=cv2.INTER_AREA)
    def frame(s,t): return s.im
mk=lambda w,h,pr,live_x=None: Still(w,h,pr)
D=json.load(open('frames.json')); V='/home/claude/ep2v/'
def do(G,K,names,clut,fixband=True):
    if fixband: print('band px',band.run(G,K,'B_'+G),flush=True)
    else: subprocess.run(['cp',G,'B_'+G])
    CL[0]=clut; SP.split('B_'+G,[D[k] for k in names],[f'K{k}.mp4' for k in names])
    for k in names:
        if k=='C2':
            subprocess.run(['ffmpeg','-v','error','-y','-i','KC2.mp4','-vf','hflip','-crf','10','KC2u.mp4'],check=True); comp.composite('KC2u.mp4',mk,'CC2u.mp4',cuts=[D[k]])
            subprocess.run(['ffmpeg','-v','error','-y','-i','CC2u.mp4','-vf','crop=1100:619:0:105,scale=1920:1080:flags=lanczos','-crf','12','CC2_raw.mp4'],check=True)
        else: comp.composite(f'K{k}.mp4',mk,f'C{k}_raw.mp4',cuts=[D[k]])
        if k in ('H1','B1','B4'): r=dtw.remap(k,V+f'v_{k}.wav',V+f'shots/{k}.wav',f'C{k}_raw.mp4',f'C{k}.mp4')
        elif k in ('H2','H4','B2','C2'): r=dtw.direct(k,V+f'v_{k}.wav',f'S{k}_intone.wav',f'C{k}_raw.mp4',f'C{k}.mp4')
        elif k=='H3': r=dtw.offset(k,V+'v_H3.wav','SH3_old.wav','CH3_raw.mp4','CH3.mp4')
        elif k=='C1': r=dtw.direct(k,V+'v_C1.wav','SC1_old.wav','CC1_raw.mp4','CC1.mp4')
        else: subprocess.run(['cp',f'C{k}_raw.mp4',f'C{k}.mp4']); r='kept'
        print(k,r,flush=True)
fb=len(sys.argv)>3 and sys.argv[3]=='band'
if sys.argv[1]=='A': do(sys.argv[2],'KXA.mp4',['H1','H2','H3','H4'],True,fb)
else: do(sys.argv[2],'KXB.mp4',['B1','B2','B4','C1','C2'],False,fb)
