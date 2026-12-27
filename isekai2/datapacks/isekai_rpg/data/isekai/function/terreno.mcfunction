# Titulo de Terreno: protege los 16x16 donde estas parado, del fondo al cielo. Solo tu y tu gremio lo cambian
execute unless dimension minecraft:overworld run return run title @s actionbar {"text":"Los terrenos solo se compran en el mundo normal","color":"red"}
execute if entity @s[tag=isekai_ciu] run return run title @s actionbar {"text":"Sal de la muralla: aquí el terreno es de la ciudad","color":"red"}
clear @s minecraft:paper[minecraft:custom_data~{isekai:"terreno"}] 1
ftbchunks admin extra_claim_chunks @s add 1
function isekai:reclamar
playsound minecraft:entity.player.levelup player @s
execute if score @s isekai_t matches 1.. run particle minecraft:happy_villager ~ ~1 ~ 6 1 6 0 120
execute if score @s isekai_t matches 1.. run return run tellraw @s ["",{"text":"¡Este terreno ya es tuyo! ","color":"green"},{"text":"16x16 bloques, del fondo al cielo. Nadie más puede romper, poner ni abrir nada aquí. Mira sus bordes en el mapa (tecla M).","color":"gray"}]
tellraw @s {"text":"Este lugar ya tiene dueño. Tu terreno quedó guardado: párate en otro sitio y escribe /ftbchunks claim","color":"yellow"}
