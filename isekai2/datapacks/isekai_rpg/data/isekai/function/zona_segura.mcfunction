# Bucle principal (dos veces por segundo)
schedule function isekai:zona_segura 10t replace
execute unless entity @a run return 0
tag @a remove isekai_ahora
execute as @e[type=marker,tag=isekai_zona] at @s run function isekai:zona_efecto
title @a[tag=isekai_ahora,tag=!isekai_dentro] actionbar {"text":"Entras en una zona segura","color":"green"}
title @a[tag=!isekai_ahora,tag=isekai_dentro] actionbar {"text":"Sales de la zona segura: cuidado","color":"red"}
tag @a[tag=isekai_ahora] add isekai_dentro
tag @a[tag=!isekai_ahora] remove isekai_dentro
# En la ciudad nadie rompe ni pone bloques (modo aventura); al salir vuelve supervivencia
tag @a[tag=isekai_ahora,gamemode=survival] add isekai_av
gamemode adventure @a[tag=isekai_ahora,gamemode=survival]
gamemode survival @a[tag=isekai_av,tag=!isekai_ahora,gamemode=adventure]
tag @a[tag=!isekai_ahora] remove isekai_av
# Hospital: cura. Iglesia: bendicion
execute at @e[type=marker,tag=isekai_hospital] run effect give @a[distance=..6] regeneration 4 2
execute at @e[type=marker,tag=isekai_hospital] run effect clear @a[distance=..6] poison
execute at @e[type=marker,tag=isekai_hospital] run effect clear @a[distance=..6] wither
execute at @e[type=marker,tag=isekai_iglesia] run effect give @a[distance=..9] luck 600 0
execute at @e[type=marker,tag=isekai_iglesia] run effect give @a[distance=..9] absorption 300 1
# Campamentos de mazmorra (radio 10)
execute at @e[type=minecraft:marker,tag=isekai_campamento] run effect give @a[distance=..10] minecraft:resistance 3 4 true
execute at @e[type=minecraft:marker,tag=isekai_campamento] as @e[type=!#isekai:pacificos,tag=!isekai_npc,distance=..12] if data entity @s PersistenceRequired unless data entity @s Owner unless data entity @s CustomName at @s run tp @s ~ -400 ~
execute as @a at @s run function isekai:jugador
execute if score #ev isekai_t matches 1 run function isekai:evento
