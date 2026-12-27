execute if entity @e[tag=isekai_ev,distance=..120] run return run execute as @e[tag=isekai_ev,distance=35..120] run tp @s ~ ~1 ~
execute if score #ev_o isekai_t matches 4.. run return run function isekai:evento_gana
scoreboard players add #ev_o isekai_t 1
title @a[distance=..100] actionbar ["",{"text":"Oleada ","color":"red"},{"score":{"name":"#ev_o","objective":"isekai_t"},"color":"gold"},{"text":" de 4","color":"red"}]
playsound event.raid.horn hostile @a[distance=..100] ~ ~ ~ 20
execute if score #ev_t isekai_t matches 1 run function isekai:evento_m {a:"zombie",b:"skeleton",c:"husk",j:"irons_spellbooks:necromancer"}
execute if score #ev_t isekai_t matches 2 run function isekai:evento_m {a:"tensura:goblin",b:"tensura:direwolf",c:"tensura:orc",j:"tensura:orc_lord"}
execute if score #ev_t isekai_t matches 3 run function isekai:evento_m {a:"pillager",b:"vindicator",c:"witch",j:"ravager"}
execute if score #ev_t isekai_t matches 4 run function isekai:evento_m {a:"spider",b:"tensura:black_spider",c:"tensura:giant_ant",j:"tensura:knight_spider"}
effect give @e[tag=isekai_ev,distance=..60] glowing 600 0 true
