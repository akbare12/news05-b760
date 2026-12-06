from PIL import Image,ImageDraw,ImageFont
import math,random
W=1024;random.seed(760)
F="/usr/share/fonts/truetype/dejavu/"
def f(n,s): return ImageFont.truetype(F+n,s)
SER=lambda s:f("DejaVuSerif-Bold.ttf",s); SANS=lambda s:f("DejaVuSans-Bold.ttf",s); REG=lambda s:f("DejaVuSans.ttf",s)
img=Image.new("RGB",(W,W),(52,58,60));d=ImageDraw.Draw(img,"RGBA")
NAVY=(13,42,67);TEAL=(0,105,110);RED=(178,34,34);GOLD=(214,164,32);INK=(24,24,28);PAPER=(250,247,238)
def rr(x,y,a,b,r,fill,line=None,w=1): d.rounded_rectangle([x,y,a,b],r,fill=fill,outline=line,width=w)
def wrap(t,font,mw):
    words=t.split();lines=[];cur=""
    for wd in words:
        s=(cur+" "+wd).strip()
        if d.textlength(s,font=font)<=mw:cur=s
        else:lines.append(cur);cur=wd
    if cur:lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,mw=900,lh=None,maxl=9):
    lh=lh or int(font.size*1.18)
    for ln in wrap(t,font,mw)[:maxl]:
        d.text((x,y),ln,font=font,fill=fill);y+=lh
    return y
def pill(x,y,t,c):
    w=d.textlength(t,font=SANS(10))+14;rr(x,y,x+w,y+17,8,c);d.text((x+7,y+3),t,font=SANS(10),fill=(255,255,255));return x+w
def num(x,y,n,c=RED):
    d.ellipse([x,y,x+30,y+30],fill=c,outline=(255,255,255),width=2)
    t=str(n);d.text((x+15-d.textlength(t,font=SANS(15))/2,y+6),t,font=SANS(15),fill=(255,255,255))
# masthead dark teal-navy
d.rectangle([0,0,W,96],fill=(8,70,72));d.rectangle([0,96,W,118],fill=RED)
d.text((18,8),"THE WORLD IN ONE PAGE",font=SER(34),fill=(255,255,255))
d.text((18,50),"Saturday 5 December 2026",font=SER(27),fill=GOLD)
d.text((760,16),"NEWS-IMAGE",font=SANS(17),fill=(255,255,255));d.text((760,42),"30 STORIES - 13 PICTURED",font=SANS(13),fill=(190,230,220))
d.text((18,99),"GAMBIA VOTES  -  RIYADH MISSILE DOWNED  -  FORT HOOD EXECUTION SET  -  KYIV BARRAGE  -  BITCOIN BELOW $50K",font=SANS(13),fill=(255,255,255))
# scene painters
def scene(x,y,a,b,kind):
    global d
    base=d;tmp=Image.new("RGB",(int(a-x),int(b-y)),(255,255,255));d=ImageDraw.Draw(tmp,"RGBA")
    ox,oy=x,y;x,y,a,b=0,0,int(a-x),int(b-y)
    sky={"ballot":(250,205,110),"missile":(35,55,95),"fort":(210,190,150),"jet":(120,190,225),"kyiv":(45,50,80),"fire":(70,40,35),"mine":(150,130,105),"btc":(25,30,55),"power":(60,70,95),"doha":(240,200,140),"tanker":(90,160,200),"sarov":(170,200,215),"waltz":(200,210,225)}[kind]
    d.rectangle([x,y,a,b],fill=sky)
    for i in range(26):
        px=x+random.randint(4,int(a-x-6));py=y+random.randint(4,int(b-y-6));d.ellipse([px,py,px+3,py+3],fill=(255,255,255,90))
    gy=b-18;d.rectangle([x,gy,a,b],fill=(60,55,48))
    cx=(x+a)//2
    if kind=="ballot":
        rr(cx-42,gy-58,cx+42,gy,6,(250,250,245));d.rectangle([cx-30,gy-66,cx+30,gy-56],fill=TEAL)
        for i,c in enumerate([RED,GOLD,TEAL,(90,60,160)]): d.ellipse([cx-58+i*30,gy-92,cx-36+i*30,gy-70],fill=c,outline=(255,255,255),width=2)
    elif kind=="missile":
        for i in range(6): d.rectangle([x+8+i*((a-x)//6),gy-34-(i%3)*16,x+26+i*((a-x)//6),gy],fill=(20,25,40))
        d.line([x+20,y+16,cx,gy-70],fill=GOLD,width=4);d.ellipse([cx-16,gy-88,cx+16,gy-56],fill=(255,150,40));d.ellipse([cx-8,gy-80,cx+8,gy-64],fill=(255,230,150))
    elif kind=="fort":
        d.rectangle([cx-62,gy-62,cx+62,gy],fill=(150,125,95));d.polygon([(cx-70,gy-62),(cx,gy-96),(cx+70,gy-62)],fill=(110,60,45))
        for i in range(4): d.rectangle([cx-48+i*28,gy-48,cx-34+i*28,gy-28],fill=(255,225,150))
        d.rectangle([cx-10,gy-34,cx+10,gy],fill=(70,45,30))
    elif kind in("jet","tanker"):
        d.polygon([(x+18,(y+b)//2),(a-24,(y+b)//2-14),(a-8,(y+b)//2),(a-24,(y+b)//2+14)],fill=(235,240,245),outline=INK)
        d.polygon([(cx-8,(y+b)//2),(cx+16,(y+b)//2-30),(cx+30,(y+b)//2)],fill=RED)
        for i in range(5): d.arc([x+10+i*38,b-34,x+52+i*38,b-6],180,360,fill=(255,255,255),width=3)
    elif kind in("kyiv","fire","power"):
        for i in range(7):
            bx=x+6+i*((a-x)//7);bh=30+(i*17)%52;d.rectangle([bx,gy-bh,bx+22,gy],fill=(25,28,42))
            for j in range(3): d.rectangle([bx+4,gy-bh+6+j*13,bx+9,gy-bh+11+j*13],fill=GOLD if (i+j)%2 else (90,90,100))
        d.ellipse([cx-20,y+12,cx+20,y+52],fill=(255,140,40));d.polygon([(cx,y+4),(cx-12,y+40),(cx+14,y+40)],fill=(255,210,90))
    elif kind=="mine":
        d.polygon([(x,gy),(cx-30,y+22),(cx+20,gy)],fill=(120,100,80));d.polygon([(cx-10,gy),(cx+48,y+34),(a,gy)],fill=(100,85,70))
        d.rectangle([cx-16,gy-34,cx+16,gy],fill=(35,30,28));d.line([x+14,gy-8,a-14,gy-8],fill=GOLD,width=3)
    elif kind=="btc":
        d.ellipse([cx-34,y+16,cx+34,y+84],fill=GOLD,outline=(255,255,255),width=3)
        d.text((cx-11,y+28),"B",font=SER(42),fill=(90,60,0))
        pts=[(x+14,gy-44),(x+52,gy-30),(x+88,gy-52),(a-18,gy-14)];d.line(pts,fill=RED,width=5)
    elif kind=="doha":
        for i,h in enumerate([58,84,66,44]):
            bx=cx-66+i*36;d.rectangle([bx,gy-h,bx+26,gy],fill=(235,225,205),outline=(160,140,110));d.polygon([(bx,gy-h),(bx+13,gy-h-16),(bx+26,gy-h)],fill=TEAL)
    elif kind=="sarov":
        d.ellipse([cx-30,y+18,cx+30,y+78],fill=(240,248,250),outline=TEAL,width=3)
        d.text((cx-8,y+34),"!",font=SANS(34),fill=TEAL)
        for i in range(4): d.rectangle([x+12+i*44,gy-30,x+38+i*44,gy],fill=(120,140,150))
    else:
        rr(cx-52,y+16,cx+52,gy,6,(250,250,248));d.rectangle([cx-52,y+16,cx+52,y+38],fill=NAVY)
        d.ellipse([cx-16,y+46,cx+16,y+78],fill=(235,190,150));d.polygon([(cx-24,gy),(cx,gy-30),(cx+24,gy)],fill=NAVY)
    d=base;img.paste(tmp,(ox,oy))
heroes=[
(1,"AFRICA - ELECTION","Gambia votes: Barrow seeks a third term","1.15M voters choose among 7 candidates, dropping marbles into drums.","WHY: a rare marble ballot tests West African democracy.","ballot","CONFIRMED",TEAL),
(2,"SAUDI - DEFENCE","Houthi missile downed over Riyadh","Intercepted for a 3rd night; Farasan pier hit, limited damage.","WHY: Gulf air defences face a sustained campaign.","missile","REPORTED",RED),
(3,"USA - MILITARY JUSTICE","Fort Hood: Hasan execution set 1pm CST","Firing squad scheduled; first US military execution since 1961. He killed 13 in 2009.","WHY: a 17-year case reaches its scheduled end.","fort","CONFIRMED",NAVY)]
for i,(n,kick,head,body,why,kind,lab,c) in enumerate(heroes):
    x=14+i*336;rr(x,126,x+324,352,10,PAPER,(200,190,170))
    scene(x+8,134,x+316,238,kind);num(x+14,140,n,c)
    d.text((x+52,142),kick,font=SANS(11),fill=c);pill(x+228,140,lab,c)
    y=text(x+12,244,head,SER(20),INK,300,23,2)
    y=text(x+12,y+2,body,REG(13),INK,300,16,2)
    text(x+12,326,why,SANS(11),c,300,14,2)
# KPI strip
rr(14,360,1010,412,8,(120,20,20))
kpis=[("1.15M","Gambia voters"),("4","killed Kyiv/Kaniv"),("123","drones overnight"),("26","dead Fujian fire"),("5+~30","Reko Diq toll/hostages"),("1961","last US mil. execution"),("3rd","night over Riyadh")]
for i,(v,l) in enumerate(kpis):
    x=26+i*141;d.text((x,366),v,font=SER(23),fill=GOLD);text(x,394,l,SANS(10),(220,235,240),132,12,1)
    if i:d.line([x-8,368,x-8,404],fill=(90,120,150),width=1)
cards=[
(4,"HORMUZ - AIR","US F-16 down off Oman","Pilot ejected, rescued by drone boat. Cause disputed.","jet","CLAIM"),
(5,"UKRAINE - WAR","Russian barrage hits Kyiv + Kaniv","123 drones, 25 cruise missiles; 4 killed overnight.","kyiv","CONFIRMED"),
(6,"CHINA - DISASTER","Fujian tunnel truck fire kills 26","Deadly blaze inside tunnel traps vehicles.","fire","CONFIRMED"),
(7,"PAKISTAN - ATTACK","Reko Diq mine attack","5 killed, ~24-30 hostages incl. foreigners; 950+ secured.","mine","REPORTED"),
(8,"MARKETS - CRYPTO","Bitcoin below $50k","~$41-45k intraday on quantum/AI encryption fears.","btc","REPORTED"),
(9,"UKRAINE - ENERGY","All-day power cuts","Grid strikes leave cities dark for hours.","power","CONFIRMED"),
(10,"QATAR - DIPLOMACY","Doha Forum opens","Iran/US stalemate; Araghchi attends.","doha","REPORTED"),
(11,"UAE - SHIPPING","Tankers hit off Fujairah","Fires reported near Hormuz shipping lanes.","tanker","REPORTED"),
(12,"RUSSIA - INCIDENT","Sarov explosion, 5 dead","Radiation reported normal after blast.","sarov","REPORTED"),
(13,"USA - WHITE HOUSE","Waltz named press secretary","New face for White House briefings.","waltz","REPORTED")]
for i,(n,kick,head,body,kind,lab) in enumerate(cards):
    x=14+(i%5)*200;y=420+(i//5)*128
    rr(x,y,x+192,y+120,8,(30,38,48),(90,110,130));scene(x+6,y+6,x+86,y+62,kind);num(x+10,y+10,n,TEAL if i%2 else RED)
    d.text((x+92,y+8),kick,font=SANS(9),fill=GOLD);pill(x+92,y+24,lab,RED if lab=="CLAIM" else TEAL)
    yy=text(x+10,y+66,head,SANS(13),(250,248,240),174,15,2);text(x+10,yy,body,REG(11),(205,215,225),174,13,2)
# bottom: map left, ALSO light right
rr(14,682,502,968,10,(225,238,242),(160,190,200))
d.text((26,690),"WHERE IT HAPPENED - pins match story numbers",font=SANS(13),fill=NAVY)
# stylised continents as dot clusters
random.seed(42)
blobs=[(70,760,120,70),(150,860,70,70),(275,745,95,55),(300,825,80,85),(405,745,110,70),(430,855,70,45)]
for bx,by,bw,bh in blobs:
    for _ in range(170):
        px=bx+random.gauss(0,bw/3.4);py=by+random.gauss(0,bh/3.4)
        if 22<px<494 and 716<py<918:d.ellipse([px,py,px+4,py+4],fill=(120,165,140))
pins=[(1,238,838),(2,330,790),(3,105,775),(4,365,800),(5,300,748),(6,452,792),(7,392,788),(9,292,760),(10,345,805),(11,372,812),(12,340,730)]
for n,px,py in pins:
    d.ellipse([px-11,py-11,px+11,py+11],fill=RED,outline=(255,255,255),width=2)
    t=str(n);d.text((px-d.textlength(t,font=SANS(11))/2,py-7),t,font=SANS(11),fill=(255,255,255))
text(26,922,"Map is schematic. Pins: 1 Gambia 2 Riyadh 3 Fort Hood 4 Hormuz 5/9 Ukraine 6 Fujian 7 Reko Diq 10 Doha 11 Fujairah 12 Sarov.",REG(11),INK,462,14,3)
rr(514,682,1010,968,10,(255,252,242),(205,195,175))
d.text((526,690),"ALSO TODAY",font=SER(19),fill=NAVY);pill(880,690,"14-30",RED)
also=[(14,"Hezbollah: Qassem launches protest campaign","REPORTED"),(15,"Artex hack: China-linked claim, Beijing denies","CLAIM"),(16,"Kaniv dam hit, traffic closed","CLAIM"),(17,"Iran claims friendly fire in F-16 loss","CLAIM"),(18,"US belief: SAM may have downed F-16","CLAIM"),(19,"Farasan pier: limited damage reported","REPORTED"),(20,"Reko Diq hostages include foreigners","REPORTED"),(21,"950+ secured at Reko Diq mine site","REPORTED"),(22,"Quantum/AI fears cited in Bitcoin slide","REPORTED"),(23,"Araghchi at Doha amid Iran/US stalemate","REPORTED"),(24,"Sarov radiation readings normal","REPORTED"),(25,"Gambia marbles: drums for 7 candidates","CONFIRMED"),(26,"25 cruise missiles in overnight barrage","CONFIRMED"),(27,"Drone boat rescues ejected F-16 pilot","REPORTED"),(28,"Bolton 6 months prison - 4 Dec final","DATE CHECK"),(29,"US jobs -6,000 in Nov - 4 Dec final","DATE CHECK"),(30,"Tunisia migrants 23 dead - 4 Dec final","DATE CHECK")]
y=718
for n,t,lab in also:
    d.ellipse([526,y,546,y+20],fill=NAVY);s=str(n);d.text((536-d.textlength(s,font=SANS(10))/2,y+4),s,font=SANS(10),fill=(255,255,255))
    d.text((552,y+3),t,font=REG(12),fill=INK);d.text((552+d.textlength(t,font=REG(12))+6,y+4),lab,font=SANS(8),fill=RED if lab in("CLAIM","DATE CHECK") else TEAL)
    y+=14.6
# date check + footer
rr(514,972,1010,1006,6,(255,240,210),(214,164,32))
text(524,976,"DATE CHECK: Bolton / US jobs / Tunisia are 4 Dec finals, left out of leads. Hormuz cause + Kaniv dam = CLAIM.",SANS(11),INK,478,13,2)
d.rectangle([0,1010,W,1024],fill=NAVY)
d.text((14,1012),"Sources: wire + aggregator reports, 5 Dec 2026. Labels: CONFIRMED / REPORTED / CLAIM / DATE CHECK. Scheduled events are not claimed as done.",font=SANS(10),fill=(255,255,255))
# swap bottom panels: ALSO left, map right (macro geometry variant)
left=img.crop((14,682,502,968));right=img.crop((514,682,1010,968))
img.paste(right.resize((488,286)),(14,682));img.paste(left.resize((496,286)),(514,682))
h1=img.crop((14,126,338,352));h3=img.crop((686,126,1010,352))
img.paste(h3,(14,126));img.paste(h1,(686,126))
img.save("entry.png");print("saved",img.size)
