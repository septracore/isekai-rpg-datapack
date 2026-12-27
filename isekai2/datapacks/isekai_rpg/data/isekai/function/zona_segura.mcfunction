# Bucle principal (dos veces por segundo)
schedule function isekai:zona_segura 10t replace
execute unless entity @a run return 0
tag @a remove isekai_ahora
tag @a remove isekai_ciu
tag @a remove isekai_asedio
function isekai:zona_c with storage isekai:c c1
function isekai:zona_c with storage isekai:c c2
function isekai:zona_c with storage isekai:c c3
function isekai:zona_c with storage isekai:c c4
function isekai:zona_c with storage isekai:c c5
function isekai:zona_c with storage isekai:c c6
function isekai:zona_c with storage isekai:c c7
function isekai:zona_c with storage isekai:c c8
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
execute at @e[type=minecraft:marker,tag=isekai_campamento] run effect give @a[distance=..10] minecraft:resistance 3 4 true
execute at @e[type=minecraft:marker,tag=isekai_campamento] as @e[type=!#isekai:pacificos,tag=!isekai_npc,distance=..12] if data entity @s PersistenceRequired unless data entity @s Owner unless data entity @s CustomName at @s run function isekai:borrar
execute as @a at @s run function isekai:jugador
execute if score #ev isekai_t matches 1 run function isekai:evento
