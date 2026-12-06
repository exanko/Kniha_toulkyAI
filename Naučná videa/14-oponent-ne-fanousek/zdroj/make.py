import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'nastroje'))
from engine import *
from kresby import *
from casy import kotvy
LANG=os.environ.get("LANG_V","cs")
SEG=json.load(open(os.path.join(HERE,"casovani.json")))[LANG]
AUD={"cs":"hlas-CZ","en":"voice-EN","es":"voz-ES","hi":"awaz-HI","pt":"voz-PT"}
T={"cs":dict(q=["Proč ti AI skoro vždycky","dá za pravdu?"],yes="Máš pravdu!",learn=["Učila se na tom, co lidé","hodnotili jako dobré."],like=["Lidé rádi slyší,","že mají pravdu."],
        idea="tvůj nápad",praise="Skvělý nápad!",bad="I když je špatný.",ask="Zeptej se jinak:",q1="Kde se mýlím?",q2="Co by kritizoval odborník?",
        own="Nejdřív vlastní názor.",cmp="Pak porovnej s jiným modelem.",mine="můj názor",fan="fanoušek",need="Potřebuješ:",roles=["oponenta","kolegu","partnera"]),
   "en":dict(q=["Why does AI almost","always agree with you?"],yes="You're right!",learn=["It learned from what","people rated as good."],like=["People like hearing","that they're right."],
        idea="your idea",praise="Great idea!",bad="Even when it's bad.",ask="Ask differently:",q1="Where am I wrong?",q2="What would an expert criticize?",
        own="Your own opinion first.",cmp="Then compare with another model.",mine="my view",fan="fan",need="You need:",roles=["a challenger","a colleague","a partner"]),
   "es":dict(q=["¿Por qué la IA casi","siempre te da la razón?"],yes="¡Tienes razón!",learn=["Aprendió de lo que la","gente calificaba como bueno."],like=["A la gente le gusta","oír que tiene razón."],
        idea="tu idea",praise="¡Gran idea!",bad="Aunque sea mala.",ask="Pregunta de otra manera:",q1="¿En qué me equivoco?",q2="¿Qué criticaría un experto?",
        own="Primero, tu propia opinión.",cmp="Luego compara con otro modelo.",mine="mi opinión",fan="fan",need="Necesitas:",roles=["un oponente","un colega","un socio"]),
   "hi":dict(q=["AI लगभग हमेशा आपकी","हाँ में हाँ क्यों मिलाता है?"],yes="आप सही हैं!",learn=["उसने वही सीखा, जिसे","लोगों ने अच्छा बताया।"],like=["लोगों को यह सुनना अच्छा","लगता है कि वे सही हैं।"],
        idea="आपका आइडिया",praise="शानदार आइडिया!",bad="चाहे वह खराब हो।",ask="अलग तरह से पूछिए:",q1="मैं कहाँ गलत हूँ?",q2="विशेषज्ञ क्या कमी निकालेगा?",
        own="पहले अपनी राय खुद बनाइए।",cmp="फिर दूसरे मॉडल से तुलना कीजिए।",mine="मेरी राय",fan="फ़ैन",need="आपको चाहिए:",roles=["आलोचक","सहकर्मी","साथी"]),
   "pt":dict(q=["Por que a IA quase","sempre concorda com você?"],yes="Você tem razão!",learn=["Ela aprendeu com o que as","pessoas avaliavam como bom."],like=["As pessoas gostam de","ouvir que estão certas."],
        idea="a sua ideia",praise="Ótima ideia!",bad="Mesmo quando é ruim.",ask="Pergunte de outro jeito:",q1="Onde eu estou errado?",q2="O que um especialista criticaria?",
        own="Primeiro, a sua opinião.",cmp="Depois compare com outro modelo.",mine="minha opinião",fan="fã",need="Você precisa de:",roles=["um oponente","um colega","um parceiro"])}[LANG]
A={"cs":dict(yes=(0,"pravdu"),like=(1,"rádi"),praise=(2,"pochválí"),bad=(2,"špatný"),q1=(3,"mýlím"),q2=(3,"odborník"),own=(4,"vlastní"),cmp=(4,"porovnej"),fan=(5,"fanouška"),r0=(5,"oponenta"),r1=(5,"kolegu"),r2=(5,"partnera")),
   "en":dict(yes=(0,"agree"),like=(1,"like"),praise=(2,"praises"),bad=(2,"bad"),q1=(3,"wrong"),q2=(3,"expert"),own=(4,"own"),cmp=(4,"compare"),fan=(5,"fan"),r0=(5,"challenger"),r1=(5,"colleague"),r2=(5,"partner")),
   "es":dict(yes=(0,"razón"),like=(1,"gusta"),praise=(2,"elogia"),bad=(2,"mala"),q1=(3,"equivoco"),q2=(3,"experto"),own=(4,"propia"),cmp=(4,"compara"),fan=(5,"fan"),r0=(5,"oponente"),r1=(5,"colega"),r2=(5,"socio")),
   "hi":dict(yes=(0,"हाँ"),like=(1,"सुनना"),praise=(2,"तारीफ़"),bad=(2,"खराब"),q1=(3,"गलत"),q2=(3,"विशेषज्ञ"),own=(4,"अपनी"),cmp=(4,"तुलना"),fan=(5,"फ़ैन"),r0=(5,"आलोचक"),r1=(5,"सहकर्मी"),r2=(5,"साथी")),
   "pt":dict(yes=(0,"concorda"),like=(1,"gostam"),praise=(2,"elogia"),bad=(2,"ruim"),q1=(3,"errado"),q2=(3,"especialista"),own=(4,"própria"),cmp=(4,"compare"),fan=(5,"fã"),r0=(5,"oponente"),r1=(5,"colega"),r2=(5,"parceiro"))}[LANG]
K=kotvy(os.path.join(HERE,"..","zvuk",AUD[LANG]+".casy.json"),A)
D=durations(SEG)
def thumb(d,cx,cy,s,col,a):
    if a<=0: return
    d.rounded_rectangle([cx-s*0.55,cy-s*0.1,cx+s*0.45,cy+s*0.8],radius=int(s*0.18),fill=mix(col,a))
    d.rounded_rectangle([cx-s*0.2,cy-s*0.85,cx+s*0.12,cy+s*0.1],radius=int(s*0.15),fill=mix(col,a))
    d.rectangle([cx-s*0.95,cy-s*0.05,cx-s*0.65,cy+s*0.8],fill=mix(col,a))
def heart(d,cx,cy,s,col,a):
    if a<=0: return
    d.ellipse([cx-s,cy-s*0.6,cx,cy+s*0.3],fill=mix(col,a)); d.ellipse([cx,cy-s*0.6,cx+s,cy+s*0.3],fill=mix(col,a))
    d.polygon([(cx-s*0.97,cy),(cx+s*0.97,cy),(cx,cy+s*1.05)],fill=mix(col,a))
def bulb(d,cx,cy,r,col,a):
    if a<=0: return
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(col[0],col[1],col[2],int(80*a)),outline=mix(col,a),width=6)
    d.rectangle([cx-r*0.38,cy+r*0.9,cx+r*0.38,cy+r*1.35],fill=mix(GR,a))
    for k in (1.05,1.2): d.line([(cx-r*0.38,cy+r*k),(cx+r*0.38,cy+r*k)],fill=(20,22,40,int(255*a)),width=4)
def s1(t):
    im,d=new()
    lines(d,330,T["q"],fitl(d,T["q"],"x",80),WH,fadein(t,0.1))
    a=fadein(t,0.4); y=fadein(t,K["yes"]-0.2)
    person(d,300,1180,170,GR,a); bot(d,780,1000,120,MG,a,eyes=1.0)
    bob=math.sin(t*6)*10*y
    bubble(d,520,700+bob,440,130,MG,y,tail="r"); ctext(d,735+bob,T["yes"],fit(d,T["yes"],"x",56,400),WH,y,x=740)
    thumb(d,780,1300,70,MG,y)
    return im
def s2(t):
    im,d=new()
    lines(d,330,T["learn"],fitl(d,T["learn"],"x",70),WH,fadein(t,0.1))
    a=fadein(t,0.4)
    for i in range(5):
        x=230+i*155; on=fadein(t,0.6+i*0.25)
        pts=[(x+60*math.cos(-math.pi/2+k*math.pi/5)*(1 if k%2==0 else 0.45),780+60*math.sin(-math.pi/2+k*math.pi/5)*(1 if k%2==0 else 0.45)) for k in range(10)]
        d.polygon(pts,fill=mix(OR,on*a))
    l=fadein(t,K["like"]-0.2)
    person(d,540,1260,150,CY,l)
    lines(d,1460,T["like"],fitl(d,T["like"],"x",62),CY,l)
    return im
def s3(t):
    im,d=new()
    a=fadein(t,0.2); b=fadein(t,K["bad"]-0.2)
    bulb(d,330,820,130,OR,a); ctext(d,1040,T["idea"],fit(d,T["idea"],"x",54,420),WH,a,x=330)
    cross(d,330,820,95,RD,b,16)
    p=fadein(t,K["praise"]-0.2)
    bot(d,790,820,110,MG,p); bubble(d,560,520,460,120,MG,p,tail="r")
    ctext(d,550,T["praise"],fit(d,T["praise"],"x",54,420),WH,p,x=790); thumb(d,790,1050,60,MG,p)
    ctext(d,1350,T["bad"],fit(d,T["bad"],"x",78),RD,b)
    return im
def s4(t):
    im,d=new()
    ctext(d,330,T["ask"],fit(d,T["ask"],"x",80),WH,fadein(t,0.1))
    person(d,540,1480,150,CY,fadein(t,0.3))
    for i,k in enumerate(("q1","q2")):
        a=fadein(t,K[k]-0.25); y=600+i*320
        f=fit(d,T[k],"x",62,820)
        w=d.textlength(T[k],font=f)+100
        bubble(d,540-w/2,y,w,160,CY,a,tail="l" if i==0 else "r"); ctext(d,y+48,T[k],f,WH,a,x=540)
    return im
def s5(t):
    im,d=new()
    o=fadein(t,K["own"]-0.3); c=fadein(t,K["cmp"]-0.3)
    ctext(d,330,T["own"],fit(d,T["own"],"x",70),CY,o)
    person(d,540,820,140,CY,o); chip(d,540,1000,T["mine"],fit(d,T["mine"],"b",46,400),CY,o)
    ctext(d,1200,T["cmp"],fit(d,T["cmp"],"x",62),WH,c)
    for i,x in enumerate((330,750)):
        bot(d,x,1500,95,MG if i==0 else OR,c,eyes=0.6+0.4*abs(math.sin(t*2+i)))
    if c>0:
        for sy,dx in ((-22,1),(22,-1)):
            x0,x1=(470,610) if dx>0 else (610,470); y=1500+sy
            d.line([(x0,y),(x1,y)],fill=mix(WH,c),width=7); d.polygon([(x1,y-14),(x1+dx*24,y),(x1,y+14)],fill=mix(WH,c))
    return im
def s6(t):
    im,d=new()
    f=fadein(t,K["fan"]-0.3); fx=fadein(t,K["fan"]+0.5)
    heart(d,540,520,90,RD,f*(1-0.6*fx)); ctext(d,660,T["fan"],fit(d,T["fan"],"x",60,500),GR,f)
    cross(d,540,560,120,GR,fx,14)
    ctext(d,900,T["need"],fit(d,T["need"],"x",66),WH,fadein(t,K["r0"]-0.5))
    cols=[OR,CY,MG]
    for i in range(3):
        a=fadein(t,K[f"r{i}"]-0.2)
        chip(d,540,1050+i*170,T["roles"][i],fit(d,T["roles"][i],"x",64,700),cols[i],a)
    return im
SCENES=list(zip(D,[s1,s2,s3,s4,s5,s6]))
if __name__=="__main__":
    main(SCENES,LANG,HERE,[(i,D[i]-0.5) for i in range(6)])
