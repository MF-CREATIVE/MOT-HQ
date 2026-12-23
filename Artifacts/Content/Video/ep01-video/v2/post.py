import sys, json, cv2
sys.path.insert(0,'/home/claude/ep2v'); sys.path.insert(0,'/home/claude/final'); sys.path.insert(0,'/home/claude/short7'); sys.path.insert(0,'/home/claude/fix')
import split as SP, comp2 as comp, wide, dtw
comp.KEY='magenta'
CL=False
class Still:
    def __init__(s,w,h,pr): im=cv2.cvtColor(wide.wide(w/h,CL),cv2.COLOR_BGR2RGB); s.im=cv2.resize(im,(max(2,int(w*pr)),max(2,int(h*pr))),interpolation=cv2.INTER_AREA)
    def frame(s,t): return s.im
D=json.load(open('frames.json')); keyed=sys.argv[1]; names=sys.argv[2].split(','); CL=sys.argv[3]=='clutter'
SP.split(keyed,[D[k] for k in names],[f'K{k}.mp4' for k in names])
for k in names:
    print(k,comp.composite(f'K{k}.mp4',lambda w,h,pr,live_x=None: Still(w,h,pr),f'C{k}.mp4',cuts=[D[k]]))
    if k in ('H1','B1','B4'):
        import subprocess; subprocess.run(['mv',f'C{k}.mp4',f'C{k}_phr.mp4']); print('  dense retime',dtw.remap(k,f'/home/claude/ep2v/v_{k}.wav',f'/home/claude/ep2v/shots/{k}.wav',f'C{k}_phr.mp4',f'C{k}.mp4'))
