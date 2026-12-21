import numpy as np, subprocess, tvchart as T, livechart2 as L
K=[(0,9),(2,12.5),(4,13.5),(7,14.5),(10,14.0),(12,15),(15,15.4),(17,15.2),(20,16.2),(22,16.8),(24,17.6),(26,18.2),(27.5,19.6),(28.9,20.6),(29.8,20.2),(30.6,18.5),(32,16),(33.5,13.8),(34.6,12.2),(36,12.8),(38,11.2),(41,9.8),(44,10.4),(47,8.6),(50,8.0),(53,8.4),(57.5,7.6)]
def live(): return L.Live([(t,p*0.72) for t,p in K],closes=list(np.arange(2.0,57.5,5.0)),dur=57.5)
# source clip -> (global start, source duration)
SEG={'A':(0.0,26.05),'B1':(26.0-0.25,9.05),'B2':(34.7,22.05)}
if __name__=="__main__":
    FPS=24; c=T.TVChart(live(),600,300,pr=2)
    from PIL import Image
    for name,(g0,dur) in SEG.items():
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{c.W}x{c.H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'chart_{name}.mp4'],stdin=subprocess.PIPE)
        for i in range(int(dur*FPS)): p.stdin.write(c.frame(max(0,g0+i/FPS)).tobytes())
        p.stdin.close(); p.wait()
        Image.fromarray(c.frame(g0+dur/2)).save(f'chart_{name}_mid.png')
    fr=[c.frame(t) for t in (1,14,28.9,34.5,45,56)]
    Image.fromarray(np.vstack([np.hstack(fr[:3]),np.hstack(fr[3:])])).resize((1800,600),Image.LANCZOS).save('full_seq.jpg',quality=90)
