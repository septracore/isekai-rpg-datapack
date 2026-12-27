function isekai:admin/arma {a:"iron_stylet"}
function isekai:admin/arma {a:"iron_shortsword"}
function isekai:admin/arma {a:"iron_katzbalger"}
function isekai:admin/arma {a:"iron_pike"}
function isekai:admin/arma {a:"iron_ranseur"}
function isekai:admin/arma {a:"iron_ahlspiess"}
function isekai:admin/arma {a:"iron_chivalrylance"}
function isekai:admin/arma {a:"iron_bastardsword"}
function isekai:admin/arma {a:"iron_estoc"}
function isekai:admin/arma {a:"iron_claymore"}
function isekai:admin/arma {a:"iron_zweihander"}
function isekai:admin/arma {a:"iron_flamebladedsword"}
function isekai:admin/arma {a:"iron_lochaberaxe"}
function isekai:admin/arma {a:"iron_concavehalberd"}
function isekai:admin/arma {a:"iron_heavymace"}
function isekai:admin/arma {a:"iron_heavywarhammer"}
function isekai:admin/arma {a:"iron_lucernhammer"}
function isekai:admin/arma {a:"iron_morgenstern"}
function isekai:admin/arma {a:"iron_guisarme"}
function isekai:admin/arma {a:"steel_claymore"}
function isekai:admin/arma {a:"diamond_claymore"}
function isekai:admin/arma {a:"knight_helmet"}
function isekai:admin/arma {a:"knight_chestplate"}
function isekai:admin/arma {a:"knight_leggings"}
function isekai:admin/arma {a:"knight_boots"}
function isekai:admin/arma {a:"armet"}
function isekai:admin/arma {a:"kettlehat"}
function isekai:admin/arma {a:"maximilian_helmet"}
function isekai:admin/arma {a:"maximilian_chestplate"}
function isekai:admin/arma {a:"crusader_chestplate"}
function isekai:admin/arma {a:"platemail_chestplate"}
function isekai:admin/arma {a:"gambeson_chestplate"}
function isekai:admin/arma {a:"gambeson"}
function isekai:admin/arma {a:"noble_sword"}
function isekai:admin/arma {a:"messer_sword"}
function isekai:admin/arma {a:"barbedclub"}
function isekai:admin/arma {a:"steel_ingot"}
function isekai:admin/arma {a:"heavy_crossbow"}
function isekai:admin/arma {a:"longbow"}
function isekai:admin/arma {a:"iron_heatershield"}
function isekai:admin/arma {a:"wood_heatershield"}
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
function isekai:evento_m {a:"zombie",b:"skeleton",c:"husk",j:"irons_spellbooks:necromancer"}
execute store result storage isekai:a f.m1 int 1 if entity @e[tag=isekai_ev]
kill @e[tag=isekai_ev]
function isekai:evento_m {a:"tensura:goblin",b:"tensura:direwolf",c:"tensura:orc",j:"tensura:orc_lord"}
execute store result storage isekai:a f.m2 int 1 if entity @e[tag=isekai_ev]
kill @e[tag=isekai_ev]
function isekai:evento_m {a:"pillager",b:"vindicator",c:"witch",j:"ravager"}
execute store result storage isekai:a f.m3 int 1 if entity @e[tag=isekai_ev]
kill @e[tag=isekai_ev]
function isekai:evento_m {a:"spider",b:"tensura:black_spider",c:"tensura:giant_ant",j:"tensura:knight_spider"}
execute store result storage isekai:a f.m4 int 1 if entity @e[tag=isekai_ev]
kill @e[tag=isekai_ev]
scoreboard players set #ev_o isekai_t 0
function isekai:misiones_dia
execute store success storage isekai:a f.q int 1 if data storage isekai:m h3.t
function isekai:admin/extra3 with storage isekai:a f
scoreboard players set #probado isekai_t 1
say PRUEBA terminada
