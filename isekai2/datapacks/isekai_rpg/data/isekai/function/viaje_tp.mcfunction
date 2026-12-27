$execute in overworld positioned $(x) $(y) $(z) if loaded ~$(k) ~ ~$(k) if loaded ~-$(k) ~ ~-$(k) if loaded ~$(k) ~ ~-$(k) if loaded ~-$(k) ~ ~$(k) run tag @s add isekai_listo
execute if entity @s[tag=!isekai_listo] run return run schedule function isekai:viaje_fin 40t replace
tag @s remove isekai_listo
$execute in overworld positioned $(x) $(y) $(z) unless block ~ ~ ~ lodestone run function isekai:c/hacer {i:$(i)}
$execute in overworld run tp @s $(x) $(yy) $(zz) 180 0
$execute in overworld positioned $(x) $(y) $(z) run forceload remove ~-$(k) ~-$(k) ~$(k) ~$(k)
$execute if score @s isekai_casa matches $(i) in overworld run spawnpoint @s $(x) $(yy) $(zz)
scoreboard players set @s isekai_v 0
effect clear @s slowness
title @s subtitle {"text":"Ciudad protegida","color":"green"}
$title @s title {"text":"$(n)","color":"gold"}
$execute in overworld positioned $(x) $(y) $(z) run playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.3 1.6
