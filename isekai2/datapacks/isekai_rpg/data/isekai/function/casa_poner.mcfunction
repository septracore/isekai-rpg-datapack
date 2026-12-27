# Limpia el terreno, pone el suelo y coloca la casa
$execute positioned $(x) $(y) $(z) run fill ~ ~ ~ ~15 ~11 ~15 minecraft:air
$execute positioned $(x) $(y) $(z) run fill ~ ~-4 ~ ~15 ~-2 ~15 minecraft:dirt replace #minecraft:replaceable
$execute positioned $(x) $(y) $(z) run fill ~ ~-1 ~ ~15 ~-1 ~15 minecraft:grass_block
$execute positioned $(x) $(y) $(z) run place template minecraft:village/plains/houses/$(plano) ~3 ~-1 ~3
$execute positioned $(x) $(y) $(z) run fill ~ ~-1 ~ ~15 ~11 ~15 minecraft:oak_planks replace minecraft:jigsaw
$tp @s $(x) $(y) $(z)
