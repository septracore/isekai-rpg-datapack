# Construye o repara una ciudad. Centro = bloque del pilar
kill @e[tag=isekai_c,distance=..110]
kill @e[type=item,distance=..110]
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
$place template minecraft:village/$(vt)/houses/$(vt)_small_house_1 ~6 ~ ~25
execute if data storage isekai:b p{capital:1b} run function isekai:c/capital with storage isekai:b p
function isekai:c/guardias with storage isekai:b p
kill @e[type=item,distance=..110]
setblock ~ ~ ~ lodestone
