"""Put Tick's blue-gray forehead band back after the de-glow pass: where the de-glowed frame shows skin and the original
shows the band colour, take the original pixel."""
import cv2, numpy as np, subprocess, sys
def fix(g,k):
    gb,gg,gr=[g[:,:,i].astype(np.int16) for i in range(3)]; kb,kg,kr=[k[:,:,i].astype(np.int16) for i in range(3)]
    skin=(gr>150)&(gr>gb+25)&(gg>90); band=(kb>kr+8)&(kb>110)&(kr>70)&(np.abs(kg-kb)<60)
    m=(skin&band).astype(np.uint8)*255; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m); keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,cv2.CC_STAT_AREA]>1500: keep[lab==i]=255
    a=cv2.GaussianBlur(keep,(0,0),4)[:,:,None]/255.0; return (k*a+g*(1-a)).astype(np.uint8), int(keep.sum()//255)
def run(gp,kp,out):
    G=cv2.VideoCapture(gp); K=cv2.VideoCapture(kp); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE); tot=0
    while True:
        a,g=G.read(); b,k=K.read()
        if not a: break
        if b: g,c=fix(g,k); tot+=c
        p.stdin.write(g.tobytes())
    p.stdin.close(); p.wait(); return tot
if __name__=="__main__":
    G=cv2.VideoCapture('GXA.mp4'); K=cv2.VideoCapture('KXA.mp4'); t=[]
    for n in (20,225,330):
        G.set(1,n); K.set(1,n); _,g=G.read(); _,k=K.read(); f,c=fix(g,k); print(n,c); t.append(cv2.resize(np.hstack([k,f]),(1920,540)))
    cv2.imwrite('band.jpg',np.vstack(t),[1,88])
