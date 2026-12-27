# Funciones de prueba: miden el terreno, construyen las 8 ciudades y comparan con el simulador
import re,random,sys,os
AQUI=os.path.dirname(os.path.abspath(__file__))
sys.argv=["x"]; exec(open(os.path.join(AQUI,"sim.py")).read().split("\nfor i in map(int")[0])
D={}
for l in open(F+"/c/datos.mcfunction"):
    m=re.match(r"data modify storage isekai:c c(\d) set value \{(.*)\}",l)
    if m: D[int(m[1])]={k:v.strip('"') for k,v in re.findall(r'(\w+):("[^"]*"|[^,]+)',m[2])}
import os; A=F+"/admin"; os.makedirs(A,exist_ok=True)
w=lambda n,t: open(f"{A}/{n}.mcfunction","w").write(t.strip("\n")+"\n")
random.seed(4)
bad=("wall","fence","torch","pane","stairs","carpet","bed","ladder","barrel","lantern","grass","leaves","log","lodestone","anvil","candle","dirt","podzol","bars")
for i,p in D.items():
    V.clear(); st.clear(); run("c/ciudad",dict(p),(0,0,0))
    # Puertas, separación, espacio de llegada y acceso al pasillo de la posada.
    for dz in (-2,2):
        for altura,mitad in ((6,"lower"),(7,"upper")):
            assert V[21,altura,12+dz].startswith("iron_door[half="+mitad)
            assert (19,altura,12+dz) not in V
        assert "bed" in V[16,6,12+dz]
        assert V[14,7,12+dz] == p["p"]
    assert all(V[x,y,12]==p["p"] for y in range(6,10) for x in range(15,21))
    assert V[23,6,16].startswith("ladder")
    c=[(k,b) for k,b in V.items() if not any(x in b for x in bad) and "[" not in b and k[1]>0]
    s=random.sample(c,40); n=len(st["npc"])
    w(f"ver{i}","\n".join(f"execute if block {co0(x)} {co0(y)} {co0(z)} {b} run scoreboard players add #bien isekai_t 1" for (x,y,z),b in s) if 0 else "\n".join(f"execute if block ~{x} ~{y} ~{z} {b} run scoreboard players add #bien isekai_t 1" for (x,y,z),b in s))
    print(i,p["n"],len(V),"npc",n)
w("probar","scoreboard players set #i isekai_t 2\nfunction isekai:admin/carga")
w("carga",'''
execute store result storage isekai:a i int 1 run scoreboard players get #i isekai_t
function isekai:admin/carga2 with storage isekai:a''')
w("carga2",'''
$data modify storage isekai:a p set from storage isekai:c c$(i)
$say PRUEBA $(i): cargando terreno
function isekai:admin/fuerza with storage isekai:a p
schedule function isekai:admin/mide 60t replace''')
w("fuerza","$execute in overworld positioned $(x) 64 $(z) run forceload add ~-$(k) ~-$(k) ~$(k) ~$(k)")
w("mide","function isekai:admin/mide2 with storage isekai:a p")
pts=[(0,0)]+[(a,b) for a in(-32,0,32) for b in(-32,0,32) if (a,b)!=(0,0)]
w("mide2",'''
$execute positioned $(x) 64 $(z) unless loaded ~$(k) ~ ~$(k) run return run schedule function isekai:admin/mide 40t replace
$execute positioned $(x) 64 $(z) unless loaded ~-$(k) ~ ~-$(k) run return run schedule function isekai:admin/mide 40t replace
$execute positioned $(x) 64 $(z) unless loaded ~-$(k) ~ ~$(k) run return run schedule function isekai:admin/mide 40t replace
$execute positioned $(x) 64 $(z) unless loaded ~$(k) ~ ~-$(k) run return run schedule function isekai:admin/mide 40t replace
kill @e[tag=isekai_alt]
scoreboard players set #sum isekai_t 0
scoreboard players set #min isekai_t 999
scoreboard players set #max isekai_t -99
scoreboard players set #agua isekai_t 0
'''+"\n".join(f"$execute positioned $(x) 64 $(z) positioned ~{a} ~ ~{b} positioned over motion_blocking_no_leaves run function isekai:admin/punto" for a,b in pts)+'''
scoreboard players set #9 isekai_t 9
scoreboard players operation #sum isekai_t /= #9 isekai_t
scoreboard players remove #sum isekai_t 1
$execute store result storage isekai:c c$(i).y int 1 run scoreboard players get #sum isekai_t
execute store result storage isekai:a r.y int 1 run scoreboard players get #sum isekai_t
execute store result storage isekai:a r.a int 1 run scoreboard players get #min isekai_t
execute store result storage isekai:a r.b int 1 run scoreboard players get #max isekai_t
execute store result storage isekai:a r.w int 1 run scoreboard players get #agua isekai_t
$data modify storage isekai:a r merge value {i:$(i),x:$(x),z:$(z)}
function isekai:admin/construye with storage isekai:a r''')
w("punto",'''
summon marker ~ ~ ~ {Tags:["isekai_alt"]}
execute store result score #h isekai_t run data get entity @e[tag=isekai_alt,limit=1] Pos[1]
kill @e[tag=isekai_alt]
scoreboard players operation #sum isekai_t += #h isekai_t
scoreboard players operation #min isekai_t < #h isekai_t
scoreboard players operation #max isekai_t > #h isekai_t
execute if block ~ ~-1 ~ water run scoreboard players add #agua isekai_t 1''')
w("construye",'''
$say PRUEBA $(i): y=$(y) minima=$(a) maxima=$(b) agua=$(w) de 9
$execute positioned $(x) $(y) $(z) run function isekai:c/hacer {i:$(i)}
schedule function isekai:admin/revisa 20t replace''')
w("revisa","function isekai:admin/revisa2 with storage isekai:a r")
w("revisa2",'''
scoreboard players set #bien isekai_t 0
$execute positioned $(x) $(y) $(z) run function isekai:admin/ver$(i)
$execute positioned $(x) $(y) $(z) store result score #npc isekai_t if entity @e[type=villager,tag=isekai_npc,distance=..100]
$execute positioned $(x) $(y) $(z) store result score #tot isekai_t if entity @e[tag=isekai_c,distance=..100]
scoreboard players set #ven isekai_t 0
$execute positioned $(x) $(y) $(z) as @e[type=villager,tag=isekai_npc,distance=..100] if data entity @s Offers.Recipes[0] run scoreboard players add #ven isekai_t 1
$execute positioned $(x) $(y) $(z) store success score #pil isekai_t if block ~ ~ ~ lodestone
execute store result storage isekai:a r.c int 1 run scoreboard players get #bien isekai_t
execute store result storage isekai:a r.n int 1 run scoreboard players get #npc isekai_t
execute store result storage isekai:a r.t int 1 run scoreboard players get #tot isekai_t
execute store result storage isekai:a r.v int 1 run scoreboard players get #ven isekai_t
execute store result storage isekai:a r.p int 1 run scoreboard players get #pil isekai_t
function isekai:admin/dice with storage isekai:a r
function isekai:admin/suelta with storage isekai:a p
scoreboard players add #i isekai_t 1
execute if score #i isekai_t matches ..8 run schedule function isekai:admin/carga 40t replace
execute if score #i isekai_t matches 9.. run function isekai:admin/extra''')
w("dice","$say PRUEBA $(i): bloques=$(c)/40 npc=$(n) con_ventas=$(v) entidades=$(t) pilar=$(p)")
w("suelta","$execute positioned $(x) 64 $(z) run forceload remove ~-$(k) ~-$(k) ~$(k) ~$(k)")

ids="stylet shortsword katzbalger pike ranseur ahlspiess chivalrylance bastardsword estoc claymore zweihander flamebladedsword lochaberaxe concavehalberd heavymace heavywarhammer lucernhammer morgenstern guisarme".split()
cand=["iron_"+x for x in ids]+["steel_claymore","diamond_claymore","knight_helmet","knight_chestplate","knight_leggings","knight_boots","armet","kettlehat","maximilian_helmet","maximilian_chestplate","crusader_chestplate","platemail_chestplate","gambeson_chestplate","gambeson","noble_sword","messer_sword","barbedclub","steel_ingot","heavy_crossbow","longbow","iron_heatershield","wood_heatershield"]
w("extra","""
say PRUEBA extra: armas validas de Epic Knights
execute in overworld positioned 32 200 64 run function isekai:admin/extra2""")
w("extra2","\n".join(f'function isekai:admin/arma {{a:"{a}"}}' for a in cand)+"""
kill @e[type=item,distance=..20]
summon armor_stand ~ ~ ~ {Tags:["isekai_pf"],NoGravity:1b,ArmorItems:[{},{},{id:"iron_chestplate",count:1},{}],HandItems:[{id:"iron_sword",count:1},{}]}
item modify entity @e[tag=isekai_pf] weapon.mainhand {function:"minecraft:set_enchantments",enchantments:{"isekai:forja_arma":1},add:true}
item modify entity @e[tag=isekai_pf] weapon.mainhand {function:"minecraft:set_enchantments",enchantments:{"isekai:forja_arma":1},add:true}
item modify entity @e[tag=isekai_pf] armor.chest {function:"minecraft:set_enchantments",enchantments:{"isekai:forja_armadura":1},add:true}
execute store result storage isekai:a f.a int 1 run data get entity @e[tag=isekai_pf,limit=1] HandItems[0].components."minecraft:enchantments".levels."isekai:forja_arma"
execute store result storage isekai:a f.b int 1 run data get entity @e[tag=isekai_pf,limit=1] ArmorItems[2].components."minecraft:enchantments".levels."isekai:forja_armadura"
execute store result storage isekai:a f.c int 1 if items entity @e[tag=isekai_pf] weapon.mainhand #isekai:forja_arma
execute store result storage isekai:a f.d int 1 if items entity @e[tag=isekai_pf] armor.chest #isekai:forja_armadura
kill @e[tag=isekai_pf]
scoreboard players set #ev_o isekai_t 4
"""+"\n".join(f"""function isekai:evento_m {{{m}}}
execute store result storage isekai:a f.m{i} int 1 if entity @e[tag=isekai_ev]
kill @e[tag=isekai_ev]""" for i,m in enumerate(re.findall(r"isekai:evento_m \{(.*?)\}",open(F+"/evento_oleada.mcfunction").read()),1))+"""
scoreboard players set #ev_o isekai_t 0
function isekai:misiones_dia
execute store success storage isekai:a f.q int 1 if data storage isekai:m h3.t
function isekai:admin/extra3 with storage isekai:a f
scoreboard players set #probado isekai_t 1
say PRUEBA terminada""")
w("extra3","$say PRUEBA forja: espada=$(a) (debe 2) peto=$(b) (debe 1) etiquetas=$(c)$(d) incursiones=$(m1),$(m2),$(m3),$(m4) (deben 8) misiones=$(q)")
w("arma",'''$summon item ~ ~ ~ {Tags:["isekai_pi"],Item:{id:"magistuarmory:$(a)",count:1}}
$execute if entity @e[type=item,tag=isekai_pi] run say ARMA $(a)
kill @e[tag=isekai_pi]''')

# Reclama las 8 ciudades para el equipo de servidor: function isekai:admin/reclamar {t:"Ciudades#id"}
F0="\n".join(f"data modify storage isekai:a q set from storage isekai:c c{i}\n$data modify storage isekai:a q.t set value \"$(t)\"\nfunction isekai:admin/reclamar1 with storage isekai:a q" for i in range(1,9))
w("reclamar","""$ftbteams server settings $(t) ftbchunks:block_interact_mode public
$ftbteams server settings $(t) ftbchunks:entity_interact_mode public
$ftbteams server settings $(t) ftbchunks:allow_explosions false
$ftbteams server settings $(t) ftbchunks:allow_mob_griefing false
"""+F0+"\nsay PRUEBA reclamos terminados")
w("reclamar1","""$execute store result storage isekai:a w.n int 1 in overworld positioned $(x) $(y) $(z) run ftbchunks admin claim_as $(t) $(k)
$data modify storage isekai:a w.c set value "$(n)"
function isekai:admin/reclamar2 with storage isekai:a w""")
w("reclamar2","$say PRUEBA reclamo $(c): $(n) chunks")

# Batalla de prueba en la puerta sur de Aurelia, sin jugadores: function isekai:admin/guerra
w("guerra","""
execute in overworld run forceload add 11 -262 139 -60
scoreboard players set #gt isekai_t 0
scoreboard players set #gs isekai_t 0
scoreboard players set #ev_o isekai_t 4
schedule function isekai:admin/guerra1 100t replace
schedule function isekai:admin/guerra_j 120t replace""")
w("guerra_j","""
execute if score #gt isekai_t matches 5.. run return 0
scoreboard players add #gj isekai_t 1
execute in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_jefe
execute if score #gj isekai_t matches 20.. in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_rezagados
execute if score #gj isekai_t matches 20.. run scoreboard players set #gj isekai_t 0
schedule function isekai:admin/guerra_j 20t replace""")
w("guerra1","""
execute in overworld positioned 75 68 -195 run function isekai:c/guardias with storage isekai:c c1
execute store result score #a isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_fijo]
execute store result score #b isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_fijo,nbt={Patrolling:1b}]
execute store result score #c isekai_t if items entity @e[type=guardvillagers:guard,tag=isekai_fijo] armor.chest iron_chestplate
execute store result score #d isekai_t if entity @e[type=iron_golem,tag=isekai_c]
function isekai:admin/guerra_di {t:"guardias"}
schedule function isekai:admin/guerra2 20t replace""")
w("guerra_di","""
execute store result storage isekai:a g.a int 1 run scoreboard players get #a isekai_t
execute store result storage isekai:a g.b int 1 run scoreboard players get #b isekai_t
execute store result storage isekai:a g.c int 1 run scoreboard players get #c isekai_t
execute store result storage isekai:a g.d int 1 run scoreboard players get #d isekai_t
$data modify storage isekai:a g.t set value "$(t)"
function isekai:admin/guerra_di2 with storage isekai:a g""")
w("guerra_di2","$say PRUEBA $(t): $(a) $(b) $(c) $(d)")
T=re.findall(r"isekai:evento_m \{(.*?)\}",open(F+"/evento_oleada.mcfunction").read())
w("guerra2","""
scoreboard players add #gt isekai_t 1
scoreboard players set #gs isekai_t 0
execute if score #gt isekai_t matches 5.. run return run function isekai:admin/guerra_fin
"""+"\n".join(f"execute if score #gt isekai_t matches {i} in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_m {{{m}}}" for i,m in enumerate(T,1))+"""
schedule function isekai:admin/guerra3 10t replace""")
w("guerra3","""
scoreboard players add #gs isekai_t 5
execute in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_guardias
execute store result score #a isekai_t if entity @e[tag=isekai_ev]
execute store result score #b isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_guardia]
scoreboard players operation #c isekai_t = #gt isekai_t
scoreboard players operation #d isekai_t = #gs isekai_t
function isekai:admin/guerra_di {t:"enemigos, guardias, tipo, segundos"}
execute if score #a isekai_t matches 0 run return run schedule function isekai:admin/guerra2 20t replace
execute if score #gs isekai_t matches 120.. run say PRUEBA no vencieron a tiempo
execute if score #gs isekai_t matches 120.. as @e[tag=isekai_ev] run say PRUEBA sobrevive
execute if score #gs isekai_t matches 120.. as @e[tag=isekai_ev] at @s run function isekai:borrar
execute if score #gs isekai_t matches 120.. run return run schedule function isekai:admin/guerra2 20t replace
schedule function isekai:admin/guerra3 100t replace""")
w("guerra_fin","""
execute as @e[tag=isekai_refuerzo] at @s run function isekai:borrar
scoreboard players set #ev_o isekai_t 0
execute in overworld run forceload remove 11 -262 139 -60
say PRUEBA guerra terminada""")
