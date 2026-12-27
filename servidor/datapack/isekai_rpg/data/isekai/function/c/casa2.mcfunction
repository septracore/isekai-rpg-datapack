execute positioned ~ ~ ~ run function isekai:c/base with storage isekai:b p
execute positioned ~ ~5 ~ run function isekai:c/base with storage isekai:b p
$execute positioned ~ ~10 ~ run function isekai:c/tejado_$(rt) with storage isekai:b p
$fill ~-1 ~6 ~-5 ~1 ~8 ~-5 $(c)_stained_glass_pane
$fill ~-1 ~6 ~5 ~1 ~8 ~5 $(c)_stained_glass_pane
fill ~4 ~1 ~4 ~4 ~6 ~4 ladder[facing=west]
fill ~-4 ~1 ~-4 ~-4 ~3 ~-3 bookshelf
setblock ~4 ~1 ~-4 smoker[facing=west]
setblock ~4 ~1 ~-3 barrel[facing=up]
$fill ~-2 ~1 ~-1 ~2 ~1 ~1 $(c)_carpet
$setblock ~-4 ~6 ~-4 $(c)_bed[part=head,facing=north]
$setblock ~-4 ~6 ~-3 $(c)_bed[part=foot,facing=north]
$setblock ~-4 ~6 ~1 $(c)_bed[part=head,facing=north]
$setblock ~-4 ~6 ~2 $(c)_bed[part=foot,facing=north]
$fill ~-2 ~6 ~-1 ~2 ~6 ~1 $(c)_carpet
