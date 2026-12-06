import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'nastroje'))
from engine import *
from kresby import *
from casy import kotvy
LANG=os.environ.get("LANG_V","cs")
SEG=json.load(open(os.path.join(HERE,"casovani.json")))[LANG]
AUD={"cs":"hlas-CZ","en":"voice-EN","es":"voz-ES","hi":"awaz-HI","pt":"voz-PT"}
T={"cs":dict(tool="Je AI jen nástroj?",part="Nebo už kus tvého myšlení?",title="Rozšířená mysl",desc=["Nástroj, se kterým pracuješ těsně,","se stává součástí myšlení."],paper="jako papír a tužka",
        brain="mozek",bdesc="víc spojů",model="model",mdesc="víc textu najednou",docs=["smlouva","kód","dokument"],all="Vidí všechno najednou.",head="i co v hlavě najednou neudržíš",
        you="Ty držíš:",items=["cíl","úsudek","zkušenost","odpovědnost"],big="Velký projekt",fade="Důležité věci se vytrácejí.",step="Zapracuje tvůj mozek.",chunk="stará, ale důležitá informace",dir="směr",
        pair="Nejlíp funguje dvojice.",m="model: šíře",y="ty: směr"),
   "en":dict(tool="Is AI just a tool?",part="Or part of your thinking?",title="The extended mind",desc=["A tool you work with closely","becomes part of how you think."],paper="like pen and paper",
        brain="brain",bdesc="more connections",model="model",mdesc="more text at once",docs=["contract","code","document"],all="It sees everything at once.",head="more than your head holds at once",
        you="You hold:",items=["the goal","judgment","experience","responsibility"],big="A big project",fade="Important things fade.",step="Your brain steps in.",chunk="old but important information",dir="course",
        pair="The pair works best.",m="model: breadth",y="you: direction"),
   "es":dict(tool="¿La IA es solo una herramienta?",part="¿O ya es parte de tu pensamiento?",title="La mente extendida",desc=["Una herramienta muy cercana","se vuelve parte de tu pensamiento."],paper="como el papel y el lápiz",
        brain="cerebro",bdesc="más conexiones",model="modelo",mdesc="más texto a la vez",docs=["contrato","código","documento"],all="Lo ve todo a la vez.",head="más de lo que cabe en tu cabeza",
        you="Tú tienes:",items=["el objetivo","el criterio","la experiencia","la responsabilidad"],big="Un proyecto grande",fade="Lo importante se pierde.",step="Entra tu cerebro.",chunk="un dato viejo pero importante",dir="rumbo",
        pair="La pareja funciona mejor.",m="modelo: amplitud",y="tú: dirección"),
   "hi":dict(tool="क्या AI सिर्फ़ एक औज़ार है?",part="या आपकी सोच का हिस्सा?",title="विस्तारित मन",desc=["करीबी औज़ार आपकी","सोच का हिस्सा बन जाता है।"],paper="जैसे कागज़ और कलम",
        brain="दिमाग",bdesc="ज़्यादा कनेक्शन",model="मॉडल",mdesc="एक साथ ज़्यादा टेक्स्ट",docs=["कॉन्ट्रैक्ट","कोड","दस्तावेज़"],all="वह सब कुछ एक साथ देखता है।",head="जो दिमाग में एक साथ नहीं रहता",
        you="आप संभालते हैं:",items=["लक्ष्य","समझ","अनुभव","ज़िम्मेदारी"],big="बड़ा प्रोजेक्ट",fade="ज़रूरी बातें छूटने लगती हैं।",step="आपका दिमाग काम करता है।",chunk="पुरानी लेकिन ज़रूरी जानकारी",dir="दिशा",
        pair="जोड़ी सबसे अच्छी है।",m="मॉडल: चौड़ाई",y="आप: दिशा"),
   "pt":dict(tool="A IA é só uma ferramenta?",part="Ou já faz parte do seu pensamento?",title="A mente estendida",desc=["Uma ferramenta usada de perto","vira parte do seu pensamento."],paper="como o papel e o lápis",
        brain="cérebro",bdesc="mais conexões",model="modelo",mdesc="mais texto de uma vez",docs=["contrato","código","documento"],all="Ele vê tudo de uma vez.",head="mais do que cabe na sua cabeça",
        you="Você cuida de:",items=["objetivo","julgamento","experiência","responsabilidade"],big="Um projeto grande",fade="Coisas importantes se perdem.",step="Entra o seu cérebro.",chunk="uma informação antiga, mas importante",dir="rumo",
        pair="A dupla funciona melhor.",m="modelo: amplitude",y="você: direção")}[LANG]
A={"cs":dict(part=(0,"myšlení"),title=(1,"rozšířená"),paper=(1,"papír"),brain=(2,"mozek"),model=(2,"zato"),d0=(3,"smlouvu"),d1=(3,"kód"),d2=(3,"dokument"),all=(3,"vidí"),head=(3,"hlavě"),
        i0=(4,"cíl"),i1=(4,"úsudek"),i2=(4,"zkušenost"),i3=(4,"odpovědnost"),fade=(5,"vytrácet"),chunk=(6,"vytáhne"),dir=(6,"směr"),m=(7,"model"),y=(7,"ty")),
   "en":dict(part=(0,"thinking"),title=(1,"extended"),paper=(1,"pen"),brain=(2,"brain"),model=(2,"but"),d0=(3,"contract"),d1=(3,"codebase"),d2=(3,"document"),all=(3,"sees"),head=(3,"head"),
        i0=(4,"goal"),i1=(4,"judgment"),i2=(4,"real-world"),i3=(4,"responsibility"),fade=(5,"fade"),chunk=(6,"pulls"),dir=(6,"course"),m=(7,"model"),y=(7,"you")),
   "es":dict(part=(0,"pensamiento"),title=(1,"mente"),paper=(1,"papel"),brain=(2,"cerebro"),model=(2,"pero"),d0=(3,"contrato"),d1=(3,"código"),d2=(3,"documento"),all=(3,"ve"),head=(3,"cabeza"),
        i0=(4,"objetivo"),i1=(4,"criterio"),i2=(4,"experiencia"),i3=(4,"responsabilidad"),fade=(5,"perderse"),chunk=(6,"rescata"),dir=(6,"rumbo"),m=(7,"modelo"),y=(7,"tú")),
   "hi":dict(part=(0,"सोच"),title=(1,"विस्तारित"),paper=(1,"कागज़"),brain=(2,"दिमाग"),model=(2,"लेकिन"),d0=(3,"कॉन्ट्रैक्ट"),d1=(3,"कोड"),d2=(3,"दस्तावेज़"),all=(3,"देखता"),head=(3,"दिमाग"),
        i0=(4,"लक्ष्य"),i1=(4,"समझ"),i2=(4,"अनुभव"),i3=(4,"ज़िम्मेदारी"),fade=(5,"छूटने"),chunk=(6,"निकालता"),dir=(6,"दिशा"),m=(7,"मॉडल"),y=(7,"आप")),
   "pt":dict(part=(0,"pensamento"),title=(1,"mente"),paper=(1,"papel"),brain=(2,"cérebro"),model=(2,"mas"),d0=(3,"contrato"),d1=(3,"código"),d2=(3,"documento"),all=(3,"vê"),head=(3,"cabeça"),
        i0=(4,"objetivo"),i1=(4,"julgamento"),i2=(4,"experiência"),i3=(4,"responsabilidade"),fade=(5,"perder"),chunk=(6,"resgata"),dir=(6,"rumo"),m=(7,"modelo"),y=(7,"você"))}[LANG]
K=kotvy(os.path.join(HERE,"..","zvuk",AUD[LANG]+".casy.json"),A)
D=durations(SEG)
AI="IA" if LANG in ("es","pt") else "AI"
import random
_R=random.Random(7); NET=[(_R.uniform(-1,1),_R.uniform(-1,1)) for _ in range(60)]; NET=[(x,y) for x,y in NET if x*x+y*y<0.95][:38]
def network(d,cx,cy,r,col,a,t=0):
    if a<=0: return
    pts=[(cx+x*r,cy+y*r*0.8) for x,y in NET]
    for i,p in enumerate(pts):
        for q in pts[i+1:]:
            if (p[0]-q[0])**2+(p[1]-q[1])**2<(r*0.42)**2: d.line([p,q],fill=mix(col,0.45*a),width=3)
    for i,p in enumerate(pts):
        g=0.6+0.4*math.sin(t*3+i); d.ellipse([p[0]-8,p[1]-8,p[0]+8,p[1]+8],fill=mix(col,a*g))
def chipai(d,cx,cy,s,a,col=MG):
    if a<=0: return
    d.rounded_rectangle([cx-s,cy-s,cx+s,cy+s],radius=int(s*0.3),fill=(col[0],col[1],col[2],int(70*a)),outline=mix(col,a),width=6)
    for k in (-0.5,0,0.5):
        for sx in (-1,1): d.line([(cx+sx*s,cy+k*s),(cx+sx*s*1.25,cy+k*s)],fill=mix(col,a),width=6)
    ctext(d,cy-s*0.42,AI,font("x",int(s*0.75)),WH,a,x=cx)
def s1(t):
    im,d=new()
    ctext(d,330,T["tool"],fit(d,T["tool"],"x",76),WH,fadein(t,0.1))
    a=fadein(t,0.3); p=fadein(t,K["part"]-0.3)
    gear(d,540-260*p,1000,120,GR,a*(1-0.4*p),rot=t*0.5)
    person(d,540+180*p,1150,190,CY,p); chipai(d,540+180*p,820,60,p)
    if p>0: d.line([(540-140*p,1000),(540+100*p,880)],fill=mix(CY,p),width=6)
    ctext(d,1500,T["part"],fit(d,T["part"],"x",70),CY,p)
    return im
def s2(t):
    im,d=new()
    ti=fadein(t,K["title"]-0.3)
    ctext(d,330,T["title"],fit(d,T["title"],"x",96),CY,ti)
    lines(d,520,T["desc"],fitl(d,T["desc"],"sb",54),WH,fadein(t,K["title"]+0.4))
    pa=fadein(t,K["paper"]-0.3)
    person(d,330,1300,150,CY,pa); doc(d,560,1060,260,330,WH,pa)
    if pa>0:
        d.line([(860,1080),(700,1330)],fill=mix(OR,pa),width=14); d.polygon([(700,1330),(690,1365),(718,1342)],fill=mix(WH,pa))
    ctext(d,1520,T["paper"],fit(d,T["paper"],"sb",56),GR,pa)
    return im
def s3(t):
    im,d=new()
    b=fadein(t,K["brain"]-0.3); m=fadein(t,K["model"]-0.3)
    network(d,290,820,220,CY,b,t); ctext(d,1070,T["brain"],fit(d,T["brain"],"x",64,440),CY,b,x=290); ctext(d,1160,T["bdesc"],fit(d,T["bdesc"],"sb",46,440),WH,b,x=290)
    chipai(d,790,640,70,m)
    for i in range(6): doc(d,700+i*8,740+i*40,180,130,MG,m*fadein(t,K["model"]+i*0.12),rot_lines=2)
    ctext(d,1070,T["model"],fit(d,T["model"],"x",64,440),MG,m,x=790); ctext(d,1160,T["mdesc"],fit(d,T["mdesc"],"sb",46,440),WH,m,x=790)
    return im
def s4(t):
    im,d=new()
    for i,x in enumerate((220,540,860)):
        a=fadein(t,K[f"d{i}"]-0.25); doc(d,x-120,420,240,300,WH,a)
        ctext(d,750,T["docs"][i],fit(d,T["docs"][i],"b",48,300),WH,a,x=x)
    al=fadein(t,K["all"]-0.3)
    if al>0: d.rounded_rectangle([80,390,1000,830],radius=30,outline=mix(MG,al),width=6)
    chipai(d,540,1000,70,al)
    ctext(d,1130,T["all"],fit(d,T["all"],"x",66),MG,al)
    h=fadein(t,K["head"]-0.3)
    person(d,540,1500,120,GR,h); ctext(d,1330,"?",font("x",90),OR,h,x=600+math.sin(t*4)*6)
    ctext(d,1700,T["head"],fit(d,T["head"],"sb",50),GR,h)
    return im
def s5(t):
    im,d=new()
    ctext(d,330,T["you"],fit(d,T["you"],"x",80),CY,fadein(t,0.1))
    person(d,540,760,170,CY,fadein(t,0.2))
    cols=[OR,CY,MG,WH]
    for i in range(4):
        a=fadein(t,K[f"i{i}"]-0.25); chip(d,540,1000+i*160,T["items"][i],fit(d,T["items"][i],"x",58,700),cols[i],a)
    return im
def s6(t):
    im,d=new()
    ctext(d,330,T["big"],fit(d,T["big"],"x",80),WH,fadein(t,0.1))
    f=ease((t-K["fade"]+0.6)/1.6)
    for i in range(18):
        x=150+(i%6)*156; y=560+(i//6)*250
        lost=(i*7)%5==0
        a=fadein(t,0.2+i*0.04)*(1-f*0.85 if lost else 1)
        doc(d,x-55,y,110,150,OR if lost else GR,a,rot_lines=3)
    chipai(d,540,1400,60,fadein(t,0.4))
    ctext(d,1580,T["fade"],fit(d,T["fade"],"x",64),OR,fadein(t,K["fade"]-0.3))
    return im
def s7(t):
    im,d=new()
    ctext(d,330,T["step"],fit(d,T["step"],"x",74),CY,fadein(t,0.1))
    network(d,540,700,200,CY,fadein(t,0.3),t)
    c=fadein(t,K["chunk"]-0.4); mv=ease((t-K["chunk"])/1.2)
    y=1500-500*mv
    chip(d,540,y,T["chunk"],fit(d,T["chunk"],"b",48,880),OR,c)
    di=fadein(t,K["dir"]-0.3)
    if di>0:
        d.line([(300,1650),(780,1650)],fill=mix(CY,di),width=12); d.polygon([(780,1620),(840,1650),(780,1680)],fill=mix(CY,di))
    ctext(d,1700,T["dir"],fit(d,T["dir"],"x",64,500),CY,di)
    return im
def s8(t):
    im,d=new()
    ctext(d,330,T["pair"],fit(d,T["pair"],"x",74),WH,fadein(t,0.1))
    m=fadein(t,K["m"]-0.3); y=fadein(t,K["y"]-0.3)
    chipai(d,300,900,110,m)
    for k in range(5): d.line([(300,1060),(300+(k-2)*90,1180)],fill=mix(MG,m*0.8),width=6)
    ctext(d,1250,T["m"],fit(d,T["m"],"x",52,460),MG,m,x=300)
    person(d,780,1000,160,CY,y)
    if y>0:
        d.line([(700,1180),(880,1180)],fill=mix(CY,y),width=10); d.polygon([(880,1155),(925,1180),(880,1205)],fill=mix(CY,y))
    ctext(d,1250,T["y"],fit(d,T["y"],"x",52,460),CY,y,x=780)
    if m>0 and y>0: d.line([(430,900),(620,900)],fill=mix(WH,min(m,y)*0.6),width=4)
    return im
SCENES=list(zip(D,[s1,s2,s3,s4,s5,s6,s7,s8]))
if __name__=="__main__":
    main(SCENES,LANG,HERE,[(i,D[i]-0.5) for i in range(8)])
