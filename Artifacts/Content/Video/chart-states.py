from PIL import Image, ImageDraw
src=Image.open('/home/claude/short4/room.png').convert('RGB')
W=(236,238,242); RED=(120,34,52)
blue=src.getpixel((533,400)); 
def base():
    im=src.copy(); d=ImageDraw.Draw(im)
    # pull the big candle's body back from its high, leaving an upper wick
    patch=im.crop((503,344,521,373)); im.paste(patch,(524,344))
    d.line([(533,345),(533,373)],fill=blue,width=2)
    return im,d
def move_tag(im,newy):
    tag=src.crop((604,343,658,359)); bg=src.getpixel((630,386))
    [im.putpixel((x,y),src.getpixel((x,386))) for x in range(604,659) for y in range(343,360)]
    im.paste(tag,(604,newy-8))
def hollow(d,x,o,c,hi,lo):
    d.line([(x+7,hi),(x+7,o)],fill=W,width=2); d.line([(x+7,c),(x+7,lo)],fill=W,width=2)
    d.rectangle([x,o,x+14,c],outline=W,width=2)
# S1: the big candle itself has pulled back from the high
im,d=base(); move_tag(im,373); im.save('room_S1.png')
# S2: it closed with the wick; two falling candles follow, each opening at the prior close
im,d=base()
hollow(d,547,373,399,368,403); d.rectangle([547,548,561,574],fill=RED)
hollow(d,567,399,424,396,428); d.rectangle([567,541,581,574],fill=RED)
move_tag(im,424); im.save('room_S2.png')
for n in ('S1','S2'):
    Image.open('room_%s.png'%n).crop((440,280,680,620)).resize((480,680),Image.LANCZOS).save('crop_%s.jpg'%n,quality=90)
a=Image.open('crop_S1.jpg'); b=Image.open('crop_S2.jpg'); s=Image.new('RGB',(960,680)); s.paste(a,(0,0)); s.paste(b,(480,0)); s.save('crops.jpg',quality=88)
