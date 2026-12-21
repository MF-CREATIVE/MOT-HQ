import sys, cv2, subprocess; sys.path.insert(0,'/home/claude/short7')
import comp
def retime(src,keyed,out):
    a,_=comp.read(src); k,_=comp.read(keyed); sa=comp.shots(a); sk=comp.shots(k)
    assert len(sa)==len(sk),(sa,sk)
    H,W=k[0].shape[:2]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for (a0,a1),(k0,k1) in zip(sa,sk):
        n=a1-a0
        for j in range(n): p.stdin.write(k[min(k1-1,k0+int(round(j*(k1-k0)/n)))].tobytes())
    p.stdin.close(); p.wait(); print('retimed',len(a),sa,sk)
if __name__=="__main__": retime(*sys.argv[1:4])
