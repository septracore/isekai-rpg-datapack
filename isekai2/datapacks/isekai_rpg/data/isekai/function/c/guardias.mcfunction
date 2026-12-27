# Puestos de guardia. Tambien actualiza las ciudades hechas antes de este cambio
kill @e[type=marker,tag=isekai_zona,distance=..110]
kill @e[type=armor_stand,tag=isekai_g,distance=..110]
kill @e[type=iron_golem,tag=isekai_c,distance=..110]
kill @e[type=marker,tag=isekai_puesto,distance=..110]
kill @e[type=marker,tag=isekai_v3,distance=..110]
execute as @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..110] at @s run tp @s ~ -400 ~
$execute positioned ~4 ~1 ~$(r) positioned ~ ~ ~3 run function isekai:c/puesto
$execute positioned ~-4 ~1 ~$(r) positioned ~ ~ ~3 run function isekai:c/puesto
$execute positioned ~4 ~1 ~-$(r) positioned ~ ~ ~-3 run function isekai:c/puesto
$execute positioned ~-4 ~1 ~-$(r) positioned ~ ~ ~-3 run function isekai:c/puesto
$execute positioned ~$(r) ~1 ~4 positioned ~3 ~ ~ run function isekai:c/puesto
$execute positioned ~$(r) ~1 ~-4 positioned ~3 ~ ~ run function isekai:c/puesto
$execute positioned ~-$(r) ~1 ~4 positioned ~-3 ~ ~ run function isekai:c/puesto
$execute positioned ~-$(r) ~1 ~-4 positioned ~-3 ~ ~ run function isekai:c/puesto
summon marker ~ ~ ~ {Tags:["isekai_c","isekai_v3"]}
