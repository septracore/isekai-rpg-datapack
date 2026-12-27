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
execute if score #i isekai_t matches 9.. run function isekai:admin/extra
