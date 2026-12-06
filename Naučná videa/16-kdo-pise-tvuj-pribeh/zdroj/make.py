import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'nastroje'))
from engine import *
from kresby import *
from casy import kotvy
LANG=os.environ.get("LANG_V","cs")
SEG=json.load(open(os.path.join(HERE,"casovani.json")))[LANG]
AUD={"cs":"hlas-CZ","en":"voice-EN","es":"voz-ES","hi":"awaz-HI","pt":"voz-PT"}
T={"cs":dict(tell="Každý si o sobě vypráví příběh.",q=["Kdo jsem","Odkud jdu","Kam mířím"],good="Dobrý marketing příběh hledá.",ch="kapitola",prod="produkt",
        drill="vrtačka",hole="díra ve zdi",buy=["Nekupuješ vrtačku.","Kupuješ díru ve zdi."],worse="Horší marketing příběh vyrobí.",prob="problém",sol="řešení",
        read=["AI přečte miliony","příběhů naráz."],each="A každému vypráví ten jeho.",me="Píšu svůj příběh já?",other="Nebo mi ho někdo vypráví?"),
   "en":dict(tell="Each of us tells ourselves a story.",q=["Who I am","Where I come from","Where I'm headed"],good="Good marketing looks for that story.",ch="chapter",prod="product",
        drill="drill",hole="hole in the wall",buy=["You're not buying a drill.","You're buying a hole in the wall."],worse="Worse marketing makes one up.",prob="problem",sol="solution",
        read=["AI can read millions","of stories at once."],each="And tell each person their own.",me="Am I writing my story?",other="Or is someone telling it to me?"),
   "es":dict(tell="Cada uno se cuenta una historia.",q=["Quién soy","De dónde vengo","A dónde voy"],good="El buen marketing busca esa historia.",ch="capítulo",prod="producto",
        drill="taladro",hole="agujero en la pared",buy=["No compras un taladro.","Compras un agujero en la pared."],worse="El mal marketing la fabrica.",prob="problema",sol="solución",
        read=["La IA puede leer millones","de historias a la vez."],each="Y contarle a cada quien la suya.",me="¿Estoy escribiendo yo mi historia?",other="¿O alguien me la está contando?"),
   "hi":dict(tell="हम सब अपनी एक कहानी सुनाते हैं।",q=["मैं कौन हूँ","कहाँ से आया हूँ","कहाँ जा रहा हूँ"],good="अच्छी मार्केटिंग कहानी ढूँढती है।",ch="अध्याय",prod="प्रोडक्ट",
        drill="ड्रिल",hole="दीवार में छेद",buy=["आप ड्रिल नहीं खरीदते।","आप दीवार में छेद खरीदते हैं।"],worse="खराब मार्केटिंग कहानी गढ़ती है।",prob="समस्या",sol="समाधान",
        read=["AI एक साथ लाखों","कहानियाँ पढ़ सकता है।"],each="और हर किसी को उसकी अपनी।",me="क्या मेरी कहानी मैं लिख रहा हूँ?",other="या कोई और मुझे सुना रहा है?"),
   "pt":dict(tell="Cada um conta uma história sobre si.",q=["Quem eu sou","De onde venho","Para onde vou"],good="O bom marketing procura essa história.",ch="capítulo",prod="produto",
        drill="furadeira",hole="furo na parede",buy=["Você não compra uma furadeira.","Compra um furo na parede."],worse="O mau marketing fabrica a história.",prob="problema",sol="solução",
        read=["A IA lê milhões de","histórias de uma vez."],each="E conta para cada um a sua.",me="Sou eu que escrevo a minha história?",other="Ou alguém está contando ela para mim?")}[LANG]
A={"cs":dict(q0=(0,"kdo"),q1=(0,"odkud"),q2=(0,"kam"),ch=(1,"kapitolu"),drill=(2,"vrtačku"),hole=(2,"díru"),prob=(3,"problém"),sol=(3,"řešení"),mil=(4,"miliony"),each=(4,"každému"),me=(5,"píšu"),other=(5,"nebo")),
   "en":dict(q0=(0,"who"),q1=(0,"come"),q2=(0,"headed"),ch=(1,"chapter"),drill=(2,"drill"),hole=(2,"hole"),prob=(3,"problem"),sol=(3,"solution"),mil=(4,"millions"),each=(4,"each"),me=(5,"writing"),other=(5,"someone")),
   "es":dict(q0=(0,"quién"),q1=(0,"vengo"),q2=(0,"voy"),ch=(1,"capítulo"),drill=(2,"taladro"),hole=(2,"agujero"),prob=(3,"problema"),sol=(3,"solución"),mil=(4,"millones"),each=(4,"cada"),me=(5,"escribiendo"),other=(5,"alguien")),
   "hi":dict(q0=(0,"कौन"),q1=(0,"आया"),q2=(0,"जा"),ch=(1,"अध्याय"),drill=(2,"ड्रिल"),hole=(2,"छेद"),prob=(3,"समस्या"),sol=(3,"समाधान"),mil=(4,"लाखों"),each=(4,"हर"),me=(5,"लिख"),other=(5,"कोई")),
   "pt":dict(q0=(0,"quem"),q1=(0,"venho"),q2=(0,"vou"),ch=(1,"capítulo"),drill=(2,"furadeira"),hole=(2,"furo"),prob=(3,"problema"),sol=(3,"solução"),mil=(4,"milhões"),each=(4,"cada"),me=(5,"escrevo"),other=(5,"alguém"))}[LANG]
K=kotvy(os.path.join(HERE,"..","zvuk",AUD[LANG]+".casy.json"),A)
D=durations(SEG)
AI="IA" if LANG in ("es","pt") else "AI"
def book(d,cx,cy,w,h,col,a):
    if a<=0: return
    for sx in (-1,1):
        d.polygon([(cx,cy),(cx+sx*w/2,cy-18),(cx+sx*w/2,cy+h-18),(cx,cy+h)],fill=(26,30,52,int(230*a)),outline=mix(col,a))
        for i in range(5):
            y=cy+30+i*h/7; d.line([(cx+sx*30,y),(cx+sx*(w/2-30),y-14)],fill=mix(GR,0.5*a),width=4)
def drill(d,cx,cy,s,col,a):
    """Vrták (spirálový bit) – svisle, špičkou dolů."""
    if a<=0: return
    w=s*0.28; top=cy-s; bot_=cy+s*0.75
    d.rectangle([cx-w*0.7,top-s*0.35,cx+w*0.7,top],fill=mix(GR,a))
    d.rectangle([cx-w,top,cx+w,bot_],fill=mix(col,a))
    n=7
    for i in range(n):
        y=top+i*(bot_-top)/n
        d.line([(cx-w,y+(bot_-top)/n*0.8),(cx+w,y)],fill=(20,22,40,int(255*a)),width=6)
    d.polygon([(cx-w,bot_),(cx+w,bot_),(cx,bot_+s*0.4)],fill=mix(col,a))
def s1(t):
    im,d=new()
    ctext(d,330,T["tell"],fit(d,T["tell"],"x",66),WH,fadein(t,0.1))
    person(d,540,820,170,CY,fadein(t,0.2))
    for i in range(3):
        a=fadein(t,K[f"q{i}"]-0.25); chip(d,540,1060+i*170,T["q"][i],fit(d,T["q"][i],"x",58,760),[CY,MG,OR][i],a)
    return im
def s2(t):
    im,d=new()
    ctext(d,330,T["good"],fit(d,T["good"],"x",66),WH,fadein(t,0.1))
    a=fadein(t,0.3); book(d,540,620,760,420,WH,a)
    c=fadein(t,K["ch"]-0.9); mv=ease((t-K["ch"]+0.9)/1.0)
    chip(d,540,1500-700*mv,T["prod"],fit(d,T["prod"],"x",54,500),OR,c)
    ctext(d,1140,T["ch"],fit(d,T["ch"],"x",60,600),OR,fadein(t,K["ch"]-0.1))
    return im
def s3(t):
    im,d=new()
    dr=fadein(t,K["drill"]-0.3); ho=fadein(t,K["hole"]-0.3)
    lines(d,330,T["buy"],fitl(d,T["buy"],"x",62),WH,fadein(t,0.1))
    drill(d,300,800,150,GR,dr); cross(d,300,820,120,RD,ho*0.9,14)
    ctext(d,1040,T["drill"],fit(d,T["drill"],"b",54,420),GR,dr,x=300)
    if ho>0:
        d.rectangle([620,640,960,1000],fill=(60,56,70,int(200*ho)),outline=mix(GR,ho),width=4)
        d.ellipse([740,770,840,870],fill=(10,10,18,int(255*ho)),outline=mix(OR,ho),width=6)
    check(d,790,1110,40,CY,ho,12)
    ctext(d,1200,T["hole"],fit(d,T["hole"],"b",54,460),CY,ho,x=790)
    return im
def s4(t):
    im,d=new()
    ctext(d,330,T["worse"],fit(d,T["worse"],"x",66),OR,fadein(t,0.1))
    p=fadein(t,K["prob"]-0.25); s=fadein(t,K["sol"]-0.25)
    chip(d,540,700,T["prob"]+"!",fit(d,T["prob"]+"!","x",70,700),RD,p)
    if s>0:
        d.line([(540,850),(540,1020)],fill=mix(WH,s),width=8); d.polygon([(510,1020),(540,1070),(570,1020)],fill=mix(WH,s))
    chip(d,540,1110,T["sol"],fit(d,T["sol"],"x",70,700),CY,s)
    ctext(d,1300,"$ $ $",font("x",80),OR,fadein(t,K["sol"]+0.4))
    return im
def s5(t):
    im,d=new()
    lines(d,330,T["read"],fitl(d,T["read"],"x",70),WH,fadein(t,0.1))
    m=fadein(t,K["mil"]-0.3)
    for i in range(40):
        x=120+(i%10)*94; y=600+(i//10)*80
        ph=(t*0.6+i*0.037)%1
        aa=m*(1-ph)
        d.rounded_rectangle([x,y+ph*260,x+60,y+ph*260+44],radius=6,outline=mix(GR,aa),width=3)
    e=fadein(t,K["each"]-0.3)
    d.rounded_rectangle([440,1000,640,1200],radius=50,fill=(MG[0],MG[1],MG[2],int(70*m)),outline=mix(MG,m),width=6); ctext(d,1055,AI,font("x",80),WH,m,x=540)
    for k,x in enumerate((200,540,880)):
        person(d,x,1560,90,CY,e); bubble(d,x-90,1300,180,90,OR,e*fadein(t,K["each"]+k*0.2),tail="l")
    ctext(d,1720,T["each"],fit(d,T["each"],"sb",54),CY,e)
    return im
def s6(t):
    im,d=new()
    a=fadein(t,K["me"]-0.3); o=fadein(t,K["other"]-0.3)
    person(d,540,820,180,CY,a)
    if a>0: d.line([(700,900),(820,700)],fill=mix(OR,a),width=14)
    ctext(d,1100,T["me"],fit(d,T["me"],"x",68),CY,a)
    ctext(d,1300,T["other"],fit(d,T["other"],"x",68),OR,o)
    bot(d,540,1600,90,MG,o)
    return im
SCENES=list(zip(D,[s1,s2,s3,s4,s5,s6]))
if __name__=="__main__":
    main(SCENES,LANG,HERE,[(i,D[i]-0.5) for i in range(6)])
