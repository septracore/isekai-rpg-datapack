# Escribe las reglas nuevas: viajes, razas, forja, misiones diarias, incursiones, NPC
import sys,os,json
R=sys.argv[1]; F=R+"/function"
def w(n,t):
    t=t.replace("run tp @s ~ -400 ~","run function isekai:borrar")
    p=f"{F}/{n}.mcfunction"; os.makedirs(os.path.dirname(p),exist_ok=True)
    t="\n".join("$"+l if "$(" in l and l[0] not in "#$" else l for l in t.strip("\n").split("\n"))+"\n"
    open(p,"w").write(t); print(n,len(t.encode()))
def j(n,o):
    p=f"{R}/{n}.json"; os.makedirs(os.path.dirname(p),exist_ok=True); t=json.dumps(o,separators=(",",":"),ensure_ascii=False); open(p,"w").write(t); print(n,len(t))
XYZ=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"lugares.json")))
def city(i,n,cap,**k):
    x,y,z=XYZ[str(i)]; r=62 if cap else 42
    flor=("dandelion","acacia_sapling","cactus","spruce_sapling","fern","red_mushroom","pink_tulip","white_tulip")[i-1]
    planta=("oxeye_daisy","short_grass","dead_bush","fern","lily_of_the_valley","blue_orchid","pink_tulip","snow")[i-1]
    d=dict(planta=planta,flor=flor,ix=x+34,iz=z-18,i=i,x=x,y=y,z=z,yy=y+1,zz=z+6,r=r,q=r-2,m=34 if cap else 22,k=r+11,K2=2*r+22,S=160 if cap else 130,e=r+17,n=n,**k)
    if cap: d["capital"]="1b"
    return f"data modify storage isekai:c c{i} set value {{"+",".join(f"{a}:{v}" if isinstance(v,int) or v=='1b' else f'{a}:"{v}"' for a,v in d.items())+"}"
C=[city(1,"Aurelia",1,w="stone_bricks",s="stone_brick_wall",b="calcite",l="dark_oak_log",p="spruce_planks",d="spruce",rt="a",tj="dark_oak",rb="dark_oak_planks",c="blue",f="polished_andesite",g="stone_bricks",gr="grass_block",vt="plains",vv="plains",t="fancy_oak"),
city(2,"Karok",0,w="polished_granite",s="granite_wall",b="orange_terracotta",l="acacia_log",p="acacia_planks",d="acacia",rt="c",tj="acacia",rb="brown_terracotta",c="orange",f="packed_mud",g="mud_bricks",gr="grass_block",vt="savanna",vv="savanna",t="acacia"),
city(3,"Solaris",0,w="cut_sandstone",s="sandstone_wall",b="smooth_sandstone",l="chiseled_sandstone",p="birch_planks",d="birch",rt="p",tj="red_sandstone",rb="cut_red_sandstone",c="yellow",f="red_sandstone",g="smooth_red_sandstone",gr="sand",vt="desert",vv="desert",t="patch_cactus"),
city(4,"Forjahonda",0,w="deepslate_bricks",s="deepslate_brick_wall",b="tuff_bricks",l="spruce_log",p="spruce_planks",d="spruce",rt="a",tj="deepslate_tile",rb="deepslate_tiles",c="red",f="polished_deepslate",g="polished_tuff",gr="podzol",vt="taiga",vv="taiga",t="spruce"),
city(5,"Verdalia",0,w="mossy_stone_bricks",s="mossy_stone_brick_wall",b="stripped_oak_wood",l="oak_log",p="oak_planks",d="oak",rt="a",tj="mossy_cobblestone",rb="mossy_cobblestone",c="green",f="cobblestone",g="mossy_stone_bricks",gr="grass_block",vt="plains",vv="jungle",t="oak"),
city(6,"Pantanal",0,w="mud_bricks",s="mud_brick_wall",b="packed_mud",l="mangrove_log",p="mangrove_planks",d="mangrove",rt="c",tj="mangrove",rb="mangrove_planks",c="lime",f="packed_mud",g="mud_bricks",gr="grass_block",vt="taiga",vv="swamp",t="oak"),
city(7,"Sylvaris",0,w="quartz_bricks",s="diorite_wall",b="white_terracotta",l="cherry_log",p="cherry_planks",d="cherry",rt="a",tj="cherry",rb="cherry_planks",c="pink",f="smooth_quartz",g="polished_diorite",gr="grass_block",vt="plains",vv="plains",t="cherry"),
city(8,"Nivaria",0,w="polished_diorite",s="diorite_wall",b="white_concrete",l="stripped_spruce_log",p="spruce_planks",d="spruce",rt="a",tj="dark_prismarine",rb="dark_prismarine",c="light_blue",f="packed_ice",g="polished_diorite",gr="snow_block",vt="snowy",vv="snow",t="spruce")]
NM=["Aurelia","Karok","Solaris","Forjahonda","Verdalia","Pantanal","Sylvaris","Nivaria"]
BI=["llanura, capital","sabana","desierto","taiga","bosque","pantano","bosque de flores","nieve"]
RZ=["Humanos, slimes y otras razas","Orcos","Demonios","Enanos","Goblins, ogros y lobos","Hombres lagarto","Elfos","Ángeles y vampiros"]
I=lambda k,n,pr,col:f'data modify storage isekai:n i.{k} set value {{k:"{k}",n:"{n}",pr:"{pr}",col:"{col}"}}\ndata modify storage isekai:n {k} set value []'
npc="\n".join(I(*x) for x in [("herrero","Herrero y forjador","weaponsmith","gold"),("maga","Maga","cleric","light_purple"),("posadera","Posadera","butcher","green"),("cocinera","Cocinera","farmer","green"),("constructor","Constructor","mason","aqua"),("aventurero","Aventurero","leatherworker","red"),("gremio","Gremio: compra botín","cartographer","yellow"),("banquero","Banquero: cambio de monedas","librarian","gold"),("sanadora","Sanadora","cleric","white"),("sacerdote","Sacerdote","cleric","yellow"),("capitan","Capitán de la guardia","fletcher","red"),("inmobiliaria","Inmobiliaria: terrenos y casas","cartographer","gold"),("rey","El Rey","librarian","gold")])
S,O,X="magic_coins:silver_coin","magic_coins:gold_coin","magic_coins:crystal_coin"
def T(k,rows): return "\n".join(f'function isekai:c/t {{k:"{k}",b:"{b}",n:{n},s:"{s}",c:{c}}}' for b,n,s,c in rows)
def buy(k,s): 
    r=[]
    for it in s.split():
        q,i,cn=(it.split(",")+["1"])[:3]; r.append((S if q[0]!="o" else O,(int(q.strip("o"))*2 if k in ("herrero","rey","capitan","maga","aventurero") else (int(q.strip("o"))*3+1)//2),i,int(cn)))
    return T(k,r)
def sell(k,s):
    r=[]
    for it in s.split():
        i,n,g=it.split(","); r.append((i,int(n),S,int(g)))
    return T(k,r)
tr=[buy("herrero","12,iron_sword 14,iron_pickaxe 12,iron_axe 8,shield 20,iron_helmet 32,iron_chestplate 28,iron_leggings 16,iron_boots 6,iron_ingot,4 14,magistuarmory:iron_bastardsword 18,magistuarmory:iron_claymore 20,magistuarmory:iron_zweihander 16,magistuarmory:iron_heavywarhammer 16,magistuarmory:iron_concavehalberd 12,magistuarmory:iron_estoc 10,magistuarmory:steel_ingot,2 o3,diamond_sword o3,diamond_pickaxe o8,diamond_chestplate"),
buy("maga","6,irons_spellbooks:arcane_essence 8,irons_spellbooks:common_ink o2,irons_spellbooks:iron_spell_book 10,ender_pearl 5,experience_bottle,2 20,enchanting_table 6,lapis_lazuli,12"),
buy("posadera","4,white_bed 3,milk_bucket 5,cooked_beef,8 6,honey_bottle,3 4,campfire 8,cake"),
buy("cocinera","2,bread,6 3,baked_potato,8 5,cooked_beef,8 4,pumpkin_pie,4 6,golden_carrot,6 20,golden_apple"),
buy("constructor","3,stone_bricks,32 3,oak_log,16 3,spruce_log,16 3,cherry_log,16 4,glass,32 4,bricks,32 5,quartz_block,16 4,deepslate_bricks,32 4,white_concrete,32 5,lantern,8 4,sandstone,32 4,mud_bricks,32"),
buy("aventurero","o1,sophisticatedbackpacks:backpack o2,sophisticatedbackpacks:pickup_upgrade 2,torch,16 30,saddle 5,oak_boat 10,bow 4,arrow,16 6,compass 15,name_tag"),
sell("gremio","tensura:low_quality_magic_crystal,2,1 tensura:medium_quality_magic_crystal,1,4 tensura:high_quality_magic_crystal,1,15 rotten_flesh,16,1 bone,16,2 string,16,2 gunpowder,8,3 ender_pearl,2,4 iron_ingot,8,3 diamond,1,12"),
T("banquero",[(S,50,O,1),(O,1,S,50),(O,50,X,1),(X,1,O,50),("gold_ingot",2,S,3),("emerald",1,S,4)]),
buy("sanadora","20,golden_apple 6,golden_carrot,6 5,honey_bottle,3 3,milk_bucket 6,glistering_melon_slice,4"),
buy("sacerdote","o4,totem_of_undying 5,experience_bottle,2 4,candle,8 25,enchanted_golden_apple"[:0]+"o4,totem_of_undying 5,experience_bottle,2 4,candle,8 6,bell"),
buy("capitan","8,shield 15,crossbow 4,arrow,16 6,spectral_arrow,8 25,chainmail_chestplate 12,magistuarmory:iron_pike 14,magistuarmory:iron_morgenstern 14,magistuarmory:iron_heatershield 14,magistuarmory:longbow 25,magistuarmory:heavy_crossbow 25,magistuarmory:kettlehat 25,magistuarmory:knight_chestplate"),
buy("rey","o10,beacon o6,netherite_scrap o15,elytra o3,diamond_block o2,enchanting_table")]
lore=lambda n,col,ls:'"minecraft:enchantment_glint_override":true,"minecraft:custom_name":\'{"text":"%s","color":"%s","italic":false}\',"minecraft:lore":[%s]'%(n,col,",".join("'{\"text\":\"%s\",\"color\":\"gray\",\"italic\":false}'"%l for l in ls))
def pap(t,g,n,col,*ls): return f'data modify storage isekai:n inmobiliaria append value {{maxUses:999999,rewardExp:0b,buy:{{id:"{O}",count:{g}}},sell:{{id:"minecraft:paper",count:1,components:{{"minecraft:custom_data":{{isekai:"{t}"}},{lore(n,col,ls)}}}}}}}'
tr+=[pap("terreno",3,"Título de Terreno","gold","Tenlo en la mano y agáchate: +1 terreno (16x16)"),pap("casa",5,"Plano de Casa Pequeña","aqua","En un terreno libre, tenlo en la mano y agáchate","Reemplaza todo lo que haya en ese terreno (16x16)"),pap("casa_grande",12,"Plano de Casa Grande","light_purple","En un terreno libre, tenlo en la mano y agáchate","Reemplaza todo lo que haya en ese terreno (16x16)")]
# Recompra por oficio. Los lotes de materiales pagan menos que su coste.
for oficio,productos in {
    "herrero":"iron_ingot,4,3 iron_sword,1,2 iron_pickaxe,1,3 diamond,1,12",
    "maga":"lapis_lazuli,12,3 ender_pearl,2,4",
    "posadera":"white_wool,8,2 honey_bottle,3,2",
    "cocinera":"wheat,12,1 potato,16,1 cooked_beef,8,2",
    "constructor":"stone_bricks,32,1 oak_log,16,1",
    "aventurero":"leather,8,2 feather,16,1",
    "sanadora":"honey_bottle,3,2 glistering_melon_slice,4,2",
    "sacerdote":"candle,8,2 amethyst_shard,12,2",
    "capitan":"arrow,16,2 shield,1,2",
    "rey":"diamond_block,1,48",
    "inmobiliaria":"bricks,32,2 glass,32,2"
}.items():
    tr.append(sell(oficio,productos))
tr.append(buy("gremio","5,torch,16 6,bread,6"))
w("c/datos","\n".join(["# Ciudades, mercaderes y precios. Se lee al encender el servidor"]+C+[npc]+tr))
w("c/t",'data modify storage isekai:n $(k) append value {buy:{id:"$(b)",count:$(n)},sell:{id:"$(s)",count:$(c)},maxUses:999999,rewardExp:0b}')
w("c/npc",'''
data modify storage isekai:n e set from storage isekai:n i.$(k)
data modify storage isekai:n e.vv set from storage isekai:b p.vv
execute align xyz positioned ~.5 ~ ~.5 run function isekai:c/npc2 with storage isekai:n e''')
w("c/npc2",'''
summon villager ~ ~ ~ {Tags:["isekai_c","isekai_npc","isekai_protegido","isekai_nuevo"],Invulnerable:1b,NoAI:1b,Silent:1b,PersistenceRequired:1b,CustomNameVisible:1b,CustomName:'{"text":"$(n)","color":"$(col)","bold":true}',VillagerData:{profession:"$(pr)",level:5,type:"$(vv)"},Xp:250}
data modify entity @e[tag=isekai_nuevo,limit=1,sort=nearest] Offers.Recipes set from storage isekai:n $(k)
tag @e[tag=isekai_nuevo] remove isekai_nuevo''')
w("c/revisar",'''
# Construye la ciudad si falta y hay alguien cerca
execute in overworld if loaded $(x) $(y) $(z) positioned $(x) $(y) $(z) if entity @a[distance=..100] unless block ~ ~ ~ lodestone run function isekai:c/falta {i:$(i),k:$(k)}
execute in overworld if loaded $(x) $(y) $(z) positioned $(x) $(y) $(z) if entity @a[distance=..100] if block ~ ~ ~ lodestone run function isekai:c/guardias_ver with storage isekai:c c$(i)''')
w("c/inicio","setworldspawn $(ix) $(yy) $(iz)")
w("c/falta",'''
execute unless loaded ~48 ~ ~48 run return 0
execute unless loaded ~48 ~ ~-48 run return 0
execute unless loaded ~-48 ~ ~48 run return 0
execute unless loaded ~-48 ~ ~-48 run return 0
function isekai:c/hacer {i:$(i)}''')
w("c/hacer",'''
data modify storage isekai:b p set from storage isekai:c c$(i)
gamerule commandModificationBlockLimit 300000
function isekai:c/ciudad with storage isekai:b p
execute positioned ~ ~1 ~6 run tp @a[distance=..75,tag=!isekai_portal] ~ ~ ~''')
# --- viajes ---
w("viaje",'''
# /trigger viaje : abre el menu. Los botones mandan 11 a 18 (10 + numero de ciudad)
scoreboard players operation @s isekai_v = @s viaje
scoreboard players set @s viaje 0
execute unless score @s isekai_v matches 11..18 run scoreboard players set @s isekai_v 0
execute if score @s isekai_v matches 0 run return run function isekai:viaje_menu
scoreboard players remove @s isekai_v 10
execute unless entity @e[type=marker,tag=isekai_pilar,distance=..9] run scoreboard players set @s isekai_v 0
execute unless score @s isekai_v matches 1.. run return run title @s actionbar {"text":"Acércate al pilar de viaje de una ciudad","color":"red"}
scoreboard players set #ok isekai_t 1
execute if entity @s[tag=isekai_viajo] unless score @s isekai_v = #ev_c isekai_t store result score #ok isekai_t run function isekai:pagar {n:10}
execute if score #ok isekai_t matches 0 run scoreboard players set @s isekai_v 0
execute if score #ok isekai_t matches 0 run return run title @s actionbar {"text":"El viaje cuesta 10 de plata","color":"red"}
tag @s add isekai_viajo
function isekai:viaje_ir''')
w("viaje_ir",'''
# Prepara el destino guardado en isekai_v
execute store result storage isekai:v i int 1 run scoreboard players get @s isekai_v
title @s times 10 60 20
title @s subtitle {"text":"Si la ciudad es nueva, puede tardar unos segundos","color":"gray"}
title @s title {"text":"Abriendo portal...","color":"aqua"}
effect give @s slowness 8 4 true
effect give @s resistance 15 4 true
effect give @s blindness 15 0 true
effect give @s slow_falling 60 0 true
tag @s add isekai_portal
function isekai:viaje_cargar with storage isekai:v
schedule function isekai:viaje_fin 60t replace''')
w("viaje_cargar",'''
data modify storage isekai:v p set from storage isekai:c c$(i)
function isekai:viaje_cargar2 with storage isekai:v p''')
w("viaje_cargar2","# El jugador flota sobre la ciudad: asi el terreno carga sin congelar el servidor\nexecute in overworld run tp @s $(x) 260 $(z)")
w("viaje_fin","execute as @a[scores={isekai_v=1..}] at @s run function isekai:viaje_llegar")
w("viaje_llegar",'''
execute store result storage isekai:v i int 1 run scoreboard players get @s isekai_v
function isekai:viaje_llegar2 with storage isekai:v''')
w("viaje_llegar2",'''
data modify storage isekai:v p set from storage isekai:c c$(i)
function isekai:viaje_tp with storage isekai:v p''')
w("viaje_tp",'''
execute in overworld positioned $(x) $(y) $(z) if loaded ~48 ~ ~48 if loaded ~-48 ~ ~-48 if loaded ~48 ~ ~-48 if loaded ~-48 ~ ~48 run tag @s add isekai_listo
execute if entity @s[tag=!isekai_listo] run return run function isekai:viaje_espera with storage isekai:v p
tag @s remove isekai_listo
execute in overworld positioned $(x) $(y) $(z) unless block ~ ~ ~ lodestone run function isekai:c/hacer {i:$(i)}
execute in overworld run tp @s $(x) $(yy) $(zz) 180 0
scoreboard players set @s ir_iglesia $(i)
execute in overworld run spawnpoint @s $(ix) $(yy) $(iz)
scoreboard players set @s isekai_v 0
effect clear @s slowness
effect clear @s blindness
effect clear @s slow_falling
tag @s remove isekai_portal
title @s subtitle {"text":"Ciudad protegida","color":"green"}
title @s title {"text":"$(n)","color":"gold"}
execute in overworld positioned $(x) $(y) $(z) run playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.3 1.6''')
def click(i,cmd,txt,col): return '{"text":"%s","color":"%s","clickEvent":{"action":"run_command","value":"/trigger %s set %d"},"hoverEvent":{"action":"show_text","contents":"Tócalo para elegir"}}'%(txt,col,cmd,10+i)
w("viaje_espera",'''
execute in overworld run tp @s $(x) 260 $(z)
effect give @s blindness 15 0 true
effect give @s slow_falling 60 0 true
effect give @s resistance 15 4 true
title @s actionbar {"text":"Preparando la ciudad...","color":"aqua"}
schedule function isekai:viaje_fin 20t replace''')
ANCHO={**{c:6 for c in "ABCDEFGHJKLMNOPQRSTUVWXYZabcdeghjmnopqrsuvwxyz"},"i":2,"l":3,"t":4,"f":5,"k":5,"I":4}
def hueco(n):  # n pixeles: espacios normales (4) y en negrita (5)
    b=next(b for b in range(9) if n-5*b>=0 and (n-5*b)%4==0); a=(n-5*b)//4
    return [t for t in('{"text":"%s"}'%(" "*a) if a else "",'{"text":"%s","bold":true}'%(" "*b) if b else "") if t]
def boton(i,cmd):
    t=NM[i]; f=88-sum(ANCHO[c] for c in t); e=',"color":"gold"'
    return ('{"text":"[","color":"gold","clickEvent":{"action":"run_command","value":"/trigger %s set %d"},"hoverEvent":{"action":"show_text","contents":"Tócalo para elegir"},"extra":[%s]}'%(cmd,11+i,",".join(hueco(f//2)+['{"text":"%s"}'%t]+hueco(f-f//2)+['{"text":"]"}'])))
RAYA='tellraw @s {"text":"                                                            ","color":"dark_gray","strikethrough":true}'
def menu(cmd,tit,sub,der): return [RAYA,'tellraw @s {"text":"%s","color":"yellow"}'%tit,'tellraw @s {"text":"%s","color":"gray"}'%sub]+['tellraw @s ["",%s,{"text":"  %s","color":"white"}]'%(boton(k,cmd),der[k][0].upper()+der[k][1:]) for k in range(8)]
w("viaje_menu","\n".join(menu("viaje","Pilar de viaje","Toca una ciudad. Cuesta 10 de plata.",BI)+['execute if entity @s[tag=!isekai_viajo] run tellraw @s {"text":"Tu primer viaje es gratis.","color":"green"}',RAYA]))
w("raza_menu","\n".join(menu("raza","Elige tu raza","Toca la ciudad de tu raza. Gratis y una sola vez: ahí revivirás.",RZ)+[RAYA]))
w("raza",'''
# /trigger raza : abre el menu. Los botones mandan 11 a 18 (10 + numero de ciudad), una sola vez
scoreboard players operation #r isekai_t = @s raza
scoreboard players set @s raza 0
execute if entity @s[tag=isekai_raza] run return run title @s actionbar {"text":"Ya elegiste tu ciudad de origen","color":"red"}
execute unless score #r isekai_t matches 11..18 run return run function isekai:raza_menu
scoreboard players remove #r isekai_t 10
tag @s add isekai_raza
scoreboard players operation @s isekai_casa = #r isekai_t
scoreboard players operation @s isekai_v = #r isekai_t
tellraw @s {"text":"Tu ciudad de origen quedó guardada.","color":"green"}
function isekai:viaje_ir''')
w("pagar",'''
# Cobra n de plata (usa oro y da cambio si hace falta). Devuelve 1 si pago
execute store result score #s isekai_t run clear @s magic_coins:silver_coin 0
execute store result score #o isekai_t run clear @s magic_coins:gold_coin 0
scoreboard players set #n isekai_t $(n)
execute if score #s isekai_t >= #n isekai_t run clear @s magic_coins:silver_coin $(n)
execute if score #s isekai_t >= #n isekai_t run return 1
scoreboard players set #g isekai_t 0
execute store result score #g isekai_t run function isekai:pagar_oro
return run scoreboard players get #g isekai_t''')
w("pagar_oro",'''
execute if score #o isekai_t matches 0 run return 0
scoreboard players remove #o isekai_t 1
scoreboard players add #s isekai_t 50
clear @s magic_coins:gold_coin 1
give @s magic_coins:silver_coin 50
execute if score #s isekai_t < #n isekai_t run return run function isekai:pagar_oro
execute store result storage isekai:v n int 1 run scoreboard players get #n isekai_t
function isekai:pagar_quita with storage isekai:v
return 1''')
w("pagar_quita","clear @s magic_coins:silver_coin $(n)")
# --- forja ---
w("forjar",'''
# /trigger forjar : mejora el arma o la armadura que llevas en la mano (hasta +10)
scoreboard players set @s forjar 0
execute unless entity @e[type=marker,tag=isekai_forja,distance=..9] run return run title @s actionbar {"text":"Ve a la Herrería y Forja de una ciudad","color":"red"}
data modify storage isekai:f k set value ""
execute if items entity @s weapon.mainhand #isekai:forja_arma run data modify storage isekai:f k set value "forja_arma"
execute if items entity @s weapon.mainhand #isekai:forja_armadura run data modify storage isekai:f k set value "forja_armadura"
execute if data storage isekai:f {k:""} run return run title @s actionbar {"text":"Pon en tu mano un arma o una pieza de armadura","color":"red"}
function isekai:forjar_nivel with storage isekai:f
execute if score #l isekai_t matches 10.. run return run title @s actionbar {"text":"Ya está al máximo: +10","color":"gold"}
execute store result score #m isekai_t run clear @s iron_ingot 0
execute if score #l isekai_t matches 5.. store result score #m isekai_t run clear @s diamond 0
execute if score #l isekai_t matches ..4 if score #m isekai_t matches ..3 run return run tellraw @s {"text":"Te faltan 4 lingotes de hierro.","color":"red"}
execute if score #l isekai_t matches 5.. if score #m isekai_t matches ..1 run return run tellraw @s {"text":"Desde +5 hacen falta 2 diamantes.","color":"red"}
execute store result score #ok isekai_t run function isekai:pagar with storage isekai:f
execute if score #ok isekai_t matches 0 run return run tellraw @s ["",{"text":"No te alcanza. Esta mejora cuesta (plata): ","color":"red"},{"nbt":"n","storage":"isekai:f","color":"gold"}]
execute if score #l isekai_t matches ..4 run clear @s iron_ingot 4
execute if score #l isekai_t matches 5.. run clear @s diamond 2
execute store result score #d isekai_t run random value 1..100
scoreboard players operation #d isekai_t += #l7 isekai_t
execute if score #l isekai_t matches 3.. if score #d isekai_t matches 101.. run playsound entity.item.break player @s
execute if score #l isekai_t matches 3.. if score #d isekai_t matches 101.. run return run title @s actionbar {"text":"La forja falló. El objeto no se dañó.","color":"red"}
function isekai:forjar_ok with storage isekai:f''')
w("forjar_nivel",'''
scoreboard players set #l isekai_t 0
execute store result score #l isekai_t run data get entity @s SelectedItem.components."minecraft:enchantments".levels."isekai:$(k)"
scoreboard players set #7 isekai_t 7
scoreboard players operation #l7 isekai_t = #l isekai_t
scoreboard players operation #l7 isekai_t *= #7 isekai_t
scoreboard players add #l isekai_t 1
execute store result storage isekai:f n int 8 run scoreboard players get #l isekai_t
scoreboard players remove #l isekai_t 1''')
w("forjar_ok",'''
item modify entity @s weapon.mainhand {function:"minecraft:set_enchantments",enchantments:{"isekai:$(k)":1},add:true}
playsound block.anvil.use player @s
particle flame ~ ~1 ~ .4 .4 .4 .05 30
title @s actionbar {"text":"¡Forja lograda! Tu equipo es más fuerte","color":"gold"}
advancement grant @s only isekai:forja''')
ench=lambda d,sup,slot,eff:{"description":{"text":d,"color":"gold"},"supported_items":sup,"weight":1,"max_level":10,"min_cost":{"base":1,"per_level_above_first":1},"max_cost":{"base":2,"per_level_above_first":1},"anvil_cost":2,"slots":slot,"effects":eff}
lin=lambda b,p:{"type":"minecraft:add","value":{"type":"minecraft:linear","base":b,"per_level_above_first":p}}
j("enchantment/forja_arma",ench("Forja","#isekai:forja_arma",["mainhand"],{"minecraft:damage":[{"effect":lin(1,0.8)}]}))
j("enchantment/forja_armadura",ench("Forja","#isekai:forja_armadura",["armor"],{"minecraft:damage_protection":[{"effect":lin(0.6,0.5)}]}))
opt=lambda *a:{"values":[{"id":x,"required":False} for x in a]}
j("tags/item/forja_arma",opt("#minecraft:swords","#minecraft:axes","#minecraft:enchantable/weapon","#minecraft:enchantable/trident","#c:tools/melee_weapon"))
j("tags/item/forja_armadura",opt("#minecraft:enchantable/armor","#c:armors"))
imp={"criteria":{"x":{"trigger":"minecraft:impossible"}}}
for a in("mazmorra","forja","ciudad","incursion","diaria"): j("advancement/"+a,imp)
# --- misiones diarias ---
K=lambda t,o,n:(t,o,n)
MI=[K("Derrota zombis","killed:minecraft.zombie",12),K("Derrota esqueletos","killed:minecraft.skeleton",10),K("Derrota arañas","killed:minecraft.spider",8),K("Derrota creepers","killed:minecraft.creeper",6),K("Derrota slimes de Tensura","killed:tensura.slime",6),K("Derrota lobos terribles","killed:tensura.direwolf",4),K("Derrota goblins","killed:tensura.goblin",5),K("Derrota criaturas","custom:minecraft.mob_kills",30),
K("Mina piedra","mined:minecraft.stone",96),K("Mina carbón","mined:minecraft.coal_ore",16),K("Mina hierro","mined:minecraft.iron_ore",12),K("Tala robles","mined:minecraft.oak_log",32),K("Mina cobre","mined:minecraft.copper_ore",16),K("Cosecha trigo","mined:minecraft.wheat",24),K("Mina pizarra profunda","mined:minecraft.deepslate",64),K("Pesca","custom:minecraft.fish_caught",6),
K("Hornea pan","crafted:minecraft.bread",8),K("Comercia con mercaderes","custom:minecraft.traded_with_villager",5),K("Cría animales","custom:minecraft.animals_bred",4),K("Encanta un objeto","custom:minecraft.enchant_item",1),K("Fabrica antorchas","crafted:minecraft.torch",32),K("Fabrica flechas","crafted:minecraft.arrow",16),K("Fabrica faroles","crafted:minecraft.lantern",4),K("Salta","custom:minecraft.jump",200)]
w("misiones_datos","\n".join(["# Lista de misiones diarias: 8 de caza, 8 de recolección, 8 de oficio"]+[f"scoreboard objectives add im{i} minecraft.{o}" for i,(t,o,n) in enumerate(MI)]+["data modify storage isekai:m l set value ["+",".join(f'{{t:"{t}",o:"im{i}",n:{n},h:{i//8+1},g:{15+5*(i//8)}}}' for i,(t,o,n) in enumerate(MI))+"]"]))
w("misiones_dia",'''
# Elige 3 misiones nuevas (cada hora de juego = 3 dias del mundo)
scoreboard players operation #dia isekai_t = #d isekai_dia
execute store result storage isekai:m a int 1 run random value 0..7
execute store result storage isekai:m b int 1 run random value 8..15
execute store result storage isekai:m c int 1 run random value 16..23
function isekai:misiones_elige with storage isekai:m''')
w("misiones_elige",'''
data modify storage isekai:m h1 set from storage isekai:m l[$(a)]
data modify storage isekai:m h2 set from storage isekai:m l[$(b)]
data modify storage isekai:m h3 set from storage isekai:m l[$(c)]''')
w("misiones_jugador",'''
# Revisa el avance de cada jugador
execute unless score @s isekai_dia = #dia isekai_t run function isekai:misiones_nuevas
function isekai:misiones_ver with storage isekai:m h1
function isekai:misiones_ver with storage isekai:m h2
function isekai:misiones_ver with storage isekai:m h3
execute if score @s misiones matches 1.. run function isekai:misiones_lista''')
w("misiones_nuevas",'''
scoreboard players operation @s isekai_dia = #dia isekai_t
scoreboard players set @s isekai_hechas 0
function isekai:misiones_base with storage isekai:m h1
function isekai:misiones_base with storage isekai:m h2
function isekai:misiones_base with storage isekai:m h3
function isekai:misiones_lista''')
w("misiones_base",'''
scoreboard players add @s $(o) 0
scoreboard players operation @s isekai_b$(h) = @s $(o)
scoreboard players set @s isekai_h$(h) 0''')
w("misiones_ver",'''
execute if score @s isekai_h$(h) matches 1 run return 0
scoreboard players operation #p isekai_t = @s $(o)
scoreboard players operation #p isekai_t -= @s isekai_b$(h)
scoreboard players operation @s isekai_p$(h) = #p isekai_t
execute if score #p isekai_t matches $(n).. run function isekai:misiones_ok with storage isekai:m h$(h)''')
w("misiones_ok",'''
scoreboard players set @s isekai_h$(h) 1
scoreboard players add @s isekai_hechas 1
execute if entity @s[tag=socio_aventura] run scoreboard players add @s meritos 1
give @s magic_coins:silver_coin $(g)
experience add @s 40 points
playsound entity.player.levelup player @s
tellraw @s {"text":"Misión diaria completada: $(t). +$(g) de plata","color":"green"}
execute if score @s isekai_hechas matches 3 run give @s magic_coins:gold_coin 1
execute if score @s isekai_hechas matches 3 run advancement grant @s only isekai:diaria
execute if score @s isekai_hechas matches 3 run tellraw @s {"text":"¡Las 3 misiones del día! Premio extra: +1 de oro","color":"gold"}''')
w("misiones_lista",'''
scoreboard players set @s misiones 0
tellraw @s {"text":"\\n== Misiones del día ==","color":"yellow","bold":true}
function isekai:misiones_linea with storage isekai:m h1
function isekai:misiones_linea with storage isekai:m h2
function isekai:misiones_linea with storage isekai:m h3
tellraw @s {"text":"Míralas cuando quieras con /trigger misiones","color":"gray"}''')
w("misiones_linea",'''
execute if score @s isekai_h$(h) matches 1 run return run tellraw @s {"text":" ✔ $(t)","color":"green"}
tellraw @s ["",{"text":" • $(t): ","color":"white"},{"score":{"name":"@s","objective":"isekai_p$(h)"},"color":"aqua"},{"text":"/$(n)","color":"aqua"},{"text":"  (+$(g) plata)","color":"gray"}]''')
# --- incursiones ---
w("evento_empieza",'''
# Una ciudad al azar es atacada fuera de su puerta sur
execute store result score #ev_c isekai_t run random value 1..8
execute store result score #ev_t isekai_t run random value 1..4
scoreboard players set #ev isekai_t 1
scoreboard players set #ev_o isekai_t 0
scoreboard players set #ev_s isekai_t 1200
execute store result storage isekai:v i int 1 run scoreboard players get #ev_c isekai_t
function isekai:evento_datos with storage isekai:v
function isekai:evento_aviso with storage isekai:e p''')
w("evento_datos","data modify storage isekai:e p set from storage isekai:c c$(i)")
w("evento_aviso",'''
bossbar add isekai:ev {"text":"Incursión"}
bossbar set isekai:ev name {"text":"Incursión en $(n): defiende la puerta sur","color":"red"}
bossbar set isekai:ev color red
bossbar set isekai:ev max 1200
bossbar set isekai:ev players @a
execute as @a at @s run playsound event.raid.horn player @s ~ ~ ~ 60
tellraw @a ["",{"text":"\\n¡INCURSIÓN en $(n)! ","color":"red","bold":true},{"text":"Los monstruos se reúnen fuera de la puerta sur. Hay 10 minutos. Sus alrededores ya NO son seguros. La guardia ya está peleando. Viajar ahí es gratis desde cualquier pilar.","color":"yellow"}]''')
w("evento",'''
# Bucle de la incursion (dos veces por segundo)
scoreboard players remove #ev_s isekai_t 1
execute store result bossbar isekai:ev value run scoreboard players get #ev_s isekai_t
bossbar set isekai:ev players @a
execute if score #ev_s isekai_t matches ..0 run return run function isekai:evento_fin {t:"La incursión terminó: los monstruos se retiraron.",c:"gray"}
function isekai:evento_lugar with storage isekai:e p''')
w("evento_lugar","execute in overworld positioned $(x) $(y) $(z) positioned ~ ~ ~$(e) if loaded ~ ~ ~ positioned over motion_blocking_no_leaves if entity @a[distance=..90,gamemode=!spectator] run function isekai:evento_aqui")
w("evento_aqui",'''
scoreboard players set #10 isekai_t 10
scoreboard players operation #t isekai_t = #ev_s isekai_t
scoreboard players operation #t isekai_t %= #10 isekai_t
execute if score #t isekai_t matches 0 run function isekai:evento_guardias
scoreboard players set #2 isekai_t 2
scoreboard players operation #t isekai_t %= #2 isekai_t
execute if score #t isekai_t matches 0 run function isekai:evento_jefe
scoreboard players set #40 isekai_t 40
scoreboard players operation #t isekai_t = #ev_s isekai_t
scoreboard players operation #t isekai_t %= #40 isekai_t
execute if score #t isekai_t matches 0 run function isekai:evento_rezagados
function isekai:evento_oleada''')
G="@e[type=guardvillagers:guard,tag=isekai_guardia"
w("evento_jefe",f"execute as @e[tag=isekai_jefe,distance=..90] at @s if entity {G},distance=..6] run function isekai:evento_golpe")
w("evento_golpe",'''
# La guardia le quita 10 de vida por segundo al jefe. Directo, para que no se cure ni anule los golpes de los jugadores
execute store result score #h isekai_t run data get entity @s Health
scoreboard players remove #h isekai_t 10
execute if score #h isekai_t matches ..0 run return run kill @s
execute store result entity @s Health float 1 run scoreboard players get #h isekai_t
particle minecraft:crit ~ ~1.5 ~ .5 .5 .5 .2 12''')
w("evento_rezagados",f"# Cada 20 segundos: el que se perdio vuelve a la puerta\nexecute as @e[tag=isekai_ev,distance=..90] at @s unless entity {G},distance=..14] unless entity @a[distance=..14] run tag @s add isekai_lejos\ntp @e[tag=isekai_lejos,distance=..120] ~ ~1 ~\ntag @e[tag=isekai_lejos] remove isekai_lejos")
w("evento_guardias",f'''
# Cada 5 segundos: refuerzos hasta 8, animo para los guardias, y ambos bandos se buscan
execute store result score #g isekai_t if entity {G},tag=isekai_refuerzo,distance=..90]
execute if score #g isekai_t matches ..6 positioned ~3 ~ ~-10 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {{t:"isekai_refuerzo"}}
execute if score #g isekai_t matches ..7 positioned ~-3 ~ ~-10 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {{t:"isekai_refuerzo"}}
execute if score #g isekai_t matches ..5 positioned ~6 ~ ~-10 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {{t:"isekai_refuerzo"}}
execute if score #g isekai_t matches ..4 positioned ~-6 ~ ~-10 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {{t:"isekai_refuerzo"}}
effect give {G},distance=..90] strength 7 1 true
effect give {G},distance=..90] resistance 7 2 true
effect give {G},distance=..90] regeneration 7 1 true
effect give {G},distance=..90] speed 7 0 true
execute as {G},distance=..90] at @s if entity @e[tag=isekai_ev,distance=..48] run damage @s 0.01 minecraft:mob_attack by @e[tag=isekai_ev,distance=..48,limit=1,sort=nearest]
execute as @e[tag=isekai_ev,distance=..90] at @s if entity {G},distance=..5] run damage @s 6 minecraft:mob_attack by {G},distance=..5,limit=1,sort=nearest]''')
w("evento_oleada",'''
execute if entity @e[tag=isekai_ev,distance=..120] run return run execute as @e[tag=isekai_ev,distance=35..120] run tp @s ~ ~1 ~
execute if score #ev_o isekai_t matches 4.. run return run function isekai:evento_gana
scoreboard players add #ev_o isekai_t 1
title @a[distance=..100] actionbar ["",{"text":"Oleada ","color":"red"},{"score":{"name":"#ev_o","objective":"isekai_t"},"color":"gold"},{"text":" de 4","color":"red"}]
playsound event.raid.horn hostile @a[distance=..100] ~ ~ ~ 20
execute if score #ev_t isekai_t matches 1 run function isekai:evento_m {a:"zombie",b:"skeleton",c:"husk",j:"irons_spellbooks:necromancer"}
execute if score #ev_t isekai_t matches 2 run function isekai:evento_m {a:"tensura:goblin",b:"tensura:direwolf",c:"tensura:orc",j:"tensura:orc_lord"}
execute if score #ev_t isekai_t matches 3 run function isekai:evento_m {a:"pillager",b:"vindicator",c:"witch",j:"ravager"}
execute if score #ev_t isekai_t matches 4 run function isekai:evento_m {a:"spider",b:"tensura:black_spider",c:"tensura:giant_ant",j:"tensura:knight_spider"}
effect give @e[tag=isekai_ev,distance=..60] glowing 600 0 true''')
SM=lambda e,x,z:f'execute positioned ~{x} ~ ~{z} positioned over motion_blocking_no_leaves run summon $({e}) ~ ~1 ~ {{Tags:["isekai_ev"],PersistenceRequired:1b}}'
w("evento_m","\n".join([SM("a",-4,0),SM("a",4,0),SM("a","",-5),SM("b",-6,5),SM("b",6,5)]+["execute if score #ev_o isekai_t matches 2.. run "+SM("c",-3,7),"execute if score #ev_o isekai_t matches 3.. run "+SM("c",3,7),"execute if score #ev_o isekai_t matches 4 run "+SM("j","",9).replace('"isekai_ev"','"isekai_ev","isekai_jefe"').replace("Persis","CustomName:'{\"text\":\"Jefe de la incursión\",\"color\":\"dark_red\"}',Persis")]))
w("evento_gana",'''
scoreboard players add @a[distance=..100,tag=socio_aventura,gamemode=!spectator] meritos 3
give @a[distance=..100] magic_coins:gold_coin 2
give @a[distance=..100] magic_coins:silver_coin 20
experience add @a[distance=..100] 200 points
advancement grant @a[distance=..100] only isekai:incursion
execute as @a[distance=..100] at @s run playsound ui.toast.challenge_complete player @s
summon firework_rocket ~ ~2 ~
function isekai:evento_fin {t:"¡Incursión derrotada! Los defensores ganan 2 de oro, 20 de plata y experiencia.",c:"gold"}''')
w("evento_fin",'''
tellraw @a {"text":"$(t)","color":"$(c)","bold":true}
bossbar remove isekai:ev
execute as @e[tag=isekai_ev] at @s run tp @s ~ -400 ~
execute as @e[tag=isekai_refuerzo] at @s run tp @s ~ -400 ~
scoreboard players set #ev isekai_t 0
scoreboard players set #ev_c isekai_t 0
scoreboard players set #ev_n isekai_t 3600''')
# --- bucle ---
w("cargar",'''
# Al encender el servidor
scoreboard objectives add isekai_t dummy
scoreboard objectives add isekai_cd dummy
scoreboard objectives add isekai_v dummy
scoreboard objectives add isekai_casa dummy
scoreboard objectives add isekai_dia dummy
scoreboard objectives add isekai_hechas dummy
scoreboard objectives add banco trigger
scoreboard objectives add hospedaje trigger
scoreboard objectives add gremio trigger
scoreboard objectives add saldo dummy
scoreboard objectives add espacios dummy
scoreboard objectives add salida dummy
scoreboard objectives add meritos dummy
scoreboard objectives add ir_iglesia dummy
scoreboard objectives add dormir minecraft.custom:minecraft.sleep_in_bed
scoreboard objectives add hogar trigger
scoreboard objectives add viaje trigger
scoreboard objectives add raza trigger
scoreboard objectives add forjar trigger
scoreboard objectives add misiones trigger
'''+"\n".join(f"scoreboard objectives add isekai_{k}{i} dummy" for i in(1,2,3) for k in "bhp")+'''
gamerule sendCommandFeedback false
gamerule spawnRadius 0
gamerule mobGriefing false
gamerule commandModificationBlockLimit 300000
function isekai:c/datos
function isekai:c/inicio with storage isekai:c c1
function isekai:misiones_datos
function isekai:gremio/cargar
scoreboard players set #ev isekai_t 0
scoreboard players set #ev_c isekai_t 0
scoreboard players add #ev_n isekai_t 0
execute if score #ev_n isekai_t matches 0 run scoreboard players set #ev_n isekai_t 2400
bossbar remove isekai:ev
schedule function isekai:zona_segura 10t replace
schedule function isekai:lento 60t replace''')
w("lento","""
# Cada 5 segundos: ciudades, dia de misiones y turno de incursion
schedule function isekai:lento 100t replace
execute unless entity @a run return 0
"""+"\n".join(f"function isekai:c/revisar with storage isekai:c c{i}" for i in range(1,9))+"""
execute store result score #d isekai_dia run time query gametime
scoreboard players set #hora isekai_t 72000
scoreboard players operation #d isekai_dia /= #hora isekai_t
scoreboard players add #d isekai_dia 1
execute unless score #dia isekai_t = #d isekai_dia run function isekai:misiones_dia
execute if score #ev isekai_t matches 0 as @e[tag=isekai_refuerzo] at @s run tp @s ~ -400 ~
execute if score #ev isekai_t matches 0 as @e[tag=isekai_ev] at @s run tp @s ~ -400 ~
execute if score #ev isekai_t matches 0 run scoreboard players remove #ev_n isekai_t 10
execute if score #ev isekai_t matches 0 if score #ev_n isekai_t matches ..0 run function isekai:evento_empieza""")
old=open(F+"/zona_segura.mcfunction").read().split("\n")
w("zona_segura",'''
# Bucle principal (dos veces por segundo)
schedule function isekai:zona_segura 10t replace
execute unless entity @a run return 0
tag @a remove isekai_ahora
tag @a remove isekai_ciu
tag @a remove isekai_asedio
'''+"\n".join(f"function isekai:zona_c with storage isekai:c c{i}" for i in range(1,9))+'''
title @a[tag=isekai_ahora,tag=!isekai_dentro] actionbar {"text":"Entras en una zona segura","color":"green"}
title @a[tag=!isekai_ahora,tag=isekai_dentro,tag=!isekai_asedio] actionbar {"text":"Sales de la zona segura: cuidado","color":"red"}
title @a[tag=isekai_asedio,tag=!isekai_alerta] actionbar {"text":"¡La horda ataca! Esta zona ya no es segura","color":"red"}
tag @a[tag=isekai_asedio] add isekai_alerta
tag @a[tag=!isekai_asedio] remove isekai_alerta
tag @a[tag=isekai_ahora] add isekai_dentro
tag @a[tag=!isekai_ahora] remove isekai_dentro
# Dentro de la muralla nadie rompe ni pone bloques (modo aventura); al salir vuelve supervivencia
tag @a[tag=isekai_ciu,gamemode=survival] add isekai_av
gamemode adventure @a[tag=isekai_ciu,gamemode=survival]
gamemode survival @a[tag=isekai_av,tag=!isekai_ciu,gamemode=adventure]
tag @a[tag=!isekai_ciu] remove isekai_av
# Hospital: cura. Iglesia: bendicion
execute at @e[type=marker,tag=isekai_hospital] run effect give @a[distance=..6] regeneration 4 2
execute at @e[type=marker,tag=isekai_hospital] run effect clear @a[distance=..6] poison
execute at @e[type=marker,tag=isekai_hospital] run effect clear @a[distance=..6] wither
execute at @e[type=marker,tag=isekai_iglesia] run effect give @a[distance=..9] luck 600 0
execute at @e[type=marker,tag=isekai_iglesia] run effect give @a[distance=..9] absorption 300 1
# Campamentos de mazmorra (radio 10)
'''+"\n".join(l for l in old if "isekai_campamento" in l)+'''
execute as @a at @s run function isekai:jugador
execute if score #ev isekai_t matches 1 run function isekai:evento''')
old=open(F+"/jugador.mcfunction").read(); 
maz=old[old.index("# Mazmorras"):old.index("# Al volver")]; pap_=old[old.index("# Titulos de"):].replace("isekai_prot","isekai_ahora")
w("jugador",'''
# Se ejecuta como cada jugador, 2 veces por segundo
execute at @e[type=marker,tag=isekai_plaza,distance=..35,limit=1,sort=nearest] run function isekai:servicios
scoreboard players set @s banco 0
scoreboard players set @s hospedaje 0
scoreboard players set @s gremio 0
scoreboard players enable @s banco
scoreboard players enable @s hospedaje
scoreboard players enable @s gremio
scoreboard players enable @s hogar
scoreboard players enable @s viaje
scoreboard players enable @s raza
scoreboard players enable @s forjar
scoreboard players enable @s misiones
scoreboard players add @s isekai_cd 0
scoreboard players add @s isekai_casa 0
execute if score @s isekai_cd matches 1.. run scoreboard players remove @s isekai_cd 1
execute if score @s hogar matches 1.. run function isekai:hogar
execute if score @s viaje matches 1.. run function isekai:viaje
execute if score @s raza matches 1.. run function isekai:raza
execute if score @s forjar matches 1.. run function isekai:forjar
execute if score #dia isekai_t matches 1.. run function isekai:misiones_jugador

# Pilar, forja y gremio: menu al acercarse
execute if entity @s[tag=!isekai_cerca] if entity @e[type=marker,tag=isekai_pilar,distance=..5] run function isekai:cerca_pilar
execute if entity @s[tag=!isekai_cerca] if entity @e[type=marker,tag=isekai_forja,distance=..5] run function isekai:cerca_forja
execute if entity @s[tag=!isekai_cerca] if entity @e[type=marker,tag=isekai_gremio,distance=..5] run function isekai:cerca_gremio
execute unless entity @e[type=marker,tag=isekai_pilar,distance=..9] unless entity @e[type=marker,tag=isekai_forja,distance=..9] unless entity @e[type=marker,tag=isekai_gremio,distance=..9] run tag @s remove isekai_cerca

'''+maz+'''# Al volver a una ciudad, vincula su iglesia
execute if score @s dormir matches 1.. run function isekai:iglesia_dormir
execute unless entity @e[type=marker,tag=isekai_plaza,distance=..72] run tag @s remove iglesia_local
execute if entity @s[tag=!iglesia_local] if entity @e[type=marker,tag=isekai_plaza,distance=..60] run function isekai:respawn_ciudad
execute if entity @s[tag=isekai_en_camp] if entity @e[type=marker,tag=isekai_plaza,distance=..48] run function isekai:respawn_ciudad

'''+pap_)
w("cerca_pilar",'''
tag @s add isekai_cerca
advancement grant @s only isekai:ciudad
execute if entity @s[tag=!isekai_raza] run return run function isekai:raza_menu
function isekai:viaje_menu''')
w("cerca_forja",'''
tag @s add isekai_cerca
tellraw @s ["",{"text":"\\n== Forja ==\\n","color":"gold","bold":true},{"text":"Pon en tu mano un arma o armadura y toca aquí: ","color":"yellow"},{"text":"[FORJAR]","color":"green","bold":true,"clickEvent":{"action":"run_command","value":"/trigger forjar set 1"}},{"text":"\\nCada nivel la hace más fuerte, hasta +10. Pide 4 de hierro (desde +5: 2 diamantes) y plata. Desde +4 puede fallar.","color":"gray"}]''')
w("cerca_gremio",'''
tag @s add isekai_cerca
tellraw @s {"text":"Registro y grupos: /trigger gremio"}
function isekai:misiones_lista''')
w("hogar",'''
# Regreso a tu ciudad de origen (como en Log Horizon): /trigger hogar
scoreboard players set @s hogar 0
execute if score @s isekai_cd matches 1.. run return run title @s actionbar {"text":"Regreso a la ciudad: aún en recarga (15 min)","color":"red"}
scoreboard players set @s isekai_cd 1800
scoreboard players operation @s isekai_v = @s isekai_casa
execute if score @s isekai_v matches 0 run scoreboard players set @s isekai_v 1
tag @s remove isekai_en_camp
function isekai:viaje_ir''')
w("respawn_ciudad",'''
# El jugador revive en la iglesia de la ciudad donde esta
execute at @e[type=marker,tag=isekai_plaza,distance=..60,limit=1,sort=nearest] run spawnpoint @s ~34 ~ ~-18
function isekai:iglesia_recordar
tag @s add iglesia_local
tag @s remove isekai_en_camp
tag @s remove isekai_junto''')
w("bienvenida",'''
give @s sophisticatedbackpacks:backpack
give @s ftbquests:book
give @s stone_sword
give @s stone_pickaxe
give @s bread 16
give @s torch 16
give @s magic_coins:silver_coin 25
tellraw @s {"text":"Bienvenido a Isekai RPG. Has reencarnado en Aurelia, la ciudad inicial.","color":"gold","bold":true}
tellraw @s {"text":"Acércate al pilar del centro: elige la ciudad de tu raza y viaja. En el Gremio están las misiones del día.","color":"yellow"}
tellraw @s {"text":"Protege tu casa: mapa (tecla M) y reclama tus terrenos. Mochila: tecla B. Volver a tu ciudad: /trigger hogar","color":"aqua"}''')
w("campamento_llegar", """
tag @s add isekai_junto
title @s actionbar {"text":"Campamento seguro. Revives en la iglesia.","color":"gold"}
advancement grant @s only isekai:mazmorra""")
for f in("plaza","mercaderes"): 
    p=f"{F}/{f}.mcfunction"; os.path.exists(p) and os.remove(p)
open(R[:-6]+"minecraft"+"/tags/function/load.json","w").write('{"values":["isekai:cargar"]}')

w("zona_c",'''
# Zona de cada ciudad. S = radio seguro. Dentro de la muralla (k) no se construye nunca.
execute in overworld positioned $(x) $(y) $(z) unless entity @a[distance=..400] run return 0
execute in overworld positioned $(x) -64 $(z) positioned ~-$(k) ~ ~-$(k) run tag @a[dx=$(K2),dy=400,dz=$(K2)] add isekai_ciu
execute if score #ev isekai_t matches 1 if score #ev_c isekai_t matches $(i) in overworld positioned $(x) $(y) $(z) run return run tag @a[distance=..$(S)] add isekai_asedio
execute in overworld positioned $(x) $(y) $(z) run function isekai:zona_efecto {S:$(S)}''')
w("zona_efecto",'''
tag @a[distance=..$(S)] add isekai_ahora
effect give @a[distance=..$(S)] minecraft:resistance 3 4 true
# Quita criaturas peligrosas. Respeta animales, mercaderes, mascotas con dueno y criaturas con nombre
execute as @e[type=!#isekai:pacificos,tag=!isekai_npc,tag=!isekai_ev,distance=..$(S)] if data entity @s PersistenceRequired unless data entity @s Owner unless data entity @s CustomName run tp @s ~ -400 ~''')
w("terreno",'''
# Titulo de Terreno: protege los 16x16 donde estas parado, del fondo al cielo. Solo tu y tu gremio lo cambian
execute unless dimension minecraft:overworld run return run title @s actionbar {"text":"Los terrenos solo se compran en el mundo normal","color":"red"}
execute if entity @s[tag=isekai_ciu] run return run title @s actionbar {"text":"Sal de la muralla: aquí el terreno es de la ciudad","color":"red"}
clear @s minecraft:paper[minecraft:custom_data~{isekai:"terreno"}] 1
ftbchunks admin extra_claim_chunks @s add 1
function isekai:reclamar
playsound minecraft:entity.player.levelup player @s
execute if score @s isekai_t matches 1.. run particle minecraft:happy_villager ~ ~1 ~ 6 1 6 0 120
execute if score @s isekai_t matches 1.. run return run tellraw @s ["",{"text":"¡Este terreno ya es tuyo! ","color":"green"},{"text":"16x16 bloques, del fondo al cielo. Nadie más puede romper, poner ni abrir nada aquí. Mira sus bordes en el mapa (tecla M).","color":"gray"}]
tellraw @s {"text":"Este lugar ya tiene dueño. Tu terreno quedó guardado: párate en otro sitio y escribe /ftbchunks claim","color":"yellow"}''')
w("reclamar",'''
# Reclama el terreno donde esta el jugador. Deja en isekai_t cuantos logro
scoreboard players set @s isekai_t 0
execute store result score @s isekai_t run ftbchunks claim''')
p=F+"/casa.mcfunction"; t=open(p).read().replace("tag=isekai_ahora","tag=isekai_ciu").replace("scoreboard players set @s isekai_t 0\nexecute store result score @s isekai_t run ftbchunks claim\n","function isekai:reclamar\n"); open(p,"w").write(t)

open(F+"/borrar.mcfunction","w").write("# Quita una criatura sin dejar botin: cae fuera del mundo y muere (algunas de Tensura no mueren solo por caer)\nexecute at @s run tp @s ~ -400 ~\nkill @s\n")

# Servicios de ciudad. Todas las posiciones parten del marcador de plaza (suelo + 1).
w("servicios", """
execute if score @s hospedaje matches 1..13 run function isekai:posada/recepcion
execute if score @s banco matches 1.. positioned ~-19 ~ ~-12 if entity @s[distance=..7] run function isekai:banco/menu
execute if score @s gremio matches 13..16 run function isekai:gremio/sedes
execute if score @s gremio matches 1..6 positioned ~-19 ~ ~12 if entity @s[distance=..7] run function isekai:gremio/menu
""")
# Solo el servidor calcula las habitaciones y el UUID. Identidad independiente del nombre.
tick = ["execute as @a[tag=!ir_pve] run function isekai:pvp/inicio"]
recepcion = []
reforma = []
for i in range(1,9):
    x,y,z = XYZ[str(i)]
    x,z = x+19,z+12
    # El pasillo ocupa x+2..x+4. Los cuartos quedan al oeste de las puertas.
    tick.append(f"execute in overworld positioned {x-4} {y+6} {z-4} as @a[dx=5,dy=3,dz=8] run function isekai:posada/planta{i}")
    recepcion.append(f"execute positioned {x} {y+1} {z} positioned ~-5 ~ ~-5 if entity @s[dx=10,dy=8,dz=10] positioned ~5 ~ ~5 run return run function isekai:posada/hotel{i}")
    reforma.append(f"execute positioned {x} {y+1} {z} if entity @s[distance=..5] run return run function isekai:posada/reforma{i}")
    w(f"posada/reforma{i}",f"""
execute positioned {x} {y} {z} run function isekai:c/habitaciones with storage isekai:c c{i}
tellraw @s {{"text":"Revisa puertas, tabiques, camas y pasillo."}}
""")
    habitaciones = []
    hotel = ["execute store result score #hoy isekai_t run time query day"]
    libres = []
    for letra,dz in (("A",-2),("B",2)):
        k = f"r{i}{letra}"
        args = f'{{k:"{k}",x:{x},y:{y+1},z:{z},alto:{y+6},puerta:{z+dz},letra:"{letra}"}}'
        habitaciones.append(f"execute positioned {x-4} {y+6} {z+dz-2 if dz<0 else z+1} if entity @s[dx=5,dy=3,dz=3] run return run function isekai:posada/cuarto {args}")
        hotel.extend([
            f"execute unless block ~2 ~5 ~{dz} minecraft:iron_door run return run tellraw @s "+'{"text":"Esta posada necesita la reforma de habitaciones."}',
            f"execute store result score #propio isekai_t run function isekai:posada/propio {{k:\"{k}\"}}",
            f"execute if score #propio isekai_t matches 1 run return run function isekai:posada/cliente {args}"
        ])
        libres.append(f"execute unless score #{k} salida > #hoy isekai_t run return run function isekai:posada/pagar {args}")
    hotel.extend(['execute unless score @s hospedaje matches 1..3 run return run tellraw @s {"text":"Sin reserva aquí. Usa /trigger hospedaje set 1, 2 o 3 para 1, 7 o 30 días por 5, 25 o 90 de plata."}',
                  *libres,'tellraw @s {"text":"Posada completa. No se ha cobrado nada."}'])
    w(f"posada/hotel{i}","\n".join(hotel))
    w(f"posada/planta{i}","\n".join(habitaciones))
w("posada/recepcion","\n".join(recepcion))
w("admin/posada","execute unless dimension minecraft:overworld run return 0\n"+"\n".join(reforma))
w("privacidad","\n".join(tick))
j("../minecraft/tags/function/tick",{"values":["isekai:privacidad"]})
w("pvp/inicio","""
execute store success score #off isekai_t run pvpadmin forceoff @s
execute if score #off isekai_t matches 1 run tag @s add ir_pve
""")
w("posada/propio","""
execute store result score #hoy isekai_t run time query day
execute unless score #$(k) salida > #hoy isekai_t run return 0
execute unless data storage isekai:hotel $(k) run return 0
data modify storage isekai:tmp ocupante set from entity @s UUID
execute store success score #otro isekai_t run data modify storage isekai:tmp ocupante set from storage isekai:hotel $(k)
execute if score #otro isekai_t matches 1 run return 0
return 1
""")
w("posada/cuarto","""
execute store result score #propio isekai_t run function isekai:posada/propio {k:"$(k)"}
execute unless score #propio isekai_t matches 1 run return run tp @s $(x) $(y) $(z)
execute if score @s hospedaje matches 5 run return run tp @s $(x) $(y) $(z)
execute if score @s hospedaje matches 1001.. run function isekai:posada/armario
""")
w("posada/cliente","""
execute if score @s hospedaje matches 4 run return run tp @s $(x) $(alto) $(puerta)
execute if score @s hospedaje matches 11..13 run return run function isekai:posada/pagar {k:"$(k)",letra:"$(letra)"}
tellraw @s ["Cuarto $(letra) · Pagado hasta el amanecer del día ",{"score":{"name":"#$(k)","objective":"salida"}},". Entrar: /trigger hospedaje set 4 · Renovar: 11, 12 o 13."]
""")
w("posada/pagar","\n".join(
    f'execute if score @s hospedaje matches {i+offset} run return run function isekai:posada/reserva {{k:"$(k)",letra:"$(letra)",n:{precio},dias:{dias}}}'
    for offset in (0,10) for i,(precio,dias) in enumerate([(5,1),(25,7),(90,30)],1)))
w("posada/reserva","""
execute store result score #mon isekai_t run clear @s magic_coins:silver_coin 0
execute unless score #mon isekai_t matches $(n).. run return run tellraw @s {"text":"Faltan monedas.","color":"red"}
clear @s magic_coins:silver_coin $(n)
data modify storage isekai:hotel $(k) set from entity @s UUID
execute unless score #$(k) salida > #hoy isekai_t run scoreboard players operation #$(k) salida = #hoy isekai_t
scoreboard players add #$(k) salida $(dias)
tellraw @s ["Cuarto $(letra) · Entrar con /trigger hospedaje set 4 · Pagado hasta el día ",{"score":{"name":"#$(k)","objective":"salida"}}]
""")
# Clave de cuenta derivada del UUID completo. El jugador solo elige el índice.
w("banco/menu", """
scoreboard players add @s saldo 0
execute unless score @s espacios matches 1.. run scoreboard players set @s espacios 540
execute if score @s banco matches 1 run tellraw @s ["Banco · Plata ",{"score":{"name":"@s","objective":"saldo"}}," · Espacios ",{"score":{"name":"@s","objective":"espacios"}}," · /trigger banco set 2 deposita 10, 3 retira 10, 4 compra 540 espacios por 5 oro. Guardar 1001, retirar 10001, consultar 20001 para el espacio 1."]
execute if score @s banco matches 2 run function isekai:banco/deposito
execute if score @s banco matches 3 run function isekai:banco/retiro
execute if score @s banco matches 4 run function isekai:banco/ampliar
execute if score @s banco matches 1001.. run function isekai:banco/espacio
""")
w("banco/deposito", """
execute if score @s saldo matches 2147483638.. run return 0
execute store result score #mon isekai_t run clear @s magic_coins:silver_coin 0
execute if score #mon isekai_t matches ..9 run return run tellraw @s {"text":"Necesitas 10 de plata."}
clear @s magic_coins:silver_coin 10
scoreboard players add @s saldo 10
tellraw @s ["Saldo ",{"score":{"name":"@s","objective":"saldo"}}]
""")
w("banco/retiro", """
execute if data entity @s SelectedItem run return run tellraw @s {"text":"Deja la mano libre."}
execute if score @s saldo matches ..9 run return run tellraw @s {"text":"Saldo insuficiente."}
execute store success score #ok isekai_t run item replace entity @s weapon.mainhand with magic_coins:silver_coin 10
execute if score #ok isekai_t matches 1 run scoreboard players remove @s saldo 10
tellraw @s ["Saldo ",{"score":{"name":"@s","objective":"saldo"}}]
""")
w("banco/ampliar", """
execute if score @s espacios matches 5400.. run return run tellraw @s {"text":"Bóveda completa."}
execute store result score #mon isekai_t run clear @s magic_coins:gold_coin 0
execute if score #mon isekai_t matches ..4 run return run tellraw @s {"text":"Necesitas 5 de oro."}
clear @s magic_coins:gold_coin 5
scoreboard players add @s espacios 540
tellraw @s ["Espacios ",{"score":{"name":"@s","objective":"espacios"}}]
""")
def espacio(prefijo,accion,limite):
    return ("data modify storage isekai:tmp llave.tipo set value "+prefijo+"\n"+"\n".join(f"data modify storage isekai:tmp llave.u{i} set from entity @s UUID[{i}]" for i in range(4))+"""
scoreboard players operation #operacion isekai_t = @s banco
scoreboard players operation #slot isekai_t = @s banco
execute if score @s banco matches 1001..9999 run scoreboard players remove #slot isekai_t 1000
execute if score @s banco matches 10000..19999 run scoreboard players remove #slot isekai_t 10000
execute if score @s banco matches 20000.. run scoreboard players remove #slot isekai_t 20000
execute unless score #slot isekai_t matches 1.. run return 0
execute if score #slot isekai_t > @s espacios run return run tellraw @s {"text":"Espacio no contratado."}
execute store result storage isekai:tmp llave.s int 1 run scoreboard players get #slot isekai_t
function isekai:banco/operar with storage isekai:tmp llave
""").replace("@s banco","@s "+accion).replace("> @s espacios",limite)
w("banco/espacio",espacio("u","banco","> @s espacios"))
w("posada/armario",espacio("h","hospedaje","matches 55..")+"scoreboard players set @s hospedaje 0")
key="$(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s)"
w("banco/operar", """
execute if score #operacion isekai_t matches 1001..9999 run return run function isekai:banco/guardar with storage isekai:tmp llave
execute unless data storage isekai:bovedas KEY run return run tellraw @s {"text":"Espacio vacío."}
execute if score #operacion isekai_t matches 20001.. run return run tellraw @s ["Contenido ",{"nbt":"KEY.id","storage":"isekai:bovedas"}," × ",{"nbt":"KEY.count","storage":"isekai:bovedas"}]
execute if data entity @s SelectedItem run return run tellraw @s {"text":"Deja la mano libre."}
execute if entity @e[tag=isekai_aux,type=armor_stand,distance=..1] run return 0
summon armor_stand ~ ~ ~ {Tags:["isekai_aux"],Invisible:1b,Marker:1b,NoGravity:1b}
execute store success score #copia isekai_t run data modify entity AUX HandItems[0] set from storage isekai:bovedas KEY
scoreboard players set #ok isekai_t 0
execute if score #copia isekai_t matches 1 store success score #ok isekai_t run item replace entity @s weapon.mainhand from entity AUX weapon.mainhand
item replace entity AUX weapon.mainhand with air
kill AUX
execute if score #ok isekai_t matches 1 run data remove storage isekai:bovedas KEY""".replace("KEY",key).replace("AUX","@e[type=armor_stand,tag=isekai_aux,distance=..1,limit=1]"))
w("banco/guardar", """
execute if data storage isekai:bovedas KEY run return run tellraw @s {"text":"Espacio ocupado."}
execute unless data entity @s SelectedItem run return run tellraw @s {"text":"Sostén el objeto."}
execute store success score #ok isekai_t run data modify storage isekai:bovedas KEY set from entity @s SelectedItem
execute unless score #ok isekai_t matches 1 run return 0
execute store success score #ok isekai_t run item replace entity @s weapon.mainhand with air
execute if score #ok isekai_t matches 0 run data remove storage isekai:bovedas KEY
execute if score #ok isekai_t matches 1 run tellraw @s {"text":"Guardado en $(s).","color":"green"}
""".replace("KEY",key))
# Cada mesa comprueba estadísticas al consultar el encargo, sin sondeo por tick.
oficios = [
    ("artesania", "Artesanía", -9, -9, "crafted:minecraft.lantern", 4, "Fabrica cuatro faroles"),
    ("herreria", "Herrería", -30, 12, "crafted:minecraft.iron_pickaxe", 2, "Forja dos picos de hierro"),
    ("cocina", "Cocina", 9, 9, "crafted:minecraft.bread", 8, "Prepara ocho panes"),
    ("magia", "Magia", -31, -12, "custom:minecraft.enchant_item", 1, "Encanta un objeto en la mesa"),
]
objetivos, sedes, directorio = [], [], []
for i,(oficio,nombre,x,z,criterio,meta,tarea) in enumerate(oficios,3):
    objetivos.extend([f"scoreboard objectives add of_act{i} minecraft.{criterio}",
                      f"scoreboard objectives add of_base{i} dummy",
                      f"scoreboard objectives add of_dia{i} dummy",
                      f"scoreboard objectives add of_total{i} dummy"])
    sedes.append(f"execute if score @s gremio matches {i+10} positioned ~{x} ~ ~{z} if entity @s[distance=..5] run function isekai:gremio/{oficio}")
    directorio.append(f'tellraw @s {{"text":"{nombre} · {tarea} · en su sede usa /trigger gremio set {i+10}","color":"yellow"}}')
    j("advancement/oficio_"+oficio,imp)
    w("gremio/"+oficio,f"""
execute unless entity @s[tag=socio_{oficio}] run return run tellraw @s {{"text":"Inscríbete en el gremio central con /trigger gremio set {i}."}}
execute unless score #dia isekai_t matches 1.. run return 0
execute if score @s of_dia{i} = #dia isekai_t run return run tellraw @s {{"text":"Ya cobraste este turno."}}
scoreboard players add @s of_act{i} 0
execute unless score @s of_base{i} matches 0.. run scoreboard players operation @s of_base{i} = @s of_act{i}
scoreboard players operation #avance isekai_t = @s of_act{i}
scoreboard players operation #avance isekai_t -= @s of_base{i}
execute if score #avance isekai_t matches ..{meta-1} run return run tellraw @s ["{tarea} · ",{{"score":{{"name":"#avance","objective":"isekai_t"}}}},"/{meta} · Vuelve aquí para cobrar 12 de plata."]
scoreboard players operation @s of_dia{i} = #dia isekai_t
scoreboard players reset @s of_base{i}
scoreboard players add @s of_total{i} 1
give @s magic_coins:silver_coin 12
advancement grant @s only isekai:oficio_{oficio}
tellraw @s ["{nombre} · +12 de plata. Encargos completados ",{{"score":{{"name":"@s","objective":"of_total{i}"}}}}]
""")
w("gremio/cargar","\n".join(objetivos))
w("gremio/sedes","\n".join(sedes))
w("gremio/oficios","\n".join(directorio))
logros=[("ciudad","Primer pilar"),("mazmorra","Explorador"),("forja","Primera mejora"),
        ("diaria","Tres diarias"),("incursion","Defensa victoriosa")]
logros.extend(("oficio_"+clave,nombre) for clave,nombre,*_ in oficios)
w("gremio/logros","\n".join(
    f'execute if entity @s[advancements={{isekai:{clave}=true}}] run tellraw @s {{"text":"✓ {nombre}","color":"green"}}'
    for clave,nombre in logros))
w("gremio/emergencia", """
tellraw @s ["Emergencia en $(n) · Puerta sur · Oleada ",{"score":{"name":"#ev_o","objective":"isekai_t"}},"/4. Viaja gratis desde el pilar. Victoria en la zona: 3 méritos."]
""")

# El registro es propio. FTB Teams conserva permisos, invitaciones y terrenos.
grupos=["create","invite","join","kick","leave","allies add","allies remove","allies list"]
menu=['tellraw @s {"text":"Gremio · /trigger gremio set 2 para registrarte. Oficios adicionales: 3 artesanía, 4 herrería, 5 cocina, 6 magia."}']
for i,oficio in enumerate(("aventura","artesania","herreria","cocina","magia"),2):
    menu.extend([f"execute if score @s gremio matches {i} run tag @s add socio_{oficio}",
                 f'execute if entity @s[tag=socio_{oficio}] run tellraw @s {{"text":"Miembro de {oficio}","color":"green"}}'])
menu.extend(["function isekai:gremio/oficios","function isekai:gremio/logros",
             "execute unless entity @s[tag=socio_aventura] run return 0",
             "scoreboard players add @s meritos 0",
             'tellraw @s ["Méritos ",{"score":{"name":"@s","objective":"meritos"}}]',
             'execute if score #ev isekai_t matches 1 run function isekai:gremio/emergencia with storage isekai:e p',
             "function isekai:misiones_lista"])
for intervalo,nombre in zip(["0..4","5..14","15..34","35..69","70.."],["Novato","Bronce","Plata","Oro","Héroe"]):
    menu.append(f'execute if score @s meritos matches {intervalo} run tellraw @s {{"text":"Rango de aventura · {nombre}","color":"gold"}}')
for cmd,label in zip(grupos,["Crear","Invitar","Unirse","Expulsar","Salir","Aliar","Quitar alianza","Aliados"]):
    menu.append("tellraw @s "+json.dumps({"text":"["+label+"]","color":"aqua","clickEvent":{"action":"suggest_command","value":"/ftbteams party "+cmd+" "}},ensure_ascii=False))
w("gremio/menu","\n".join(menu))
# Mantenimiento optativo desde el pilar, sin reconstruir ni borrar NPC.
w("admin/actualizar", """
execute unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return 0
execute at @e[type=marker,tag=isekai_plaza,distance=..5,limit=1,sort=nearest] run function isekai:admin/comercio
""")
actualizar=[]
for x,z,k in [(-9,-9,"constructor"),(9,-9,"aventurero"),(-9,9,"inmobiliaria"),(9,9,"cocinera"),(-17,-12,"banquero"),(21,-12,"sanadora"),(-17,10,"gremio"),(-30,12,"herrero"),(21,13,"posadera"),(32,12,"capitan"),(-31,-12,"maga"),(33,-25,"sacerdote"),(0,-54,"rey")]:
    actualizar.append(f"execute positioned ~{x} ~ ~{z} run data modify entity @e[type=villager,tag=isekai_npc,distance=..3,limit=1,sort=nearest] Offers.Recipes set from storage isekai:n {k}")
actualizar.append("fill ~5 ~-1 ~24 ~15 ~10 ~35 oak_planks replace minecraft:jigsaw")
w("admin/comercio","\n".join(actualizar))

# Solo por orden expresa de un operador situado en la plaza.
reconstruir = [
    'execute unless entity @s[type=player] run return 0',
    'execute unless dimension minecraft:overworld run return 0',
    'execute if score #ev isekai_t matches 1 run return run tellraw @s {"text":"Hay una incursión activa."}',
    'execute store result score #presentes isekai_t if entity @a[distance=..160]',
    'execute if score #presentes isekai_t matches 2.. run return run tellraw @s {"text":"Hay otros jugadores cerca."}'
]
for i in range(1,9):
    x,y,z=XYZ[str(i)]
    r=62 if i==1 else 42
    reconstruir.append(f'execute positioned {x} {y} {z} if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra{i}')
    # Una comprobación por chunk de la muralla, cimentación y accesos.
    chunks=set()
    for cx in range((x-r-8)//16,(x+r+8)//16+1):
        for cz in range((z-r-8)//16,(z+r+8)//16+1):
            chunks.add((cx,cz))
    for cx in range((x-14)//16,(x+14)//16+1):
        for cz in range((z+r)//16,(z+r+27)//16+1):
            chunks.add((cx,cz))
    checks=" ".join(f"if loaded {cx*16} {y} {cz*16}" for cx,cz in sorted(chunks))
    w(f"admin/obra{i}",f"""execute {checks} run return run function isekai:c/hacer {{i:{i}}}
tellraw @s {{"text":"Falta cargar parte del terreno. Obra cancelada."}}""")
w("admin/reconstruir","\n".join(reconstruir+['tellraw @s {"text":"Acércate al pilar de la ciudad."}']))

# Las ocho ciudades seguidas desde la consola, sin nadie conectado. Cada una espera a que cargue su terreno y sus vecinos.
carga, hacer, revisa, suelta = [], [], [], []
for i in range(1,9):
    x,y,z=XYZ[str(i)]
    r=62 if i==1 else 42
    zona=f"{(x-r-8)//16*16} {(z-r-8)//16*16} {(x+r+8)//16*16+15} {max(z+r+8,z+r+27)//16*16+15}"
    si=f"execute if score #obra isekai_t matches {i} in overworld"
    puerta=f"{x+21} {y+6} {z+10}"
    carga.append(f"{si} run forceload add {zona}")
    hacer += [f"{si} positioned {x} {y} {z} unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace",
              f"{si} run setblock {puerta} air",
              f"{si} positioned {x} {y} {z} run function isekai:admin/obra{i}",
              f"{si} unless block {puerta} iron_door run return run schedule function isekai:admin/obras_hacer 60t replace"]
    revisa += [f"{si} positioned {x} {y} {z} store result score #npc isekai_t if entity @e[type=villager,tag=isekai_npc,distance=..90]",
               f"{si} positioned {x} {y} {z} store result score #plaza isekai_t if entity @e[type=marker,tag=isekai_plaza,distance=..90]",
               f"{si} positioned {x} {y} {z} store result score #guardias isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..110]",
               f"{si} positioned {x} {y} {z} store result score #puestos isekai_t if entity @e[type=marker,tag=isekai_puesto,distance=..110]",
               f"{si} positioned {x} {y} {z} store result score #pilar isekai_t if block ~ ~ ~ lodestone",
               f"{si} positioned {x} {y} {z} as @e[type=villager,tag=isekai_npc,distance=..90] if data entity @s Offers.Recipes[{{sell:{{id:\"{S}\"}}}}] run scoreboard players add #venta isekai_t 1"]
    suelta.append(f"{si} run forceload remove {zona}")
w("admin/obras","""
execute if entity @a run return run say ISEKAI: hay jugadores conectados. Obras canceladas.
execute if score #ev isekai_t matches 1 run return run say ISEKAI: hay una incursion activa. Obras canceladas.
scoreboard players set #obra isekai_t 1
function isekai:admin/obras_carga
""")
w("admin/obras_carga","\n".join(carga+["schedule function isekai:admin/obras_hacer 160t replace"]))
w("admin/obras_hacer","\n".join(["execute if entity @a run return run say ISEKAI: entro un jugador. Obras detenidas."]+hacer+["schedule function isekai:admin/obras_revisa 40t replace"]))
w("admin/obras_revisa","\n".join(["scoreboard players set #venta isekai_t 0"]+revisa+[
    "execute store result storage isekai:o r.i int 1 run scoreboard players get #obra isekai_t",
    *[f"execute store result storage isekai:o r.{k} int 1 run scoreboard players get #{n} isekai_t" for k,n in
      [("n","npc"),("v","venta"),("p","plaza"),("g","guardias"),("u","puestos"),("l","pilar")]],
    "function isekai:admin/obras_dice with storage isekai:o r"]+suelta+[
    "scoreboard players add #obra isekai_t 1",
    "execute if score #obra isekai_t matches ..8 run return run schedule function isekai:admin/obras_carga 40t replace",
    "say ISEKAI: ocho ciudades terminadas."]))
w("admin/obras_dice","$say ISEKAI ciudad $(i): npc=$(n) compran=$(v) plaza=$(p) guardias=$(g) puestos=$(u) pilar=$(l) puertas=1")

# La cama de la posada o del campo no sustituye a la iglesia vinculada.
recordar, volver = [], ["scoreboard players reset @s dormir",
                        "execute unless score @s ir_iglesia matches 1..8 run scoreboard players set @s ir_iglesia 1"]
for i in range(1,9):
    x,y,z=XYZ[str(i)]
    recordar.append(f"execute positioned {x} {y} {z} if entity @s[distance=..64] run scoreboard players set @s ir_iglesia {i}")
    volver.append(f"execute if score @s ir_iglesia matches {i} in overworld run spawnpoint @s {x+34} {y+1} {z-18}")
w("iglesia_recordar","\n".join(recordar))
w("iglesia_dormir","\n".join(volver))

# Cobertura puntual y reversible. El operador se coloca encima del bloque técnico.
cubierta = "@e[type=block_display,tag=ir_cubierta,distance=..0.2,limit=1]"
tecnicos = ("command_block","chain_command_block","repeating_command_block","jigsaw","structure_block")
w("admin/ocultar", "\n".join([
    "execute unless entity @s[type=player] run return 0",
    *[f"execute align xyz positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:{b} run return run function isekai:admin/cubierta" for b in tecnicos],
    'tellraw @s {"text":"Colócate sobre el bloque técnico."}'
]))
w("admin/cubierta",f"execute if entity {cubierta} run return 0\n"+"""
summon minecraft:block_display ~ ~ ~ {Tags:["ir_cubierta","isekai_c"],block_state:{Name:"minecraft:stone_bricks"},transformation:{translation:[-0.005f,-0.005f,-0.005f],left_rotation:[0f,0f,0f,1f],scale:[1.01f,1.01f,1.01f],right_rotation:[0f,0f,0f,1f]}}
""")
w("admin/mostrar",f"execute if entity @s[type=player] align xyz positioned ~ ~-1 ~ run kill {cubierta}")

# Comprobación de solo lectura para la consola, sin invocar la generación.
pruebas = []
for i in range(1,9):
    pruebas.append(f'execute unless data storage isekai:c c{i}.planta run return run say ERROR: falta la paleta {i}')
for oficio in ("herrero","maga","posadera","cocinera","constructor","aventurero","gremio",
               "banquero","sanadora","sacerdote","capitan","inmobiliaria","rey"):
    for extremo in ("buy","sell"):
        moneda = O if oficio in ("inmobiliaria","rey") and extremo == "buy" else S
        pruebas.append(f'execute unless data storage isekai:n {oficio}[{{{extremo}:{{id:"{moneda}"}}}}] run return run say ERROR: revisar {oficio} ({extremo})')
w("admin/verificar","\n".join(pruebas+["say ISEKAI: 8 paletas y 13 catalogos con compraventa cargados."]))
