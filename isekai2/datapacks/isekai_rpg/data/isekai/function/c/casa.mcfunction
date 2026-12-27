execute positioned ~ ~ ~ run function isekai:c/base with storage isekai:b p
$execute positioned ~ ~5 ~ run function isekai:c/tejado_$(rt) with storage isekai:b p
$setblock ~-4 ~1 ~-4 $(c)_bed[part=head,facing=north]
$setblock ~-4 ~1 ~-3 $(c)_bed[part=foot,facing=north]
setblock ~4 ~1 ~-4 crafting_table
setblock ~4 ~1 ~-3 barrel[facing=up]
fill ~-4 ~1 ~4 ~-3 ~2 ~4 bookshelf
setblock ~4 ~1 ~4 furnace[facing=west]
$fill ~-2 ~1 ~-1 ~2 ~1 ~1 $(c)_carpet
