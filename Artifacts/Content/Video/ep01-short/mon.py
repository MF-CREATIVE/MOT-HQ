"""Lay the captured chart onto the keyed monitor: the cluttered one before the lesson, the clean one after."""
import sys, cv2
sys.path.insert(0,'/home/claude/short7'); sys.path.insert(0,'/home/claude/fix')
import comp2 as comp
comp.KEY='magenta'
import wide
class Still:
    def __init__(s,path,css_w,css_h,pr,yc):
        im=cv2.cvtColor(wide.wide(css_w/css_h,path=='clutter'),cv2.COLOR_BGR2RGB)
        s.im=cv2.resize(im,(max(2,int(css_w*pr)),max(2,int(css_h*pr))),interpolation=cv2.INTER_AREA)
    def frame(s,t): return s.im
def run(src,out,path,yc,n):
    mk=lambda w,h,pr,live_x=None: Still(path,w,h,pr,yc)
    return comp.composite(src,mk,out,cuts=[n])
if __name__=="__main__":
    print(run(sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),int(sys.argv[5])))
