# Construye o repara una ciudad. Centro = bloque del pilar
kill @e[tag=isekai_c,distance=..110]
function isekai:c/suelo with storage isekai:b p
function isekai:c/muro with storage isekai:b p
function isekai:c/plaza with storage isekai:b p
function isekai:c/edificios with storage isekai:b p
execute positioned ~-9 ~ ~-28 run function isekai:c/casa with storage isekai:b p
execute positioned ~-21 ~ ~-28 run function isekai:c/casa2 with storage isekai:b p
execute positioned ~-33 ~ ~-28 run function isekai:c/casa with storage isekai:b p
execute positioned ~9 ~ ~-28 run function isekai:c/casa2 with storage isekai:b p
execute positioned ~21 ~ ~-28 run function isekai:c/casa with storage isekai:b p
execute positioned ~-9 ~ ~28 run function isekai:c/casa2 with storage isekai:b p
execute positioned ~-21 ~ ~28 run function isekai:c/casa with storage isekai:b p
execute positioned ~-33 ~ ~28 run function isekai:c/casa2 with storage isekai:b p
execute positioned ~21 ~ ~28 run function isekai:c/casa2 with storage isekai:b p
execute positioned ~9 ~ ~28 run function isekai:c/casa with storage isekai:b p
execute if data storage isekai:b p{capital:1b} run function isekai:c/capital with storage isekai:b p
function isekai:c/guardias with storage isekai:b p
function isekai:c/orla with storage isekai:b p
setblock ~ ~ ~ lodestone
