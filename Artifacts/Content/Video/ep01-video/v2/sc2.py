import cv2, numpy as np, sys, random
sys.path.insert(0,'/home/claude/ep2v')
from ds import *
import script, wide
TXT={k:t for k,_,_,t in script.S}; wav=lambda k:f'/home/claude/ep2v/v_{k}.wav'
CLEAN=cv2.imread('/home/claude/ep1v/caps/clean.png'); CHART=CLEAN[40:848,52:1192]
_cl={}
def clutter(asp):
    if asp not in _cl: _cl[asp]=wide.wide(asp,True)
    return _cl[asp]
X2=1010      # right column start
# ---------- N01 the order
def n01(k):
    if k==0:
        im,d=base(kicker='Start here',sec=0); T(d,(M-3,430),"The hard part isn't",'h',104); T(d,(M-3,548),"finding information.",'h',104); T(d,(M,690),"It's knowing what order to put it in.",'hm',52,LBLUE); return im
    im,d=base("Here's the order",'Start here',0); cols=["What to learn first","What to ignore","How to keep score"]; cw=(W-2*M-2*48)//3
    for i,t in enumerate(cols[:max(0,k-1)]):
        x=M+i*(cw+48); d.rectangle([x,330,x+cw,333],fill=EDGE); d.rectangle([x,330,x+72,333],fill=BLUE); T(d,(x,420),f"{i+1:02d}",'mb',64,LBLUE); y=P(d,(x,490),t,'h',58,WHITE,maxw=cw-10,lh=1.14)
    if k>=5: chip(d,(M,760),"SHOWN ON NQ1!  ·  NASDAQ-100 FUTURES",fg=LBLUE)
    if k>=6: T(d,(M,880),"You'll leave with a clean chart and the first three lines of your plan.",'bm',38,ORANGE)
    return im
S_N01=("N01",["here's the order","What to learn first","to ignore","how to keep score","Everything gets shown","by the end"],n01)
# ---------- N02 the skill
def n02(k):
    im,d=base("Trading is a skill",'The skill',1); pic(im,CHART,(M,270,M+800,930)); x=X2
    if k<3:
        T(d,(x,310),"Skills get trained.",'h',58)
        if k>=1:
            y=P(d,(x,372),"A pilot logs simulator hours before carrying passengers. You need the same two things.",'b',34,SOFT,maxw=760)
            for i,t in enumerate(("A place to practice where mistakes are cheap","A record of what happened")): check(d,(x,y+34+i*74)); T(d,(x+52,y+50+i*74),t,'bm',34)
        if k>=2:
            d.line([x,760,W-M,760],fill=RULE,width=2); T(d,(x,806),"WHAT MOST BEGINNERS DO",'m',22,RED,track=0.14)
            xx=x
            for i,t in enumerate(("Open a chart","Add indicators","Start clicking")):
                xx=chip(d,(xx,846),t,kind='bm',size=28,h=58)+14
                if i<2: T(d,(xx,875),"→",'bm',30,DIM); xx+=44
    else:
        T(d,(x,360),"\u201cAnything can happen.\u201d",'h',70); T(d,(x,440),"MARK DOUGLAS  ·  TRADING IN THE ZONE",'m',22,LBLUE,track=0.14)
        P(d,(x,520),"One trade tells you almost nothing. Any single trade can win or lose, whatever your method.",'b',36,SOFT,maxw=760)
        if k>=4: d.rectangle([x,770,x+6,890],fill=ORANGE); P(d,(x+34,776),"A method shows itself over many trades, taken the same way.",'h',44,WHITE,maxw=720,lh=1.25)
    return im
S_N02=("N02",["A pilot","Here's what most beginners","But one trade","A good method"],n02)
# ---------- N03 / N04 the phases
PH=[("Watch","One market, one clean chart","Describe yesterday's session without looking"),("Learn","The core ideas, on replayed charts","One setup written down: context, entry, stop, target"),
    ("Practice","One setup in a simulator, every trade logged","60 logged trades, rules followed on 8 in 10"),("Small and real","The same setup, real money, smallest size","Rule-following holds with money on the line")]
def phases(k,sec,title,kick,mode=0,hi=False):
    im,d=base(title,kick,sec); XT,XP=M+430,M+990; T(d,(XT,268),"TRAINS",'m',20,DIM,track=0.16); T(d,(XP,268),"YOU PASS WHEN" if not hi else "YOU PASS WHEN  ·  ALL IN YOUR CONTROL",'m',20,ORANGE if hi else DIM,track=0.16)
    for i,(nm,tr,ps) in enumerate(PH):
        y=300+i*116; d.line([M,y,W-M,y],fill=RULE,width=2)
        if i>=k: T(d,(M,y+58),f"{i+1:02d}",'mb',34,RULE); continue
        T(d,(M,y+58),f"{i+1:02d}",'mb',34,LBLUE); T(d,(M+90,y+58),nm,'h',44)
        for x,t,kind,col,mw in ((XT,tr,'b',SOFT,500),(XP,ps,'bm',ORANGE if hi else WHITE,560)):
            n=len(wrap(t,kind,27,mw)); P(d,(x,y+58-n*19),t,kind,27,col,maxw=mw,lh=1.4)
        if hi: check(d,(W-M-34,y+42),32)
    d.line([M,300+4*116,W-M,300+4*116],fill=RULE,width=2)
    return im,d
def n03(k):
    im,d=phases(min(k,4),2,"The plan, in four phases",'The plan')
    if k>=5:
        x0,x1,y=M,W-M,820; split=x0+int((x1-x0)*0.8); d.rounded_rectangle([x0,y,split-6,y+56],6,fill=BLUE); d.rounded_rectangle([split+6,y,x1,y+56],6,fill=CARD,outline=EDGE,width=2)
        T(d,(x0+26,y+28),"LEARNING  ·  BACKTESTING  ·  OBSERVING",'mb',22,WHITE,track=0.12); T(d,((split+6+x1)/2,y+28),"TRADING",'mb',22,MUTE,'m',track=0.12)
        T(d,(M,930),"WHERE YOUR TIME GOES",'m',20,DIM,track=0.16)
    if k>=6: T(d,(M+330,930),"Spend most of your time learning, backtesting and observing." + ("  Not trading." if k>=7 else ""),'bs',32,WHITE)
    return im
S_N03=("N03",["Phase one","Phase two","Phase three","Phase four","Notice the balance","Spend most","Not trading"],n03)
def n04(k):
    im,d=phases(4,3,"Every test is yours to pass",'The tests',hi=k>=1)
    if k>=2:
        y=868; a=T(d,(M,y),"Profit  =  ",'h',46,MUTE); b=T(d,(M+a,y),"a method that works",'h',46,WHITE if k<3 else MUTE); c=T(d,(M+a+b,y),"   ×   ",'h',46,MUTE); T(d,(M+a+b+c,y),"a trader who follows it",'h',46,ORANGE if k>=3 else WHITE)
    return im
S_N04=("N04",["Each one is something","Profit comes from","These phases build"],n04)
# ---------- N05 six pictures
L5=["One market: NQ","One clean chart","How to read a bar","How price moves","How much you can lose","How to keep a record"]
VB=(X2-60,270,W-M,930)   # picture box
def candle(d,cx,yo,yc,yh,yl,up,w=120):
    col=CANDLE if up else (219,219,219); d.line([cx,yh,cx,yl],fill=col,width=6); top,bot=min(yo,yc),max(yo,yc)
    d.rectangle([cx-w//2,top,cx+w//2,bot],fill=CANDLE if up else CARD,outline=col,width=6)
def lab(d,x,y,t,side='l'):
    if side=='l': d.line([x-56,y,x-14,y],fill=DIM,width=2); T(d,(x-68,y),t,'m',24,SOFT,'r',track=0.06)
    else: d.line([x+14,y,x+56,y],fill=DIM,width=2); T(d,(x+68,y),t,'m',24,SOFT,track=0.06)
def v5(im,d,i):
    x0,y0,x1,y1=VB; bw,bh=x1-x0,y1-y0
    if i==0:
        pic(im,CHART,(x0,y0,x1,y1-110)); xx=x0
        for t in ("NQ1!","1 POINT = $20","1 TICK = $5","MICRO = 1/10"): xx=chip(d,(xx,y1-66),t,fg=LBLUE if xx==x0 else SOFT,size=22,padx=18)+12
    elif i==1:
        h=(bw-28)//2; pic(im,clutter(h/(bh-70)),(x0,y0,x0+h,y1-70)); pic(im,CHART,(x1-h,y0,x1,y1-70)); T(d,(x0,y1-28),"BEFORE",'m',22,RED,track=0.16); T(d,(x1-h,y1-28),"AFTER",'m',22,LBLUE,track=0.16)
    elif i==2:
        card(d,VB); c1=x0+bw*0.33; c2=x0+bw*0.67; candle(d,c1,y0+450,y0+190,y0+110,y0+540,True); candle(d,c2,y0+200,y0+440,y0+120,y0+545,False)
        lab(d,c1-60,y0+110,"HIGH"); lab(d,c1-60,y0+190,"CLOSE"); lab(d,c1-60,y0+450,"OPEN"); lab(d,c1-60,y0+540,"LOW")
        lab(d,c2+60,y0+120,"HIGH",'r'); lab(d,c2+60,y0+200,"OPEN",'r'); lab(d,c2+60,y0+440,"CLOSE",'r'); lab(d,c2+60,y0+545,"LOW",'r')
        T(d,(c1,y1-50),"Closed higher",'bm',26,LBLUE,'m'); T(d,(c2,y1-50),"Closed lower",'bm',26,SOFT,'m')
    elif i==3:
        card(d,VB); pts=[(0.06,0.78),(0.20,0.50),(0.31,0.64),(0.47,0.33),(0.58,0.49),(0.76,0.17),(0.86,0.30),(0.94,0.22)]; xy=[(x0+60+(bw-120)*a,y0+70+(bh-190)*(b-0.17)/0.61) for a,b in pts]
        for j in (1,3): yy=xy[j][1]; [d.line([x,yy,x+16,yy],fill=DIM,width=2) for x in range(int(xy[j][0]),x1-60,30)]
        d.line(xy,fill=CANDLE,width=7,joint='curve')
        for j,t in ((1,"HIGH"),(2,"HIGHER LOW"),(3,"HIGHER HIGH"),(4,"HIGHER LOW"),(5,"HIGHER HIGH")):
            px,py=xy[j]; d.ellipse([px-9,py-9,px+9,py+9],fill=WHITE); T(d,(px,py+(-34 if j%2 else 36)),t,'m',20,SOFT,'m',track=0.1)
        T(d,(x1-60,xy[3][1]+26),"RESTING ORDERS",'m',18,ORANGE,'r',track=0.12); T(d,(x0+60,y1-44),"SCHEMATIC  ·  STRUCTURE IN AN UPTREND",'m',18,DIM,track=0.14)
    elif i==4:
        card(d,VB); ye,ys=y0+210,y0+420; d.rectangle([x0+60,ye,x1-60,ys],fill=(40,16,26))
        d.line([x0+60,ye,x1-60,ye],fill=LBLUE,width=4); d.line([x0+60,ys,x1-60,ys],fill=RED,width=4)
        T(d,(x0+80,ye-34),"ENTRY  21,500.00",'mb',26,LBLUE,track=0.08); T(d,(x0+80,ys+36),"STOP  21,490.00",'mb',26,RED,track=0.08); T(d,((x0+x1)/2,(ye+ys)/2),"10 points of risk",'h',44,WHITE,'m')
        T(d,(x0+80,y1-110),"MICRO (MNQ)",'m',22,DIM,track=0.14); T(d,(x0+80,y1-62),"10 × $2 = $20",'h',40,WHITE); T(d,(x0+bw/2+40,y1-110),"E-MINI (NQ)",'m',22,DIM,track=0.14); T(d,(x0+bw/2+40,y1-62),"10 × $20 = $200",'h',40,WHITE)
        T(d,(x0+80,y0+70),"KNOWN BEFORE THE ORDER GOES IN",'m',22,ORANGE,track=0.14)
    else:
        card(d,VB); cols=[("DATE",x0+50),("SETUP",x0+170),("PLAN FOLLOWED",x0+350),("RESULT",x1-50)]
        for t,x in cols: T(d,(x,y0+62),t,'m',20,DIM,'r' if t=="RESULT" else 'l',track=0.14)
        rows=[("Mon","Setup A",True,"+2R"),("Tue","Setup A",True,"\u22121R"),("Tue","Setup A",False,"\u22121R"),("Wed","Setup A",True,"+1.5R"),("Thu","Setup A",True,"\u22121R")]
        for j,(a,b,ok,r) in enumerate(rows):
            y=y0+152+j*104; d.line([x0+50,y-52,x1-50,y-52],fill=RULE,width=2); T(d,(cols[0][1],y),a,'b',30,SOFT); T(d,(cols[1][1],y),b,'b',30,SOFT); check(d,(cols[2][1],y-17),34,BLUE if ok else RED,ok)
            if not ok: T(d,(cols[2][1]+50,y),"moved the stop",'b',24,RED)
            T(d,(cols[3][1],y),r,'mb',30,LBLUE if r[0]=='+' else SOFT,'r')
def n05(k):
    im,d=base("What to learn first",'Learn first',4)
    if k==0: T(d,(M,420),"A short list.",'hm',56,MUTE); return im
    if k<=6:
        i=k-1
        for j,t in enumerate(L5):
            y=320+j*98; on=(j==i); done=j<i
            if on: d.rectangle([M-28,y-34,M-22,y+34],fill=BLUE)
            T(d,(M,y),f"{j+1:02d}",'mb',26,LBLUE if (on or done) else RULE)
            if j<=i: T(d,(M+70,y),t,'h' if on else 'hm',44 if on else 36,WHITE if on else MUTE)
        v5(im,d,i); return im
    T(d,(M,268),"THE ORDER MATTERS",'m',22,ORANGE,track=0.16); g=[(0,3,"See what's on the screen"),(3,1,"Ideas to test"),(4,2,"Stay in the game long enough to test them")]
    for j,t in enumerate(L5): y=340+j*96; T(d,(M,y),f"{j+1:02d}",'mb',26,LBLUE); T(d,(M+70,y),t,'hm',40,WHITE)
    for gi,(a,n,t) in enumerate(g):
        if k<8+gi: break
        ya=340+a*96-30; yb=340+(a+n-1)*96+30; x=M+700; d.line([x,ya,x+22,ya,x+22,yb,x,yb],fill=BLUE,width=4); T(d,(x+60,(ya+yb)/2),t,'h',44,ORANGE)
    return im
S_N05=("N05",["One market","One clean chart","How to read a bar","How price moves","How much you can lose","how to keep a record","The order matters","The first three","The fourth","The last two"],n05)
# ---------- N06 ignore
L6=[("Indicator stacks","Price, reshaped. Nine of them hide the price."),("Other people's trades","A screenshot says nothing about your plan."),("Extra markets and timeframes",""),("Size","Bigger size raises the price of each lesson."),("The news feed during the session",""),("Daily profit targets","They push you to trade when the setup isn't there.")]
def n06(k):
    im,d=base("What to ignore, for now",'Ignore',5); pic(im,clutter(760/660),(M,270,M+760,930)); x=X2-40
    for j,(t,s) in enumerate(L6[:min(k,6)]):
        y=310+j*98; strike(d,(x,y),t,'h',40)
        if s: T(d,(x,y+42),s,'b',24,MUTE)
    if k>=7: T(d,(x,920),"They spend attention without building the skill.",'bs',32,ORANGE)
    return im
S_N06=("N06",["Indicator stacks","Other people's trades","Extra markets","Size.","The news feed","And daily profit targets","Every one of these"],n06)
# ---------- N07 / N08 scoreboard
random.seed(11); SEQ=[random.random()<0.5 for _ in range(60)]
while True:
    run=best=0
    for wv in SEQ: run=0 if wv else run+1; best=max(best,run)
    if best==5 and 27<=sum(SEQ)<=33: break
    SEQ=[random.random()<0.5 for _ in range(60)]
SB=[("Trades logged","Every trade written down, simulator included"),("Rules followed","Trades taken exactly as planned  ÷  all trades"),("Result in R","Result  ÷  the amount you risked"),("Reviews done","Weeks you read back through your trades")]
def board(d,kk,hi=None,x1=1120):
    for i,(a,b) in enumerate(SB[:kk]):
        y=300+i*128; h=(hi==i); d.line([M,y,x1,y],fill=ORANGE if h else RULE,width=4 if h else 2); T(d,(M,y+52),f"{i+1:02d}",'mb',26,ORANGE if h else LBLUE); T(d,(M+70,y+48),a,'h',44,ORANGE if h else WHITE); T(d,(M+70,y+96),b,'b',24,MUTE)
def n07(k):
    if k<3:
        im,d=base("Why not just count money?",'Keep score',6); T(d,(M,268),"A SETUP THAT WINS EXACTLY HALF THE TIME, OVER 60 TRADES",'m',22,DIM,track=0.14)
        if k==0: T(d,(M-3,470),"Because small samples",'h',96); T(d,(M-3,580),"are noisy.",'h',96,ORANGE)
        if k>=1:
            cw=(W-2*M-29*10)/30
            for i,wv in enumerate(SEQ):
                x=M+(i%30)*(cw+10); y=310+(i//30)*70; d.rounded_rectangle([x,y,x+cw,y+56],9,fill=CANDLE if wv else None,outline=None if wv else (219,219,219),width=2)
            run=0
            for i,wv in enumerate(SEQ):
                run=0 if wv else run+1
                if run==5: a=i-4; break
            if a//30==i//30: d.rounded_rectangle([M+(a%30)*(cw+10)-9,310+(a//30)*70-9,M+(i%30)*(cw+10)+cw+9,310+(a//30)*70+65],14,outline=RED,width=5)
            T(d,(M,478),"BLUE = WIN     WHITE = LOSS     RED = FIVE LOSSES IN A ROW",'m',20,DIM,track=0.14)
            w=T(d,(M-6,680),"62%",'h',220,ORANGE); P(d,(M+w+50,612),"chance of five losses in a row, somewhere in those 60 trades",'h',50,WHITE,maxw=900,lh=1.2)
        if k>=2: d.rectangle([M,850,M+6,930],fill=RED); T(d,(M+34,890),"Judge by money alone, and you drop the setup in the middle of the streak.",'bm',36,WHITE)
        return im
    im,d=base("Measure what you control",'Keep score',6); board(d,min(k-2,4) if k<8 else 4,hi=1 if k>=9 else None)
    if k>=7:
        x=1220; card(d,[x,300,W-M,760]); T(d,(x+40,350),"R, IN ONE EXAMPLE",'m',20,LBLUE,track=0.16); T(d,(x+40,420),"Risk $50",'h',46)
        d.line([x+40,470,W-M-40,470],fill=RULE,width=2); T(d,(x+40,530),"Make $100",'b',32,SOFT); T(d,(W-M-40,530),"+2R",'mb',48,LBLUE,'r'); T(d,(x+40,620),"Lose the $50",'b',32,SOFT); T(d,(W-M-40,620),"\u22121R",'mb',48,WHITE,'r')
        P(d,(x+40,676),"Compares a simulator trade with a live one.",'b',22,MUTE,maxw=420)
    if k>=9: P(d,(M,850),"Watch rules followed first. Until it's high, results describe a mix of your setup and your impulses.",'bm',32,SOFT,maxw=1000)
    return im
S_N07=("N07",["Take a setup","Judge by money","So measure what you control","Trades logged","Rules followed:","Result in R.","And reviews done","R is simple","Watch rules followed first"],n07)
def n08(k):
    im,d=base("The scoreboard",'The scoreboard',7); board(d,4,hi=1 if k>=1 else None); x=1220; card(d,[x,300,W-M,760])
    T(d,((x+W-M)/2,470),"$",'h',240,(52,58,72),'m'); d.line([x+130,340,W-M-130,610],fill=RED,width=10); T(d,((x+W-M)/2,690),"No dollar column",'h',40,WHITE,'m')
    if k>=1: T(d,(M,880),"You're winning when rules followed goes up.",'h',48,ORANGE)
    return im
S_N08=("N08",["You're winning"],n08)
# ---------- N09 the plan
P9=[("What and when","NQ1!  ·  9:30 to 11:30 New York"),("The setup","Context  ·  entry  ·  stop  ·  target"),("The risk","The most you can lose on one trade"),("The stop for the day","Trades, or loss, then close the platform"),("The record","What you write down, and when you review")]
def n09(k):
    im,d=base("The plan fits on one page",'Your plan',8); x1=1090; card(d,[M,270,x1,930],fill=CARD); T(d,(M+44,318),"MY TRADING PLAN",'m',20,DIM,track=0.16); today=(0,3,4)
    for i in range(min(k,5),5): T(d,(M+44,392+i*108),f"{i+1:02d}",'mb',26,RULE)
    for i,(a,b) in enumerate(P9[:min(k,5)]):
        y=392+i*108; hi=(k>=6 and i in today); T(d,(M+44,y),f"{i+1:02d}",'mb',26,LBLUE); T(d,(M+114,y-4),a,'h',40,ORANGE if hi else WHITE); T(d,(M+114,y+38),b,'b',24,MUTE)
        if hi: T(d,(x1-44,y),"WRITE TODAY",'mb',18,ORANGE,'r',track=0.14)
        if i<4: d.line([M+44,y+72,x1-44,y+72],fill=RULE,width=2)
    x=x1+70
    if k>=6: P(d,(x,290),"Three of the five can be written before you know a single setup.",'bm',34,SOFT,maxw=W-M-x)
    if k>=7:
        T(d,(x,540),"EVERY TRADE, BEFORE THE ORDER",'m',20,LBLUE,track=0.14)
        for i,t in enumerate(("Entry","Stop","Target")): y=612+i*72; d.line([x,y-36,W-M,y-36],fill=RULE,width=2); T(d,(x,y),f"{i+1:02d}",'mb',24,LBLUE); T(d,(x+64,y),t,'h',36)
    if k>=8: d.rounded_rectangle([x,846,W-M,930],6,fill=BLUE); T(d,((x+W-M)/2,888),"No plan, no click.",'h',40,WHITE,'m')
    return im
S_N09=("N09",["What and when","The setup:","The risk:","The stop for the day:","And the record","Three of those","And every trade","No plan, no click"],n09)
# ---------- N11 limits
L11=["Following a plan doesn't make a setup work. It shows what the setup is worth.","A simulator isn't the real thing. That's why phase four exists.","Sixty trades is a start, not proof.","Nothing here promises an income."]
def n11(k):
    im,d=base("A few limits",'Limits',10); y=300
    for i,t in enumerate(L11[:min(k+1,4)]): d.line([M,y,M+880,y],fill=RULE,width=2); T(d,(M,y+44),f"{i+1:02d}",'mb',24,LBLUE); y=P(d,(M+64,y+24),t,'b',30,SOFT,maxw=800)+26
    if k>=4:
        x=1130; T(d,(x,300),"THE USUAL MISTAKE",'m',22,RED,track=0.16); T(d,(x-3,372),"Switching",'h',72); segs=[9,7,11] if k>=5 else [9]
        for i,n in enumerate(segs):
            yy=470+i*96; T(d,(x,yy),f"METHOD {chr(65+i)}",'m',20,MUTE,track=0.14)
            for j in range(n): d.rounded_rectangle([x+j*34,yy+26,x+j*34+26,yy+52],6,fill=CANDLE if j<n-3 else None,outline=None if j<n-3 else (219,219,219),width=2)
            T(d,(x+n*34+16,yy+39),f"{n} trades, dropped",'b',22,DIM)
        if k>=5: T(d,(x,790),"Every switch resets the count to zero.",'bs',32,ORANGE)
        if k>=6: P(d,(x,840),"Decide the sample size before you start. Judge only when you reach it.",'b',28,SOFT,maxw=W-M-x)
    return im
S_N11=("N11",["A simulator","Sixty trades","And nothing here","The usual mistake","Every switch","So decide"],n11)
# ---------- N12 recap
R12=["One market","One clean chart","Four phases, each with a test","A scoreboard with no dollar column","A one-page plan"]
def n12(k):
    im,d=base("The whole plan",'Recap',11)
    for j,t in enumerate(R12[:min(k,5)]): y=320+j*84; T(d,(M,y),f"{j+1:02d}",'mb',26,LBLUE); T(d,(M+70,y),t,'hm',40)
    if k>=6: d.rectangle([M,768,M+6,868],fill=ORANGE); T(d,(M+34,794),"Most of your time: learning, backtesting, observing.",'bs',32,WHITE); T(d,(M+34,844),"The trading comes last.",'bs',32,ORANGE)
    x=1120
    if k>=7:
        T(d,(x,300),"THE BOOKS BEHIND THIS VIDEO",'m',20,LBLUE,track=0.16); T(d,(x,366),"Trading in the Zone",'h',42); T(d,(x,414),"Mark Douglas",'b',26,MUTE)
        if k>=8: d.line([x,456,W-M,456],fill=RULE,width=2); T(d,(x,506),"Market Wizards",'h',42); T(d,(x,554),"Jack Schwager",'b',26,MUTE)
    if k>=9: d.line([x,604,W-M,604],fill=RULE,width=2); T(d,(x,650),"THE FULL WRITTEN GUIDE",'m',20,LBLUE,track=0.16); T(d,(x,714),"mindoverticks.com",'h',54,ORANGE)
    if k>=10: P(d,(x,770),"MindOverTicks earns a commission if you buy through our links.",'b',22,MUTE,maxw=W-M-x)
    if k>=11: T(d,(M,950-30),"",'b',10); d.rounded_rectangle([x,850,W-M,930],6,fill=CARD,outline=EDGE,width=2); T(d,(x+30,890),"NEXT",'mb',20,LBLUE,track=0.16); T(d,(x+110,890),"Who's on the other side of every trade?",'bm',26,WHITE)
    return im
S_N12=("N12",["One market","One clean chart",4.3,"A scoreboard","And a one-page plan","Most of your time","Trading in the Zone","and Market Wizards","The full written guide","If you buy","Next time"],n12)
ALL={s[0]:s for s in (S_N01,S_N02,S_N03,S_N04,S_N05,S_N06,S_N07,S_N08,S_N09,S_N11,S_N12)}
def scene(key):
    k,ph,fn=ALL[key]; sc=Scene(wav(k),TXT[k],[],fn); st=[p for p in ph if isinstance(p,str)]; ct=iter(cue_times(wav(k),TXT[k],st)); sc.cues=[float(p) if not isinstance(p,str) else next(ct) for p in ph]; return sc
if __name__=="__main__":
    keys=sys.argv[1].split(',') if len(sys.argv)>1 else list(ALL)
    for key in keys:
        sc=scene(key); n=len(sc.cues); print(key,n,[round(c,1) for c in sc.cues],flush=True)
        ks=sorted(set(range(n+1))) if key in ('N05','N01') else sorted(set([0,n//3,(2*n)//3,n]))
        tiles=[cv2.resize(sc.img(k),(960,540)) for k in ks]
        while len(tiles)%2: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(f'p_{key}.jpg',np.vstack([np.hstack(tiles[i:i+2]) for i in range(0,len(tiles),2)]),[1,86])
