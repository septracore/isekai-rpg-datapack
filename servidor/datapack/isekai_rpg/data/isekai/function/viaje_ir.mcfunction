# Prepara el destino guardado en isekai_v
execute store result storage isekai:v i int 1 run scoreboard players get @s isekai_v
title @s times 10 60 20
title @s subtitle {"text":"Si la ciudad es nueva, puede tardar unos segundos","color":"gray"}
title @s title {"text":"Abriendo portal...","color":"aqua"}
effect give @s slowness 8 4 true
effect give @s resistance 15 4 true
effect give @s blindness 15 0 true
effect give @s slow_falling 60 0 true
tag @s add isekai_portal
function isekai:viaje_cargar with storage isekai:v
schedule function isekai:viaje_fin 60t replace
