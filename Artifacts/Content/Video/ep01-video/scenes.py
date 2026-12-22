import cv2, numpy as np, sys, random
sys.path.insert(0,'/home/claude/ep1v'); sys.path.insert(0,'/home/claude/ep1')
from lib import *
import script
TXT={k:t for k,_,_,t in script.S}; IDX={k:i for i,(k,_,_,_) in enumerate(script.S)}
wav=lambda k:f'/home/claude/ep1v/a{IDX[k]}.wav'
CLEAN=cv2.imread('/home/claude/ep1v/caps/clean.png'); CHART=CLEAN[40:848,52:1192]          # the chart pane with its scales
def rows(d,items,x,y,k,size=40,gap=74,num=True,strike=False,maxw=760,colors=None):
    for i,t in enumerate(items):
        if i>=k: break
        yy=y+i*gap; col=(colors[i] if colors else WHITE)
        if num: d.text((x,yy),str(i+1),font=font(size,'SemiBold'),fill=BLUE); tx=x+58
        else: tx=x
        d.text((tx,yy),t,font=font(size),fill=MUTE if strike else col)
        if strike: w=d.textlength(t,font=font(size)); d.line([tx-6,yy+size*0.62,tx+w+6,yy+size*0.62],fill=RED,width=4)
# ---- N01 big picture
def n01(k):
    im,d=base(kicker='The MindOverTicks Path'); d.text((W//2,330),"Your first year of day trading",font=font(92,'SemiBold'),fill=WHITE,anchor='mm')
    d.text((W//2,430),"One idea per video  ·  on NQ  ·  something to do on your chart",font=font(38),fill=MUTE,anchor='mm')
    it=["What to learn first","What to ignore","How to keep score"]
    for i,t in enumerate(it[:max(0,k-1)]):
        x=330+i*430; panel(d,[x,560,x+400,690]); d.text((x+200,625),t,font=font(40,'SemiBold'),fill=WHITE,anchor='mm')
    if k>=1: d.text((W//2,510),"TODAY: THE PLAN FOR THE YEAR",font=font(28,'SemiBold'),fill=BLUE,anchor='mm')
    if k>=5: d.text((W//2,810),"You'll leave with a clean chart and the first three lines of your plan.",font=font(40),fill=ORANGE,anchor='mm')
    return im
S_N01=("N01",["Today:","What to learn first","What to ignore","And how to keep score","By the end"],n01)
# ---- N02 the skill
def n02(k):
    im,d=base("Trading is a skill",kicker="The skill"); pic(im,CHART,(120,230,1000,930)); x=1070
    if k<3:
        y=para(d,(x,250),"Skills get trained.",52,WHITE,'SemiBold',maxw=740)
        if k>=1:
            y=para(d,(x,y+40),"A pilot logs simulator hours before carrying passengers.",38,MUTE,maxw=720)
            panel(d,[x,y+40,x+730,y+150]); d.text((x+30,y+95),"Practice where mistakes are cheap",font=font(36),fill=WHITE,anchor='lm')
            panel(d,[x,y+175,x+730,y+285]); d.text((x+30,y+230),"Keep a record of what happened",font=font(36),fill=WHITE,anchor='lm')
        if k>=2:
            d.text((x,830),"WHAT MOST BEGINNERS DO",font=font(26,'SemiBold'),fill=RED); d.text((x,875),"Open a chart  →  add indicators  →  start clicking",font=font(32),fill=MUTE)
    else:
        d.text((x,300),"\u201cAnything can happen.\u201d",font=font(66,'SemiBold'),fill=WHITE); d.text((x,400),"Mark Douglas, Trading in the Zone",font=font(32),fill=MUTE)
        para(d,(x,520),"One trade tells you almost nothing. Any single trade can win or lose, whatever your method.",40,WHITE,maxw=720)
        if k>=4: panel(d,[x,770,x+730,900],outline=BLUE); para(d,(x+30,795),"A method shows itself over many trades, taken the same way.",34,ORANGE,maxw=680)
    return im
S_N02=("N02",["A pilot","Here's what most beginners","But one trade","A good method"],n02)
# ---- N03 / N04 the year
PH=[("1  Watch","Month 1","One market, one clean chart","Describe yesterday's session without looking",1),("2  Learn","Months 2\u20134","The core ideas, on replayed charts","One setup written down: context, entry, stop, target",3),("3  Practice","Months 5\u20138","One setup in a simulator, every trade logged","60 logged trades, rules followed on 8 in 10",4),("4  Small and real","Months 9\u201312","The same setup at the smallest size","Rule-following holds with money on the line",4)]
def year(k,note=None,hi9=False,foot=None):
    im,d=base("The year in four phases",kicker="The year"); x0,x1=120,1800; mw=(x1-x0)/12
    for m in range(12): d.text((x0+mw*(m+0.5),232),str(m+1),font=font(24),fill=ORANGE if (hi9 and m==8) else DIM,anchor='mm')
    d.text((x0,198),"MONTH",font=font(20,'SemiBold'),fill=DIM); cur=0
    for i,(nm,mo,tr,ps,n) in enumerate(PH):
        a=x0+cur*mw; b=x0+(cur+n)*mw; cur+=n
        if i>=k: d.rounded_rectangle([a+4,260,b-4,300],10,outline=LINE,width=2); continue
        d.rounded_rectangle([a+4,260,b-4,300],10,fill=(41,98,255) if i<3 else ORANGE)
        yy=340+i*150; panel(d,[120,yy,1800,yy+130]); d.text((150,yy+34),nm,font=font(40,'SemiBold'),fill=WHITE); d.text((150,yy+86),mo,font=font(28),fill=BLUE)
        d.text((560,yy+26),"TRAINS",font=font(20,'SemiBold'),fill=DIM); para(d,(560,yy+54),tr,28,WHITE,maxw=540,lh=1.2)
        d.text((1150,yy+26),"YOU PASS WHEN",font=font(20,'SemiBold'),fill=DIM); para(d,(1150,yy+56),ps,28,ORANGE,maxw=620,lh=1.2)
    if foot: d.text((W//2,985),foot,font=font(38,'SemiBold'),fill=WHITE,anchor='mm')
    return im
def n03(k): return year(min(k,4),foot="The months are a guide. The tests are what count." if k>=5 else None)
S_N03=("N03",["Phase one","Phase two","Phase three","Phase four","The months are a guide"],n03)
def n04(k): return year(4,hi9=True,foot=["Real money starts in month nine.","No test says: make a profit.","Profit = a method that works  ×  a trader who follows it","This year builds the part you control: you."][min(k,3)])
S_N04=("N04",["No test says","Profit comes from","This year builds"],n04)
# ---- N05 learn first
L5=["One market: NQ","One clean chart","How to read a bar","How price moves","How much you can lose","How to keep a record"]
def n05(k):
    im,d=base("What to learn first",kicker="Learn first"); rows(d,L5,120,250,min(k,6),size=44,gap=96)
    if 1<=k<7:
        pic(im,CHART,(1000,250,1800,700)); 
        if k>=1: panel(d,[1000,730,1800,930]); d.text((1030,760),"NQ1!  ·  E-mini Nasdaq-100 futures",font=font(30,'SemiBold'),fill=WHITE); d.text((1030,815),"1 point = $20      1 tick (0.25) = $5",font=font(32),fill=ORANGE); d.text((1030,868),"Micro contract (MNQ) = one tenth of that",font=font(28),fill=MUTE)
    if k>=7:
        g=[(250,3,"See what's on the screen"),(538,1,"Ideas to test"),(634,2,"Stay in the game long enough to test them")]
        for i,(y,n,t) in enumerate(g):
            if k<7+i: break
            d.line([820,y+6,820,y+96*n-40],fill=BLUE,width=5); para(d,(860,y+(96*n-40)/2-18),t,36,ORANGE,'SemiBold',maxw=860)
    return im
S_N05=("N05",["One market","One clean chart","How to read a bar","How price moves","How much you can lose","how to keep a record","The first three","The fourth","The last two"],n05)
# ---- N06 ignore
L6=["Indicator stacks","Other people's trades","Extra markets and timeframes","Size","The news feed during the session","Daily profit targets"]
def n06(k):
    import wide
    im,d=base("What to ignore, for now",kicker="Ignore"); 
    if not hasattr(n06,'cl'): n06.cl=wide.wide(880/700,True)
    pic(im,n06.cl,(120,230,1000,930)); rows(d,L6,1070,260,min(k,6),size=40,gap=92,num=False,strike=True)
    if k>=7: panel(d,[1070,830,1800,930],outline=BLUE); d.text((1100,880),"They spend attention without building the skill.",font=font(29),fill=ORANGE,anchor='lm')
    return im
S_N06=("N06",["Indicator stacks","Other people's trades","Extra markets","Size.","The news feed","And daily profit targets","Every one of these"],n06)
# ---- N07 / N08 scoreboard
random.seed(11); SEQ=[random.random()<0.5 for _ in range(60)]
while True:                                    # a 50/50 sequence with one run of exactly five losses, like the one described
    run=best=0
    for wv in SEQ:
        run=0 if wv else run+1; best=max(best,run)
    if best==5 and 27<=sum(SEQ)<=33: break
    SEQ=[random.random()<0.5 for _ in range(60)]
SB=[("Trades logged","Every trade written down, simulator included"),("Rules followed","Trades taken exactly as planned  ÷  all trades"),("Result in R","Result  ÷  the amount you risked"),("Reviews done","Weeks you read back through your trades")]
def n07(k):
    im,d=base("The scoreboard",kicker="Keep score")
    if k<3:
        d.text((120,230),"A setup that wins exactly half the time, over 60 trades",font=font(36),fill=MUTE)
        if k>=1:
            for i,wv in enumerate(SEQ):
                x=120+(i%30)*56; y=300+(i//30)*64; d.rounded_rectangle([x,y,x+46,y+52],8,fill=(41,98,255) if wv else (20,26,44),outline=None if wv else (219,219,219),width=2)
            # the five-loss run
            run=0
            for i,wv in enumerate(SEQ):
                run=0 if wv else run+1
                if run==5: a=i-4; break
            if a//30==i//30: d.rounded_rectangle([120+(a%30)*56-8,300+(a//30)*64-8,120+(i%30)*56+54,300+(i//30)*64+60],12,outline=RED,width=5)
            d.text((120,450),"blue = win    white = loss    red box = five losses in a row",font=font(26),fill=DIM)
            d.text((120,560),"62%",font=font(180,'SemiBold'),fill=ORANGE); para(d,(560,600),"chance of five losses in a row somewhere in 60 trades",44,WHITE,maxw=900)
        if k>=2: panel(d,[120,840,1800,950],outline=RED); d.text((150,895),"Judge by money alone, and you drop the setup in the middle of the streak.",font=font(36),fill=WHITE,anchor='lm')
        return im
    d.text((120,225),"Measure what you control",font=font(40),fill=MUTE); kk=min(k-2,4) if k<8 else 4
    for i,(a,b) in enumerate(SB[:kk]):
        y=300+i*112; hi=(k>=9 and i==1); panel(d,[120,y,1160,y+96],outline=ORANGE if hi else LINE,width=4 if hi else 2); d.text((150,y+30),a,font=font(38,'SemiBold'),fill=ORANGE if hi else WHITE,anchor='lm'); d.text((150,y+70),b,font=font(24),fill=MUTE,anchor='lm')
    if k>=7:
        panel(d,[1220,300,1800,732]); d.text((1250,330),"R, IN ONE EXAMPLE",font=font(22,'SemiBold'),fill=BLUE); d.text((1250,385),"Risk $50",font=font(40),fill=WHITE)
        d.text((1250,470),"Make $100",font=font(36),fill=MUTE); d.text((1770,470),"+2R",font=font(52,'SemiBold'),fill=BLUE,anchor='ra'); d.text((1250,570),"Lose the $50",font=font(36),fill=MUTE); d.text((1770,570),"\u22121R",font=font(52,'SemiBold'),fill=WHITE,anchor='ra')
        para(d,(1250,650),"Compares a simulator trade with a live one.",24,DIM,maxw=520)
    if k>=9: panel(d,[120,790,1800,930],outline=BLUE); para(d,(150,815),"Watch rules followed first. Until it is high, results describe a mix of your setup and your impulses.",32,WHITE,maxw=1600)
    return im
S_N07=("N07",["Take a setup","Judge by money","So measure what you control","Trades logged","Rules followed:","Result in R.","And reviews done","R is simple","Watch rules followed first"],n07)
def n08(k):
    im,d=base("The scoreboard",kicker="Keep score"); d.text((120,225),"Months 1 to 8",font=font(40),fill=MUTE)
    for i,(a,b) in enumerate(SB):
        y=300+i*112; hi=(k>=1 and i==1); panel(d,[120,y,1160,y+96],outline=ORANGE if hi else LINE,width=4 if hi else 2); d.text((150,y+30),a,font=font(38,'SemiBold'),fill=ORANGE if hi else WHITE,anchor='lm'); d.text((150,y+70),b,font=font(24),fill=MUTE,anchor='lm')
    panel(d,[1220,300,1800,732]); d.text((1510,440),"$",font=font(200,'SemiBold'),fill=(60,70,95),anchor='mm'); d.line([1330,330,1690,560],fill=RED,width=10); d.text((1510,640),"No dollar column",font=font(40,'SemiBold'),fill=WHITE,anchor='mm')
    if k>=1: d.text((120,820),"You're winning when rules followed goes up.",font=font(44,'SemiBold'),fill=ORANGE)
    return im
S_N08=("N08",["You're winning"],n08)
# ---- N09 the plan
P9=[("What and when","NQ1!  ·  9:30 to 11:30 New York"),("The setup","Context  ·  entry  ·  stop  ·  target"),("The risk","The most you can lose on one trade"),("The stop for the day","Trades, or loss, then close the platform"),("The record","What you write down, and when you review")]
def n09(k):
    im,d=base("The plan fits on one page",kicker="The plan"); panel(d,[120,230,1180,950],fill=(14,22,44)); d.text((160,262),"MY TRADING PLAN",font=font(24,'SemiBold'),fill=DIM)
    today=(0,3,4)
    for i,(a,b) in enumerate(P9[:min(k,5)]):
        y=320+i*122; hi=(k>=6 and i in today); d.text((160,y),str(i+1),font=font(40,'SemiBold'),fill=BLUE); d.text((220,y),a,font=font(40,'SemiBold'),fill=ORANGE if hi else WHITE); d.text((220,y+54),b,font=font(28),fill=MUTE)
        if hi: d.text((1140,y+22),"write today",font=font(26,'SemiBold'),fill=ORANGE,anchor='ra')
    if k>=6: para(d,(1250,260),"Three of the five can be written before you know a single setup.",38,WHITE,maxw=540)
    if k>=7:
        d.text((1250,520),"EVERY TRADE, BEFORE THE ORDER",font=font(22,'SemiBold'),fill=BLUE)
        for i,t in enumerate(("Entry","Stop","Target")): panel(d,[1250,570+i*92,1790,570+i*92+76]); d.text((1280,608+i*92),str(i+1),font=font(34,'SemiBold'),fill=BLUE,anchor='lm'); d.text((1330,608+i*92),t,font=font(34,'SemiBold'),fill=WHITE,anchor='lm')
    if k>=8: d.rounded_rectangle([1250,860,1790,940],16,fill=(41,98,255)); d.text((1520,900),"No plan, no click.",font=font(36,'SemiBold'),fill=WHITE,anchor='mm')
    return im
S_N09=("N09",["What and when","The setup:","The risk:","The stop for the day:","And the record","Three of those","And every trade","No plan, no click"],n09)
# ---- N11 limits
L11=["Following a plan doesn't make a setup work. It shows what the setup is worth.","A simulator isn't the real thing. That's why phase four exists.","Sixty trades is a start, not proof.","Nothing here promises an income."]
def n11(k):
    im,d=base("Limits",kicker="Limits"); y=240
    for t in L11[:min(k+1,4)]: panel(d,[120,y,1120,y+118]); para(d,(150,y+22),t,30,WHITE,maxw=940,lh=1.25); y+=138
    if k>=4:
        d.text((1190,240),"THE USUAL MISTAKE",font=font(24,'SemiBold'),fill=RED); d.text((1190,280),"Switching",font=font(64,'SemiBold'),fill=WHITE)
        segs=[9,7,11] if k>=5 else [9]
        for i,n in enumerate(segs):
            yy=400+i*96; d.text((1190,yy),f"Method {chr(65+i)}",font=font(26),fill=MUTE)
            for j in range(n): d.rounded_rectangle([1190+j*34,yy+40,1190+j*34+26,yy+66],5,fill=(41,98,255) if j<n-3 else (20,26,44),outline=None if j<n-3 else (219,219,219))
            d.text((1190+n*34+16,yy+53),f"{n} trades, dropped" ,font=font(22),fill=DIM,anchor='lm')
        if k>=5: d.text((1190,700),"Every switch resets the count to zero.",font=font(32,'SemiBold'),fill=ORANGE)
        if k>=6: panel(d,[1190,780,1800,930],outline=BLUE); para(d,(1215,800),"Decide the sample size before you start. Judge only when you reach it.",30,WHITE,maxw=560)
    return im
S_N11=("N11",["A simulator","Sixty trades","And nothing here","The usual mistake","Every switch","So decide"],n11)
# ---- N12 recap
R12=["One market","One clean chart","Four phases, each with a test","A scoreboard with no dollar column","A one-page plan"]
def n12(k):
    im,d=base("The first year",kicker="Recap"); rows(d,R12,120,250,min(k,5),size=42,gap=84)
    if k>=6:
        panel(d,[1050,250,1800,560]); d.text((1080,280),"THE BOOKS BEHIND THIS VIDEO",font=font(22,'SemiBold'),fill=BLUE); d.text((1080,340),"Trading in the Zone",font=font(40,'SemiBold'),fill=WHITE); d.text((1080,392),"Mark Douglas",font=font(28),fill=MUTE)
        if k>=7: d.text((1080,450),"Market Wizards",font=font(40,'SemiBold'),fill=WHITE); d.text((1080,502),"Jack Schwager",font=font(28),fill=MUTE)
    if k>=8: panel(d,[1050,590,1800,760],outline=BLUE); d.text((1080,625),"The full written guide",font=font(28),fill=MUTE); d.text((1080,690),"mindoverticks.com",font=font(52,'SemiBold'),fill=ORANGE,anchor='lm')
    if k>=9: d.text((1050,790),"MindOverTicks earns a commission if you buy through our links.",font=font(24),fill=MUTE)
    if k>=10: d.text((120,880),"Next: who's on the other side of every trade?",font=font(44,'SemiBold'),fill=WHITE)
    return im
S_N12=("N12",["One market","One clean chart","Four phases","A scoreboard","And a one-page plan","Trading in the Zone","and Market Wizards","The full written guide","If you buy","Next time"],n12)
ALL={s[0]:s for s in (S_N01,S_N02,S_N03,S_N04,S_N05,S_N06,S_N07,S_N08,S_N09,S_N11,S_N12)}
def scene(key): k,ph,fn=ALL[key]; return Scene(wav(k),TXT[k],ph,fn)
if __name__=="__main__":
    tiles=[]
    for key in ALL:
        sc=scene(key); print(key,len(sc.cues),[round(c,1) for c in sc.cues],'frames',sc.n)
        for k in sorted(set([len(sc.cues)//2,len(sc.cues)])): tiles.append(cv2.resize(sc.img(k),(640,360)))
    while len(tiles)%4: tiles.append(np.zeros_like(tiles[0]))
    for j in range(0,len(tiles),12): cv2.imwrite(f'sc{j//12}.jpg',np.vstack([np.hstack(tiles[i:i+4]) for i in range(j,min(j+12,len(tiles)),4)]),[cv2.IMWRITE_JPEG_QUALITY,88])
