# La guardia le quita 10 de vida por segundo al jefe. Directo, para que no se cure ni anule los golpes de los jugadores
execute store result score #h isekai_t run data get entity @s Health
scoreboard players remove #h isekai_t 10
execute if score #h isekai_t matches ..0 run return run kill @s
execute store result entity @s Health float 1 run scoreboard players get #h isekai_t
particle minecraft:crit ~ ~1.5 ~ .5 .5 .5 .2 12
