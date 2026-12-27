# El jugador llega a un campamento: revive ahi
execute at @e[type=minecraft:marker,tag=isekai_campamento,distance=..10,limit=1,sort=nearest] run spawnpoint @s ~ ~ ~
tag @s add isekai_en_camp
tag @s add isekai_junto
title @s actionbar {"text":"Campamento seguro: si mueres, revives aquí","color":"gold"}
advancement grant @s only isekai:mazmorra
