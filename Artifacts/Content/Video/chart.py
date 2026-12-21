import random, sys
from PIL import Image, ImageDraw, ImageFont
F="/home/claude/fonts/inter/extras/ttf/"
W,H=1600,900
UP=(41,98,255); DOWN=(236,238,242); VUP=(24,72,170); VDN=(120,24,48); GRID=(150,160,185)
def make(path, reversal=False):
    random.seed(11)
    im=Image.new("RGB",(W,H)); px=im.load()
    for y in range(H):
        t=y/H; c=(int(2+6*t),int(3+12*t),int(8+34*t))
        for x in range(W): px[x,y]=c
    d=ImageDraw.Draw(im,"RGBA")
    PL,PR,PT,PB=30,1450,70,640     # price pane
    VB=830                          # volume baseline
    n=30
    # price path: choppy drift up, then one huge up candle, optional big down candle
    o=100.0; cs=[]
    for i in range(n):
        ch=random.gauss(0.22,0.95); c=o+ch
        hi=max(o,c)+abs(random.gauss(0,0.45)); lo=min(o,c)-abs(random.gauss(0,0.45))
        cs.append((o,hi,lo,c,random.uniform(0.25,0.6))); o=c
    big=(o,o+30.5,o-0.8,o+29.0,1.0); cs.append(big)
    if reversal:
        o2=big[3]; cs.append((o2,o2+1.5,o2-25.5,o2-23.5,0.95))
    lo=min(c[2] for c in cs)-3; hi=max(c[1] for c in cs)+5
    Y=lambda p: PB-(p-lo)/(hi-lo)*(PB-PT)
    slots=n+5; step=(PR-PL-40)/slots; bw=step*0.62
    # session lines and dotted levels, like the reference
    for k,(col) in ((7,(200,205,215,90)),(19,(220,40,50,170))):
        x=PL+20+step*k; d.line([(x,PT-20),(x,VB)],fill=col,width=2)
    for lvl,col in ((cs[12][3],(60,200,150,130)),(cs[22][1],(220,60,70,130)),(big[0],(170,180,200,110))):
        y=Y(lvl)
        for x in range(PL,PR,12): d.line([(x,y),(x+5,y)],fill=col,width=2)
    d.rectangle([PL,Y(cs[12][3])-9,PR,Y(cs[12][3])+9],fill=(40,170,130,34))
    for i,(o_,h_,l_,c_,v_) in enumerate(cs):
        x=PL+20+step*(i+0.5); up=c_>=o_
        big_c = i>=n
        w=bw*(1.55 if big_c else 1)
        col=UP if up else DOWN
        d.line([(x,Y(h_)),(x,Y(l_))],fill=col+(255,),width=4 if big_c else 3)
        y0,y1=sorted((Y(o_),Y(c_)));  y1=max(y1,y0+3)
        if up: d.rectangle([x-w/2,y0,x+w/2,y1],fill=col+(255,))
        else:  d.rectangle([x-w/2,y0,x+w/2,y1],fill=(6,10,24,255),outline=col+(255,),width=3)
        vh=v_*150; d.rectangle([x-w/2,VB-vh,x+w/2,VB],fill=(VUP if up else VDN)+(235,))
    # price scale
    f=ImageFont.truetype(F+"Inter-SemiBold.ttf",21); fb=ImageFont.truetype(F+"Inter-Bold.ttf",22)
    d.line([(PR+18,PT-30),(PR+18,VB+6)],fill=(40,50,80,255),width=2); d.line([(PL,VB+6),(PR+18,VB+6)],fill=(40,50,80,255),width=2)
    base=22000
    for k in range(7):
        p=lo+(hi-lo)*k/6.5+1
        if abs(Y(p)-Y(cs[-1][3]))<26 or abs(Y(p)-Y(cs[12][3]))<26: continue
        d.text((PR+30,Y(p)-11),f"{base+int((p-100)*12.5)//25*25:,}.00",font=f,fill=(120,135,175,255))
    last=cs[-1][3]; yl=Y(last)
    for x in range(PL,PR+18,10): d.line([(x,yl),(x+4,yl)],fill=(255,152,0,150),width=2)
    d.rectangle([PR+20,yl-15,W-8,yl+15],fill=(255,152,0,255)); d.text((PR+30,yl-12),f"{base+int((last-100)*12.5):,}.00",font=fb,fill=(10,10,10,255))
    yg=Y(cs[12][3]); d.rectangle([PR+20,yg-15,W-8,yg+15],fill=(0,200,120,255)); d.text((PR+30,yg-12),f"{base+int((cs[12][3]-100)*12.5):,}.00",font=fb,fill=(10,10,10,255))
    for k,lab in enumerate(["09:00","09:30","10:00","10:30","11:00","11:30"]):
        d.text((PL+60+k*230,VB+16),lab,font=f,fill=(110,125,165,255))
    fl=ImageFont.truetype(F+"Inter-SemiBold.ttf",24)
    d.text((PL+6,18),"NQ1! · 5 · CME",font=fl,fill=(70,110,230,255))
    im.save(path)
make("chart_A.png",False); make("chart_B.png",True)
