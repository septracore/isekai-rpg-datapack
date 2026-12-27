# Genera las funciones de ciudades del datapack isekai_rpg. Uso: python3 ciudades.py <carpeta function>
import sys,os
OUT=sys.argv[1]+"/c"; os.makedirs(OUT,exist_ok=True)
P=" with storage isekai:b p"
def w(n,ls):
    t="\n".join(("$"+l if "$(" in l else l) for l in ls)+"\n"
    open(f"{OUT}/{n}.mcfunction","w").write(t); print(n,len(t))
c=lambda v:"~" if v==0 else f"~{v}"
class B:
    def __init__(s,x=0,z=0): s.x,s.z,s.l=x,z,[]
    def f(s,x1,y1,z1,x2,y2,z2,b,m=""): s.l.append(f"fill {c(s.x+x1)} {c(y1)} {c(s.z+z1)} {c(s.x+x2)} {c(y2)} {c(s.z+z2)} {b}{m}")
    def s(s,x,y,z,b): s.l.append(f"setblock {c(s.x+x)} {c(y)} {c(s.z+z)} {b}")
    def at(s,x,y,z,cmd): s.l.append(f"execute positioned {c(s.x+x)} {c(y)} {c(s.z+z)} run {cmd}")
    def fn(s,x,z,n,y=0): s.at(x,y,z,f"function isekai:c/{n}{P}")
    def sign(s,x,y,z,t): s.l.append(f"summon text_display {c(s.x+x)} {y and '~'+str(y)} {c(s.z+z)} {{Tags:[\"isekai_c\"],billboard:\"center\",alignment:\"center\",text:'{{\"text\":\"{t}\",\"color\":\"gold\",\"bold\":true}}'}}")
    def mk(s,x,z,t): s.l.append(f"summon marker {c(s.x+x)} ~1 {c(s.z+z)} {{Tags:[\"isekai_c\",\"{t}\"]}}")
    def npc(s,x,z,k): s.at(x,1,z,"function isekai:c/npc {k:\"%s\"}"%k)
b="$(b)";l="$(l)";p="$(p)";W="$(w)";S="$(s)";F="$(f)";G="$(g)";C="$(c)"
# --- casa base 11x11 ---
a=B(); a.f(-5,0,-5,5,5,5,b," hollow"); a.f(-5,0,-5,5,0,5,p); a.f(-5,5,-5,5,5,5,p)
for x in(-5,5):
    for z in(-5,5): a.f(x,0,z,x,5,z,l)
for x in(-5,5): a.f(x,2,-2,x,3,2,C+"_stained_glass_pane")
for z in(-5,5):
    a.f(-3,2,z,3,3,z,C+"_stained_glass_pane"); a.f(-1,1,z,1,3,z,"air")
    a.f(-2,1,z,-2,4,z,l); a.f(2,1,z,2,4,z,l)
    d="north" if z<0 else "south"; q=z+(1 if z>0 else -1)
    a.s(2,3,q,f"wall_torch[facing={d}]"); a.s(-2,3,q,f"wall_torch[facing={d}]")
# Aleros de madera, maceteros y celosías a ambos lados de la entrada
for z in (-6,6):
    a.f(-4,4,z,4,4,z,"$(d)_slab[type=top]")
    for x in (-4,4):
        a.s(x,1,z,"$(d)_planks")
        a.s(x,2,z,"potted_$(flor)")
        a.s(x,3,z,"lantern[hanging=true]")
a.s(0,4,0,"lantern[hanging=true]"); w("base",a.l)
# --- tejados (se llaman a la altura del techo) ---
a=B()
for i in range(6):
    a.f(-6,i,-6+i,6,i,-6+i,"$(tj)_stairs[facing=south]"); a.f(-6,i,6-i,6,i,6-i,"$(tj)_stairs[facing=north]")
    if i: a.f(-5,i,-5+i,5,i,5-i,b)
a.f(-6,6,0,6,6,0,"$(tj)_slab"); w("tejado_a",a.l)
a=B()
for i in range(7): a.f(-6+i,i,-6+i,6-i,i,6-i,"$(rb)")
a.s(0,7,0,"lantern"); w("tejado_c",a.l)
a=B(); a.f(-5,1,-5,5,1,-5,S); a.f(-5,1,5,5,1,5,S); a.f(-5,1,-5,-5,1,5,S); a.f(5,1,-5,5,1,5,S)
for x in(-5,5):
    for z in(-5,5): a.f(x,1,z,x,2,z,"$(rb)")
a.f(-2,1,-2,2,3,2,"$(rb)"," hollow"); a.f(-2,4,-2,2,4,2,"$(rb)"); a.f(-1,5,-1,1,5,1,"$(rb)"); w("tejado_p",a.l)
T="function isekai:c/tejado_$(rt)"+P
# --- casas ---
def bed(a,x,y,z): a.s(x,y,z,C+"_bed[part=head,facing=north]"); a.s(x,y,z+1,C+"_bed[part=foot,facing=north]")
a=B(); a.fn(0,0,"base"); a.at(0,5,0,T); bed(a,-4,1,-4); a.s(4,1,-4,"crafting_table"); a.s(4,1,-3,"barrel[facing=up]"); a.f(-4,1,4,-3,2,4,"bookshelf"); a.s(4,1,4,"furnace[facing=west]"); a.f(-2,1,-1,2,1,1,C+"_carpet"); w("casa",a.l)
a=B(); a.fn(0,0,"base"); a.fn(0,0,"base",5); a.at(0,10,0,T)
for z in(-5,5): a.f(-1,6,z,1,8,z,C+"_stained_glass_pane")
a.f(4,1,4,4,6,4,"ladder[facing=west]"); a.f(-4,1,-4,-4,3,-3,"bookshelf"); a.s(4,1,-4,"smoker[facing=west]"); a.s(4,1,-3,"barrel[facing=up]"); a.f(-2,1,-1,2,1,1,C+"_carpet"); bed(a,-4,6,-4); bed(a,-4,6,1); a.f(-2,6,-1,2,6,1,C+"_carpet"); w("casa2",a.l)
# --- torre 7x7 ---
a=B(); a.f(-3,0,-3,3,13,3,W," hollow")
for x in(-3,3):
    for z in(-3,3): a.f(x,0,z,x,14,z,l)
a.f(-4,13,-4,4,13,4,W); a.f(-4,14,-4,4,14,-4,S); a.f(-4,14,4,4,14,4,S); a.f(-4,14,-4,-4,14,4,S); a.f(4,14,-4,4,14,4,S)
a.f(-3,14,-3,3,17,3,"air"); 
for x in(-3,3):
    for z in(-3,3): a.f(x,14,z,x,17,z,l)
for i in range(5): a.f(-4+i,18+i,-4+i,4-i,18+i,4-i,"$(rb)")
a.s(0,17,0,"lantern[hanging=true]"); a.f(0,6,-3,0,8,-3,C+"_stained_glass_pane"); a.f(0,6,3,0,8,3,C+"_stained_glass_pane"); w("torre",a.l)
# --- terreno ---
w("capa",["fill ~-$(a) ~$(y) ~-$(a) ~$(a) ~$(y) ~$(a) $(q)"])
w("suelo",["# Allana solo el interior de la muralla","scoreboard players set #y isekai_t 30","function isekai:c/suelo_alto","scoreboard players set #y isekai_t -10","function isekai:c/suelo_bajo",
"fill ~-$(r) ~-3 ~-$(r) ~$(r) ~-1 ~$(r) dirt","fill ~-$(r) ~ ~-$(r) ~$(r) ~ ~$(r) $(gr)"])
def cap(cond,step,q,nm):
    w(nm,["execute store result score #a isekai_t run data get storage isekai:b p.r",
    f'data modify storage isekai:b k set value {{a:0,y:0,q:"{q}"}}',
    "execute store result storage isekai:b k.a int 1 run scoreboard players get #a isekai_t","execute store result storage isekai:b k.y int 1 run scoreboard players get #y isekai_t",
    "function isekai:c/capa with storage isekai:b k",f"scoreboard players {step} #y isekai_t 1",f"execute if score #y isekai_t matches {cond} run function isekai:c/{nm}"])
cap("1..","remove","air","suelo_alto"); cap("..0","add","dirt replace #minecraft:replaceable","suelo_bajo")
# --- muralla: r exterior, q interior ---
a=B(); L=a.l
for s1,s2 in(("~-$(r)","~-$(q)"),("~$(q)","~$(r)")):
    L+= [f"fill ~-$(r) ~ {s1} ~$(r) ~8 {s2} {W}",f"fill {s1} ~ ~-$(r) {s2} ~8 ~$(r) {W}"]
for e in("~-$(r)","~$(r)"): L+=[f"fill ~-$(r) ~9 {e} ~$(r) ~9 {e} {S}",f"fill {e} ~9 ~-$(r) {e} ~9 ~$(r) {S}",f"fill ~-$(r) ~5 {e} ~$(r) ~5 {e} $(rb)",f"fill {e} ~5 ~-$(r) {e} ~5 ~$(r) $(rb)"]
for x,z in[("~$(q)","~$(q)"),("~-$(q)","~$(q)"),("~$(q)","~-$(q)"),("~-$(q)","~-$(q)"),("~-7","~$(q)"),("~7","~$(q)"),("~-7","~-$(q)"),("~7","~-$(q)"),("~$(q)","~-7"),("~$(q)","~7"),("~-$(q)","~-7"),("~-$(q)","~7")]:
    L.append(f"execute positioned {x} ~ {z} run function isekai:c/torre{P}")
for e in("~$(q)","~-$(q)"):
    for g in("puerta_z","puerta_x"):
        pos=f"~ ~ {e}" if g=="puerta_z" else f"{e} ~ ~"
        L.append(f"execute positioned {pos} run function isekai:c/{g}{P}")
w("muro",L)
for n,sw in(("puerta_z",0),("puerta_x",1)):
    a=B()
    def f(x1,y1,z1,x2,y2,z2,k): a.f(*( (z1,y1,x1,z2,y2,x2) if sw else (x1,y1,z1,x2,y2,z2)),k)
    f(-3,0,-12,3,0,12,F); f(-3,1,-4,3,6,4,"air"); f(-3,1,-2,-3,6,2,l); f(3,1,-2,3,6,2,l); f(-3,7,-2,3,7,2,l); f(-2,6,0,2,6,0,"iron_bars")
    w(n,a.l)
w("guardia",["setblock ~ ~-1 ~ $(rb)",'summon armor_stand ~ ~ ~ {Tags:["isekai_c","isekai_exh"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,NoBasePlate:1b,DisabledSlots:4144959,ArmorItems:[{id:"iron_boots",count:1},{id:"iron_leggings",count:1},{id:"iron_chestplate",count:1},{id:"iron_helmet",count:1}],HandItems:[{id:"iron_sword",count:1},{id:"shield",count:1}],Pose:{RightArm:[-20f,0f,10f],LeftArm:[-10f,0f,-10f]}}',"tp @e[type=armor_stand,tag=isekai_exh,distance=..0.5,limit=1] ~ ~ ~ ~ ~"])
# --- plaza y calles ---
a=B(); a.l+=["fill ~-$(q) ~ ~-3 ~$(q) ~ ~3 "+F,"fill ~-3 ~ ~-$(q) ~3 ~ ~$(q) "+F,"fill ~-37 ~ ~-21 ~37 ~ ~-19 "+F,"fill ~-37 ~ ~19 ~37 ~ ~21 "+F]
a.f(-12,0,-12,12,0,12,F); a.f(-11,0,-11,11,0,11,G); a.f(-4,0,-4,4,0,4,"$(rb)"); a.f(-3,0,-3,3,0,3,G)
# puestos en las esquinas
for x,z,k,col,t in((-9,-9,"constructor","cyan","Materiales"),(9,-9,"aventurero","orange","Aventurero"),(-9,9,"inmobiliaria","yellow","Terrenos y casas"),(9,9,"cocinera","green","Comida")):
    for i in(-2,2):
        for j in(-2,2): a.f(x+i,1,z+j,x+i,4,z+j,"$(d)_fence")
    a.f(x-2,5,z-2,x+2,5,z+2,col+"_wool"); a.f(x-1,5,z-2,x-1,5,z+2,"white_wool"); a.f(x+1,5,z-2,x+1,5,z+2,"white_wool"); a.s(x,5,z,"shroomlight"); a.npc(x,z,k)
# pilar de viaje
a.f(-2,1,-2,2,1,2,"$(rb)"); a.f(-1,1,-1,1,1,1,"crying_obsidian")
for x in(-2,2):
    for z in(-2,2): a.f(x,2,z,x,5,z,W); a.s(x,6,z,"sea_lantern")
a.f(0,2,0,0,6,0,"amethyst_block"); a.s(0,7,0,"sea_lantern"); a.s(0,8,0,"end_rod[facing=up]")
a.l.append('summon text_display ~ ~10 ~ {Tags:["isekai_c"],billboard:"center",alignment:"center",text:\'[{"text":"$(n)\\\\n","color":"gold","bold":true},{"text":"Pilar de viaje: acércate","color":"aqua","bold":false}]\'}')
a.mk(0,0,"isekai_pilar"); a.mk(0,0,"isekai_plaza")
# farolas y arboles
for k in(16,26,36):
    for x,z in((k,5),(-k,5),(k,-5),(-k,-5),(5,k),(-5,k),(5,-k),(-5,-k)):
        a.f(x,1,z,x,3,z,"$(d)_fence"); a.s(x,4,z,"lantern")
for x,z in((36,36),(30,36),(-38,-37),(-20,-37),(20,-37),(38,-37),(-30,37),(-10,37),(14,37)): a.l.append(f"place feature $(t) {c(x)} ~1 {c(z)}")
# Cuatro paseos cubiertos junto a los ejes principales.
for sx in (-1,1):
    for sz in (-1,1):
        x,z=sx*9,sz*16
        a.f(x-3,0,z-1,x+3,0,z+1,G)
        for dx in (-3,3):
            a.f(x+dx,1,z,x+dx,3,z,l)
            a.s(x+dx,4,z,"$(rb)")
            a.s(x+dx,5,z,"lantern")
        a.f(x-2,4,z,x+2,4,z,"$(d)_slab[type=top]")
        for dx in (-2,2):
            a.s(x+dx,1,z,W)
            a.s(x+dx,2,z,"potted_$(flor)")
        a.f(x-1,1,z,x+1,1,z,"$(d)_stairs[facing="+("south" if sz>0 else "north")+"]")
        a.s(x,3,z,"lantern[hanging=true]")
# Un jardín con fuente baja al sur.
for x in (31,):
    a.f(x-3,0,25,x+3,0,31,G)
    a.f(x-2,1,26,x+2,1,30,W)
    a.f(x-1,1,27,x+1,1,29,"water")
    a.s(x,1,28,W)
    a.s(x,2,28,S)
    a.s(x,3,28,"sea_lantern")
w("plaza",a.l)
# --- edificios unicos ---
E=[]
def ed(x,z): a=B(x,z); E.append(a); return a
a=ed(-19,-12); a.fn(0,0,"base"); a.at(0,5,0,T); a.f(-4,1,-4,-4,4,4,"iron_bars"); a.f(-4,1,-3,-4,2,3,"gold_block"); a.f(3,1,-4,3,1,-2,"polished_blackstone"); a.f(3,1,2,3,1,4,"polished_blackstone"); a.s(4,1,4,"ender_chest[facing=west]"); a.s(4,1,-4,"ender_chest[facing=west]"); a.npc(2,0,"banquero"); a.sign(0,6,7,"BANCO"); a.sign(0,6,-7,"BANCO")
a=ed(19,-12); a.fn(0,0,"base"); a.at(0,5,0,T); a.f(-4,1,-4,4,4,4,"white_concrete"," outline") if 0 else None
for z in(-4,-1,2): a.s(-4,1,z,"white_bed[part=head,facing=north]"); a.s(-4,1,z+1,"white_bed[part=foot,facing=north]")
a.s(4,1,-4,"brewing_stand"); a.s(4,1,-3,"water_cauldron[level=3]"); a.f(4,1,3,4,2,4,"bookshelf")
for z in(-6,6): a.f(-1,8,z,1,10,z,"white_concrete"); a.f(0,8,z,0,10,z,"red_concrete"); a.f(-1,9,z,1,9,z,"red_concrete")
a.npc(2,0,"sanadora"); a.mk(0,0,"isekai_hospital"); a.sign(0,6,7,"HOSPITAL"); a.sign(0,6,-7,"HOSPITAL")
a=ed(-19,12); a.fn(0,0,"base"); a.fn(0,0,"base",5); a.at(0,10,0,T)
for z in(-5,5): a.f(-1,6,z,1,8,z,C+"_stained_glass_pane")
a.f(4,1,4,4,6,4,"ladder[facing=west]"); a.f(-4,1,-4,-4,3,4,"bookshelf"); a.s(4,1,-4,"lectern[facing=west]"); a.s(4,1,-3,"cartography_table"); a.f(-2,1,-1,2,1,1,"red_carpet"); a.f(-3,6,-2,3,6,2,"$(d)_slab[type=top]"); a.npc(2,-2,"gremio"); a.mk(0,0,"isekai_gremio"); a.sign(0,11,7,"GREMIO DE AVENTUREROS"); a.sign(0,11,-7,"GREMIO DE AVENTUREROS")
a=ed(-32,12); a.fn(0,0,"base"); a.at(0,5,0,T); a.f(-4,1,-3,-4,1,3,"blast_furnace[facing=east]"); a.f(-4,2,-3,-4,4,3,"bricks"); a.f(-4,2,0,-4,16,0,"bricks"); a.s(-4,17,0,"campfire"); a.s(4,1,-3,"smithing_table"); a.s(4,1,-1,"anvil[facing=north]"); a.s(4,1,1,"grindstone[face=floor,facing=west]"); a.s(4,1,3,"lava_cauldron"); a.s(-1,1,0,"anvil[facing=west]"); a.npc(2,0,"herrero"); a.mk(0,0,"isekai_forja"); a.sign(0,6,7,"HERRERÍA Y FORJA"); a.sign(0,6,-7,"HERRERÍA Y FORJA")
# Reforma exclusiva de la planta alta de la posada. Tabiques opacos, pasillo y dos accesos.
a=B()
a.f(-4,6,-4,4,9,4,"air")
for lado in (-5,5):
    a.f(lado,6,-5,lado,9,5,p)
    a.f(-5,6,lado,5,9,lado,p)
a.f(-4,6,0,1,9,0,p)
a.f(2,6,-4,2,9,4,p)
a.s(4,6,4,"ladder[facing=west]")
for dz in (-2,2):
    a.s(2,6,dz,"iron_door[half=lower,facing=east]")
    a.s(2,7,dz,"iron_door[half=upper,facing=east]")
    bed(a,-3,6,dz-1)
    a.s(-4,6,dz+1,"bookshelf")
    a.s(0,9,dz,"lantern[hanging=true]")
    a.s(3,9,dz,"lantern[hanging=true]")
    a.s(-1,6,dz,C+"_carpet")
w("habitaciones",a.l)
a=ed(19,12); a.fn(0,0,"casa2"); a.fn(0,0,"habitaciones"); a.f(-4,1,2,-3,1,4,"barrel[facing=up]"); a.f(3,1,-1,3,1,2,"$(d)_slab[type=top]"); a.npc(2,1,"posadera"); a.sign(0,11,7,"POSADA"); a.sign(0,11,-7,"POSADA")
a=ed(32,12); a.fn(0,0,"base"); a.at(0,5,0,T); a.s(-4,1,-4,"target"); a.s(-4,2,-4,"target"); a.f(-4,1,3,-4,2,4,"hay_block")
for z in(-3,0,3): a.l.append(f"execute positioned {c(a.x+4)} ~1 {c(a.z+z)} rotated 90 0 run function isekai:c/guardia{P}")
a.npc(0,0,"capitan"); a.sign(0,6,7,"CUARTEL"); a.sign(0,6,-7,"CUARTEL")
# torre de magia
a=ed(-32,-12); a.fn(0,0,"torre"); a.f(-1,1,-3,1,3,-3,"air"); a.f(-1,1,3,1,3,3,"air"); a.f(-2,0,-2,2,0,2,"polished_blackstone_bricks"); a.f(-2,1,-2,-2,4,2,"bookshelf"); a.s(2,1,-2,"enchanting_table"); a.s(2,1,2,"amethyst_block"); a.f(0,24,0,0,26,0,"amethyst_block"); a.s(0,27,0,"end_rod[facing=up]"); a.s(0,5,0,"sea_lantern"); a.npc(1,0,"maga"); a.sign(0,5,5,"TORRE DE MAGIA"); a.sign(0,5,-5,"TORRE DE MAGIA")
# iglesia 11x21
a=ed(33,-20); a.f(-5,0,-9,5,9,9,b," hollow"); a.f(-5,0,-9,5,0,9,G)
for x in(-5,5):
    for z in(-9,-5,-1,3,9): a.f(x,0,z,x,10,z,W)
    for z in(-7,-3,1,6): a.f(x,3,z,x,7,z,"yellow_stained_glass_pane")
for i in range(6): a.f(-6+i,9+i,-10,-6+i,9+i,10,"$(tj)_stairs[facing=east]"); a.f(6-i,9+i,-10,6-i,9+i,10,"$(tj)_stairs[facing=west]"); i and a.f(-5+i,9+i,-9,5-i,9+i,9,b)
a.f(0,15,-10,0,15,10,"$(tj)_slab"); a.f(-1,1,9,1,4,9,"air"); a.f(0,1,-8,0,1,8,"white_carpet"); a.f(-2,3,-9,2,7,-9,"white_stained_glass"); a.f(0,3,-9,0,7,-9,"yellow_stained_glass"); a.f(-2,1,-7,2,1,-7,"chiseled_quartz_block"); a.s(-2,2,-7,"candle[candles=3,lit=true]"); a.s(2,2,-7,"candle[candles=3,lit=true]")
for z in(0,3,6): a.f(-4,1,z,-2,1,z,"$(d)_stairs[facing=south]"); a.f(2,1,z,4,1,z,"$(d)_stairs[facing=south]")
a.f(0,8,-4,0,8,-4,"lantern[hanging=true]"); a.f(0,8,4,0,8,4,"lantern[hanging=true]"); a.f(0,16,9,0,20,9,"gold_block"); a.f(-1,19,9,1,19,9,"gold_block")
a.npc(0,-5,"sacerdote"); a.mk(0,0,"isekai_iglesia"); a.sign(0,6,11,"IGLESIA")
# Directorios visibles desde los talleres, sin nuevos aldeanos.
for x,z,nombre,numero in [(-9,-9,"ARTESANÍA",13),(-30,12,"HERRERÍA",14),(9,9,"COCINA",15),(-31,-12,"MAGIA",16)]:
    ed(x,z).sign(0,3,0,f"{nombre} · /trigger gremio set {numero}")
L=[]
for a in E: L+=a.l
w("edificios",L)
# --- ciudad completa ---
a=B(); a.l+=["# Construye o repara una ciudad. Centro = bloque del pilar",'kill @e[tag=isekai_c,distance=..110]',"function isekai:c/suelo"+P,"function isekai:c/muro"+P,"function isekai:c/plaza"+P,"function isekai:c/edificios"+P]
for x,z,n in((-9,-28,"casa"),(-21,-28,"casa2"),(-33,-28,"casa"),(9,-28,"casa2"),(21,-28,"casa"),(-9,28,"casa2"),(-21,28,"casa"),(-33,28,"casa2"),(21,28,"casa2")): a.fn(x,z,n)
a.fn(9,28,"casa")
a.l+=["execute if data storage isekai:b p{capital:1b} run function isekai:c/capital"+P]
# Vegetación sobre la superficie existente, sin talar ni modificar la altura.
orlas=[]
for lado in (-1,1):
    for t in (-33,-25,-18,-12,12,18,25,33):
        for margen in (5,8):
            dist=("~-" if lado<0 else "~")+"$(r)"
            for origen,delta in [(f"{dist} ~ {c(t)}",f"{c(lado*margen)} ~ ~"),
                                 (f"{c(t)} ~ {dist}",f"~ ~ {c(lado*margen)}")]:
                if lado==1 and abs(t)<16 and origen.endswith(dist): continue
                orlas.append(f"execute positioned {origen} positioned {delta} if loaded ~ ~ ~ positioned over motion_blocking_no_leaves if block ~ ~-1 ~ $(gr) if block ~ ~ ~ air run setblock ~ ~ ~ $(planta) keep")
w("orla",orlas)
a.l+=["function isekai:c/guardias"+P,"function isekai:c/orla"+P,"setblock ~ ~ ~ lodestone"]
w("ciudad",a.l)
# --- guardias: 2 por puerta. Son criaturas del mod Guard Villagers que pelean ---
GD="@e[type=guardvillagers:guard,tag=isekai_guardia"
L=["# Puestos de guardia. Tambien actualiza las ciudades hechas antes de este cambio","kill @e[type=marker,tag=isekai_zona,distance=..110]","kill @e[type=armor_stand,tag=isekai_g,distance=..110]","kill @e[type=iron_golem,tag=isekai_c,distance=..110]","kill @e[type=marker,tag=isekai_puesto,distance=..110]","kill @e[type=marker,tag=isekai_v3,distance=..110]","kill @e[type=marker,tag=isekai_v4,distance=..110]",f"execute as {GD},distance=..110] at @s run function isekai:borrar"]
for n,q in(("s","~ ~ ~$(r)"),("n","~ ~ ~-$(r)"),("e","~$(r) ~ ~"),("o","~-$(r) ~ ~")): L.append('execute positioned %s run function isekai:c/entrada_%s {gr:"$(gr)",f:"$(f)",flor:"$(flor)",d:"$(d)",w:"$(w)"}'%(q,n))
for x,z,u,v in((4,0,0,1),(-4,0,0,1),(4,0,0,-1),(-4,0,0,-1),(0,4,1,0),(0,-4,1,0),(0,4,-1,0),(0,-4,-1,0)):
    f=lambda a,d: f"~{a or ''}" if not d else ("~$(r)" if d>0 else "~-$(r)")
    L.append(f"execute positioned {f(x,u)} ~1 {f(z,v)} positioned ~{3*u or ''} ~ ~{3*v or ''} run function isekai:c/puesto")
L.append('summon marker ~ ~ ~ {Tags:["isekai_c","isekai_v4"]}')
w("guardias",L)
def explanada(n,D,H,alto,eje,sg):
    # Entrada llana de D bloques de fondo; no despejar la ladera vecina
    def caja(h,y1,y2,d1,d2,b):
        p=lambda x,z: (f"~{x}",f"~{sg*z}") if eje=="z" else (f"~{sg*z}",f"~{x}")
        (x1,z1),(x2,z2)=p(-h,d1),p(h,d2); return f"fill {x1} ~{y1} {z1} {x2} ~{y2} {z2} {b}"
    L=["# Entrada de la ciudad. El origen es la cara exterior de la puerta"]
    L+=[caja(H,i+1,i+1,1,D,"air") for i in range(min(alto,8))]
    L+=[caja(H,-i,-i,1,D,"dirt replace #minecraft:replaceable") for i in range(1,9)]
    L+=[caja(H,0,0,1,D,"$(gr)"),caja(3,0,0,1,D,"$(f)")]
    if D>10: L+=[l for x in(-H+1,H-1) for z in(3,D-2) for l in(f"fill ~{x} ~1 ~{z} ~{x} ~3 ~{z} spruce_fence",f"setblock ~{x} ~4 ~{z} lantern")]
    # Jardines a los lados del camino. No invaden el corredor de guardias.
    for side in (-1,1):
        for depth in range(3,D,7):
            x,z=side*(H-2),sg*depth
            if eje=="x": x,z=z,x
            L.extend([f"setblock ~{x} ~1 ~{z} $(w)",f"setblock ~{x} ~2 ~{z} potted_$(flor)"])
    w(n,L)
explanada("entrada_s",27,14,14,"z",1); explanada("entrada_n",5,7,12,"z",-1); explanada("entrada_e",5,7,12,"x",1); explanada("entrada_o",5,7,12,"x",-1)
w("puesto",['summon marker ~ ~ ~ {Tags:["isekai_c","isekai_puesto"]}','function isekai:c/guardia_nueva {t:"isekai_fijo"}'])
I=lambda s,i: f"item replace entity {GD},tag=isekai_nueva,limit=1,sort=nearest] {s} with {i}[unbreakable={{}}]"
w("guardia_nueva",["summon guardvillagers:guard ~ ~ ~ {Tags:[\"isekai_c\",\"isekai_guardia\",\"isekai_nueva\",\"$(t)\"],PersistenceRequired:1b,DeathLootTable:\"minecraft:empty\",CustomName:'{\"text\":\"Guardia\",\"color\":\"aqua\"}',attributes:[{id:\"minecraft:generic.max_health\",base:100d},{id:\"minecraft:generic.follow_range\",base:48d},{id:\"minecraft:generic.attack_damage\",base:5d}],Health:100f}",
I("weapon.mainhand","iron_sword"),I("weapon.offhand","shield"),I("armor.head","iron_helmet"),I("armor.chest","iron_chestplate"),I("armor.legs","iron_leggings"),I("armor.feet","iron_boots"),
f"execute as {GD},tag=isekai_nueva,limit=1,sort=nearest] run function isekai:c/guardia_puesto",f"tag {GD}] remove isekai_nueva"])
w("guardia_puesto",["# Vuelve a su puesto despues de pelear"]+[f"data modify entity @s PatrolPos{c} set from entity @s Pos[{i}]" for i,c in enumerate("XYZ")]+["data modify entity @s Patrolling set value 1b"])
w("guardias_ver",["# Repone guardias caidos, solo con toda la ciudad cargada",*[f"execute unless loaded ~{a}48 ~ ~{b}48 run return 0" for a in("","-") for b in("","-")],
"execute unless entity @e[type=marker,tag=isekai_v4,distance=..4] run return run function isekai:c/guardias with storage isekai:c c$(i)",
*[f"execute unless loaded {q} run return 0" for q in("~$(r) ~ ~","~-$(r) ~ ~","~ ~ ~$(r)","~ ~ ~-$(r)")],
f"execute store result score #g isekai_t if entity {GD},tag=isekai_fijo,distance=..120]",
'execute if score #g isekai_t matches ..7 at @e[type=marker,tag=isekai_puesto,distance=..110,limit=1,sort=random] run function isekai:c/guardia_nueva {t:"isekai_fijo"}',
f"execute if score #g isekai_t matches 11.. at {GD},tag=isekai_fijo,distance=..120,limit=1,sort=random] as {GD},tag=isekai_fijo,distance=..1,limit=1] run function isekai:borrar"])
# --- capital ---
a=B(); a.f(-42,0,-42,42,0,-40,F); a.f(-42,0,40,42,0,42,F); a.f(-42,0,-42,-40,0,42,F); a.f(40,0,-42,42,0,42,F)
i=0
for x,z in[(-26,-51),(-39,-51),(26,-51),(39,-51),(51,-39),(51,-25),(51,-12),(51,12),(51,25),(51,39),(-51,-39),(-51,-25),(-51,-12),(-51,12),(-51,25),(-51,39),(-39,51),(-25,51),(-11,51),(11,51),(25,51),(39,51)]:
    a.fn(x,z,("casa","casa2")[i%2]); i+=1
# castillo
a.f(-15,0,-58,15,11,-42,W," hollow"); a.f(-15,0,-58,15,0,-42,"polished_blackstone_bricks"); a.f(-15,12,-42,15,12,-42,S); a.f(-15,12,-58,15,12,-58,S); a.f(-15,12,-58,-15,12,-42,S); a.f(15,12,-58,15,12,-42,S)
for x in(-15,15):
    for z in(-58,-42): a.fn(x,z,"torre"); a.fn(x,z,"torre",6)
a.f(-8,12,-55,8,18,-46,W," hollow")
for i in range(6): a.f(-9+i,19+i,-56+i,9-i,19+i,-45-i,"$(rb)")
a.f(-2,1,-42,2,6,-42,"air"); a.f(-3,1,-42,-3,7,-42,"gold_block"); a.f(3,1,-42,3,7,-42,"gold_block"); a.f(-3,7,-42,3,7,-42,"gold_block")
for x in(-11,-7,7,11): a.f(x,3,-42,x,8,-42,C+"_stained_glass_pane"); a.f(x,1,-52,x,10,-52,"quartz_pillar"); a.f(x,1,-47,x,10,-47,"quartz_pillar"); a.s(x,9,-49,"sea_lantern")
a.f(-1,1,-54,1,1,-43,"red_carpet"); a.f(-3,1,-57,3,1,-55,"quartz_block"); a.s(0,2,-56,"quartz_stairs[facing=north]"); a.f(-1,2,-56,-1,4,-56,"gold_block"); a.f(1,2,-56,1,4,-56,"gold_block"); a.f(-4,3,-57,4,8,-57,"red_wool"); a.f(-1,4,-57,1,7,-57,"yellow_wool")
a.f(-6,10,-50,6,10,-50,"sea_lantern")
for x in(-4,4): a.l.append(f"execute positioned {c(x)} ~1 ~-40 rotated 0 0 run function isekai:c/guardia{P}")
a.sign(0,9,-40,"CASTILLO REAL"); a.npc(0,-54,"rey"); w("capital",a.l)
