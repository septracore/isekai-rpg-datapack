# Repone guardias caidos, solo con toda la ciudad cargada
execute unless loaded ~48 ~ ~48 run return 0
execute unless loaded ~48 ~ ~-48 run return 0
execute unless loaded ~-48 ~ ~48 run return 0
execute unless loaded ~-48 ~ ~-48 run return 0
$execute unless entity @e[type=marker,tag=isekai_v4,distance=..4] run return run function isekai:c/guardias with storage isekai:c c$(i)
$execute unless loaded ~$(r) ~ ~ run return 0
$execute unless loaded ~-$(r) ~ ~ run return 0
$execute unless loaded ~ ~ ~$(r) run return 0
$execute unless loaded ~ ~ ~-$(r) run return 0
execute store result score #g isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_fijo,distance=..120]
execute if score #g isekai_t matches ..7 at @e[type=marker,tag=isekai_puesto,distance=..110,limit=1,sort=random] run function isekai:c/guardia_nueva {t:"isekai_fijo"}
execute if score #g isekai_t matches 11.. at @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_fijo,distance=..120,limit=1,sort=random] as @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_fijo,distance=..1,limit=1] run function isekai:borrar
