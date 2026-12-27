import re,sys,json,random,os
AQUI=os.path.dirname(os.path.abspath(__file__))
from PIL import Image,ImageDraw
F=os.path.join(AQUI,"..","servidor","datapack","isekai_rpg","data","isekai","function")
PAL={0:dict(n="Aurelia",r=62,q=60,m=34,capital="1b",w="stone_bricks",s="stone_brick_wall",b="calcite",l="dark_oak_log",p="spruce_planks",d="spruce",rt="a",rb="dark_oak_planks",c="blue",f="polished_andesite",g="stone_bricks",gr="grass_block",vt="plains",t="fancy_oak")}
PAL[0]["r_"]="dark_oak"
def base(n,**k): return dict(dict(n=n,r=42,q=40,m=22),**k)
PAL[3]=base("Solaris",w="cut_sandstone",s="sandstone_wall",b="smooth_sandstone",l="chiseled_sandstone",p="birch_planks",d="birch",rt="p",rb="cut_red_sandstone",c="yellow",f="red_sandstone",g="smooth_red_sandstone",gr="sand",vt="desert",t="patch_cactus"); PAL[3]["r_"]="red_sandstone"
PAL[2]=base("Karok",w="polished_granite",s="granite_wall",b="orange_terracotta",l="acacia_log",p="acacia_planks",d="acacia",rt="c",rb="brown_terracotta",c="orange",f="packed_mud",g="mud_bricks",gr="grass_block",vt="savanna",t="acacia"); PAL[2]["r_"]="acacia"
V={};N=[0];unk=set();vol=[0]
def sub(l,p):
    def g(m):
        k=m.group(1)
        if k not in p: raise Exception("falta "+k+" en "+l)
        return str(p[k])
    return re.sub(r"\$\((\w+)\)",g,l)
def co(t,o): return o+(int(float(t[1:])) if len(t)>1 else 0) if t[0]=="~" else int(t)
st={}
def run(fn,p,o):
    for l in open(f"{F}/{fn}.mcfunction"):
        l=l.rstrip("\n")
        if not l or l[0]=="#":continue
        if l[0]=="$": l=sub(l[1:],p)
        cmd(l,p,o)
def cmd(l,p,o):
    N[0]+=1; t=l.split()
    if " positioned over " in l: return  # El simulador no tiene un mapa de alturas natural
    if l.startswith("execute positioned"):
        o=tuple(co(t[2+i],o[i]) for i in range(3)); i=l.index(" run ")+5; return cmd(l[i:],p,o)
    if l.startswith("execute if data") : 
        if "capital" in p: cmd(l[l.index(" run ")+5:],p,o)
        return
    if t[0]=="function":
        n=t[1].split(":")[1]
        if n=="c/npc": st.setdefault("npc",[]).append((o,l)); return
        if n in("c/suelo_alto","c/suelo_bajo"):
            r=int(p["r"]); 
            if n[-1]=="o" and "bajo" in n:
                for y in range(-10,1): pass
            return
        return run(n,p,o)
    if t[0]=="fill":
        a=[co(t[1+i],o[i%3]) for i in range(6)]; b=t[7]; m=t[8] if len(t)>8 else ""
        x1,x2=sorted((a[0],a[3]));y1,y2=sorted((a[1],a[4]));z1,z2=sorted((a[2],a[5])); vol[0]+=(x2-x1+1)*(y2-y1+1)*(z2-z1+1)
        for x in range(x1,x2+1):
            for y in range(y1,y2+1):
                for z in range(z1,z2+1):
                    if m=="hollow" and x1<x<x2 and y1<y<y2 and z1<z<z2: V.pop((x,y,z),None);continue
                    if m=="replace" : continue
                    if b=="air": V.pop((x,y,z),None)
                    else: V[x,y,z]=b
    elif t[0]=="setblock":
        V[tuple(co(t[1+i],o[i]) for i in range(3))]=t[4]
COL={"stone_bricks":(122,122,122),"calcite":(224,226,220),"dark_oak":(72,48,24),"spruce":(114,84,48),"andesite":(140,142,142),"grass":(110,160,70),"blue":(60,70,170),"cut_sandstone":(218,205,155),"smooth_sandstone":(224,214,170),"chiseled_sandstone":(200,185,130),"red_sandstone":(190,102,33),"birch":(195,178,122),"sand":(219,207,163),"granite":(155,107,89),"orange":(200,110,40),"acacia":(170,92,50),"brown_terracotta":(77,51,36),"mud":(140,105,80),"gold":(247,208,60),"white":(235,235,235),"red":(170,40,35),"yellow":(240,200,50),"glass":(150,200,230),"lantern":(255,190,90),"quartz":(236,230,223),"amethyst":(135,98,191),"crying":(60,10,100),"cyan":(20,140,145),"green":(90,110,30),"bookshelf":(150,110,60),"blackstone":(45,42,50),"bricks":(150,97,83)}
def colr(b):
    for k in("glass","lantern"):
        if k in b: return COL[k]
    for k,v in COL.items():
        if k in b: return v
    return (128,120,110)
def iso(name,s=4):
    pts=V; img=Image.new("RGB",(1300,900),(150,195,235)); d=ImageDraw.Draw(img)
    R=max(abs(k[0]) for k in V); s=600/(R*2+4)
    vis=[k for k in V if not((k[0]+1,k[1],k[2]) in V and (k[0],k[1],k[2]+1) in V and (k[0],k[1]+1,k[2]) in V)]
    for x,y,z in sorted(vis,key=lambda k:(k[0]+k[2],k[1])):
        px=650+(x-z)*s; py=330+(x+z)*s*.5-y*s*1.1; c=colr(V[x,y,z]); h=s*1.1
        d.polygon([(px,py),(px+s,py+s/2),(px,py+s),(px-s,py+s/2)],fill=c)
        d.polygon([(px-s,py+s/2),(px,py+s),(px,py+s+h),(px-s,py+s/2+h)],fill=tuple(int(v*.8) for v in c))
        d.polygon([(px+s,py+s/2),(px,py+s),(px,py+s+h),(px+s,py+s/2+h)],fill=tuple(int(v*.6) for v in c))
    img.save(name)
for i in map(int,sys.argv[1:]):
    V.clear();N[0]=0;vol[0]=0;st.clear(); p=dict(PAL[i]); r_=p.pop("r_"); 
    # r = radio, el tejado usa $(r)_stairs -> aviso si choca
    p.update(planta={0:"oxeye_daisy",2:"short_grass",3:"dead_bush"}[i],tj=r_,d={0:"spruce",2:"acacia",3:"birch"}[i],flor={0:"dandelion",2:"acacia_sapling",3:"cactus"}[i])
    run("c/ciudad",p,(0,0,0)); print(p["n"],len(V),"bloques",N[0],"comandos",vol[0],"volumen",[ (o,l.split('k:')[1]) for o,l in st["npc"]])
    iso(f"/tmp/ciudad{i}.png")
