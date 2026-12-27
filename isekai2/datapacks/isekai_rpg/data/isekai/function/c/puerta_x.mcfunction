$fill ~-12 ~ ~-3 ~12 ~ ~3 $(f)
fill ~-4 ~1 ~-3 ~4 ~6 ~3 air
$fill ~-2 ~1 ~-3 ~2 ~6 ~-3 $(l)
$fill ~-2 ~1 ~3 ~2 ~6 ~3 $(l)
$fill ~-2 ~7 ~-3 ~2 ~7 ~3 $(l)
fill ~ ~6 ~-2 ~ ~6 ~2 iron_bars
execute positioned ~-5 ~1 ~-4 rotated 90 0 run function isekai:c/guardia with storage isekai:b p
execute positioned ~5 ~1 ~-4 rotated -90 0 run function isekai:c/guardia with storage isekai:b p
execute positioned ~-5 ~1 ~4 rotated 90 0 run function isekai:c/guardia with storage isekai:b p
execute positioned ~5 ~1 ~4 rotated -90 0 run function isekai:c/guardia with storage isekai:b p
