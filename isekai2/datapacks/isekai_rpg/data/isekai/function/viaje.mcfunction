# /trigger viaje set N : viajar desde un pilar. 99 = ver el menu
scoreboard players operation @s isekai_v = @s viaje
scoreboard players set @s viaje 0
execute if score @s isekai_v matches 99 run scoreboard players set @s isekai_v 0
execute if score @s isekai_v matches 0 run return run function isekai:viaje_menu
execute unless score @s isekai_v matches 1..8 run return run scoreboard players set @s isekai_v 0
execute unless entity @e[type=marker,tag=isekai_pilar,distance=..9] run scoreboard players set @s isekai_v 0
execute unless score @s isekai_v matches 1.. run return run title @s actionbar {"text":"Acércate al pilar de viaje de una ciudad","color":"red"}
scoreboard players set #ok isekai_t 1
execute if entity @s[tag=isekai_viajo] unless score @s isekai_v = #ev_c isekai_t store result score #ok isekai_t run function isekai:pagar {n:10}
execute if score #ok isekai_t matches 0 run scoreboard players set @s isekai_v 0
execute if score #ok isekai_t matches 0 run return run title @s actionbar {"text":"El viaje cuesta 10 de plata","color":"red"}
tag @s add isekai_viajo
function isekai:viaje_ir
