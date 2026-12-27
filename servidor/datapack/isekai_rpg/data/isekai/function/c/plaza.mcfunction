$fill ~-$(q) ~ ~-3 ~$(q) ~ ~3 $(f)
$fill ~-3 ~ ~-$(q) ~3 ~ ~$(q) $(f)
$fill ~-37 ~ ~-21 ~37 ~ ~-19 $(f)
$fill ~-37 ~ ~19 ~37 ~ ~21 $(f)
$fill ~-12 ~ ~-12 ~12 ~ ~12 $(f)
$fill ~-11 ~ ~-11 ~11 ~ ~11 $(g)
$fill ~-4 ~ ~-4 ~4 ~ ~4 $(rb)
$fill ~-3 ~ ~-3 ~3 ~ ~3 $(g)
$fill ~-11 ~1 ~-11 ~-11 ~4 ~-11 $(d)_fence
$fill ~-11 ~1 ~-7 ~-11 ~4 ~-7 $(d)_fence
$fill ~-7 ~1 ~-11 ~-7 ~4 ~-11 $(d)_fence
$fill ~-7 ~1 ~-7 ~-7 ~4 ~-7 $(d)_fence
fill ~-11 ~5 ~-11 ~-7 ~5 ~-7 cyan_wool
fill ~-10 ~5 ~-11 ~-10 ~5 ~-7 white_wool
fill ~-8 ~5 ~-11 ~-8 ~5 ~-7 white_wool
setblock ~-9 ~5 ~-9 shroomlight
execute positioned ~-9 ~1 ~-9 run function isekai:c/npc {k:"constructor"}
$fill ~7 ~1 ~-11 ~7 ~4 ~-11 $(d)_fence
$fill ~7 ~1 ~-7 ~7 ~4 ~-7 $(d)_fence
$fill ~11 ~1 ~-11 ~11 ~4 ~-11 $(d)_fence
$fill ~11 ~1 ~-7 ~11 ~4 ~-7 $(d)_fence
fill ~7 ~5 ~-11 ~11 ~5 ~-7 orange_wool
fill ~8 ~5 ~-11 ~8 ~5 ~-7 white_wool
fill ~10 ~5 ~-11 ~10 ~5 ~-7 white_wool
setblock ~9 ~5 ~-9 shroomlight
execute positioned ~9 ~1 ~-9 run function isekai:c/npc {k:"aventurero"}
$fill ~-11 ~1 ~7 ~-11 ~4 ~7 $(d)_fence
$fill ~-11 ~1 ~11 ~-11 ~4 ~11 $(d)_fence
$fill ~-7 ~1 ~7 ~-7 ~4 ~7 $(d)_fence
$fill ~-7 ~1 ~11 ~-7 ~4 ~11 $(d)_fence
fill ~-11 ~5 ~7 ~-7 ~5 ~11 yellow_wool
fill ~-10 ~5 ~7 ~-10 ~5 ~11 white_wool
fill ~-8 ~5 ~7 ~-8 ~5 ~11 white_wool
setblock ~-9 ~5 ~9 shroomlight
execute positioned ~-9 ~1 ~9 run function isekai:c/npc {k:"inmobiliaria"}
$fill ~7 ~1 ~7 ~7 ~4 ~7 $(d)_fence
$fill ~7 ~1 ~11 ~7 ~4 ~11 $(d)_fence
$fill ~11 ~1 ~7 ~11 ~4 ~7 $(d)_fence
$fill ~11 ~1 ~11 ~11 ~4 ~11 $(d)_fence
fill ~7 ~5 ~7 ~11 ~5 ~11 green_wool
fill ~8 ~5 ~7 ~8 ~5 ~11 white_wool
fill ~10 ~5 ~7 ~10 ~5 ~11 white_wool
setblock ~9 ~5 ~9 shroomlight
execute positioned ~9 ~1 ~9 run function isekai:c/npc {k:"cocinera"}
$fill ~-2 ~1 ~-2 ~2 ~1 ~2 $(rb)
fill ~-1 ~1 ~-1 ~1 ~1 ~1 crying_obsidian
$fill ~-2 ~2 ~-2 ~-2 ~5 ~-2 $(w)
setblock ~-2 ~6 ~-2 sea_lantern
$fill ~-2 ~2 ~2 ~-2 ~5 ~2 $(w)
setblock ~-2 ~6 ~2 sea_lantern
$fill ~2 ~2 ~-2 ~2 ~5 ~-2 $(w)
setblock ~2 ~6 ~-2 sea_lantern
$fill ~2 ~2 ~2 ~2 ~5 ~2 $(w)
setblock ~2 ~6 ~2 sea_lantern
fill ~ ~2 ~ ~ ~6 ~ amethyst_block
setblock ~ ~7 ~ sea_lantern
setblock ~ ~8 ~ end_rod[facing=up]
$summon text_display ~ ~10 ~ {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'[{"text":"$(n)\\n","color":"gold","bold":true},{"text":"Pilar de viaje: acércate","color":"aqua","bold":false}]'}
summon marker ~ ~1 ~ {Tags:["isekai_c","isekai_pilar"]}
summon marker ~ ~1 ~ {Tags:["isekai_c","isekai_plaza"]}
$fill ~16 ~1 ~5 ~16 ~3 ~5 $(d)_fence
setblock ~16 ~4 ~5 lantern
$fill ~-16 ~1 ~5 ~-16 ~3 ~5 $(d)_fence
setblock ~-16 ~4 ~5 lantern
$fill ~16 ~1 ~-5 ~16 ~3 ~-5 $(d)_fence
setblock ~16 ~4 ~-5 lantern
$fill ~-16 ~1 ~-5 ~-16 ~3 ~-5 $(d)_fence
setblock ~-16 ~4 ~-5 lantern
$fill ~5 ~1 ~16 ~5 ~3 ~16 $(d)_fence
setblock ~5 ~4 ~16 lantern
$fill ~-5 ~1 ~16 ~-5 ~3 ~16 $(d)_fence
setblock ~-5 ~4 ~16 lantern
$fill ~5 ~1 ~-16 ~5 ~3 ~-16 $(d)_fence
setblock ~5 ~4 ~-16 lantern
$fill ~-5 ~1 ~-16 ~-5 ~3 ~-16 $(d)_fence
setblock ~-5 ~4 ~-16 lantern
$fill ~26 ~1 ~5 ~26 ~3 ~5 $(d)_fence
setblock ~26 ~4 ~5 lantern
$fill ~-26 ~1 ~5 ~-26 ~3 ~5 $(d)_fence
setblock ~-26 ~4 ~5 lantern
$fill ~26 ~1 ~-5 ~26 ~3 ~-5 $(d)_fence
setblock ~26 ~4 ~-5 lantern
$fill ~-26 ~1 ~-5 ~-26 ~3 ~-5 $(d)_fence
setblock ~-26 ~4 ~-5 lantern
$fill ~5 ~1 ~26 ~5 ~3 ~26 $(d)_fence
setblock ~5 ~4 ~26 lantern
$fill ~-5 ~1 ~26 ~-5 ~3 ~26 $(d)_fence
setblock ~-5 ~4 ~26 lantern
$fill ~5 ~1 ~-26 ~5 ~3 ~-26 $(d)_fence
setblock ~5 ~4 ~-26 lantern
$fill ~-5 ~1 ~-26 ~-5 ~3 ~-26 $(d)_fence
setblock ~-5 ~4 ~-26 lantern
$fill ~36 ~1 ~5 ~36 ~3 ~5 $(d)_fence
setblock ~36 ~4 ~5 lantern
$fill ~-36 ~1 ~5 ~-36 ~3 ~5 $(d)_fence
setblock ~-36 ~4 ~5 lantern
$fill ~36 ~1 ~-5 ~36 ~3 ~-5 $(d)_fence
setblock ~36 ~4 ~-5 lantern
$fill ~-36 ~1 ~-5 ~-36 ~3 ~-5 $(d)_fence
setblock ~-36 ~4 ~-5 lantern
$fill ~5 ~1 ~36 ~5 ~3 ~36 $(d)_fence
setblock ~5 ~4 ~36 lantern
$fill ~-5 ~1 ~36 ~-5 ~3 ~36 $(d)_fence
setblock ~-5 ~4 ~36 lantern
$fill ~5 ~1 ~-36 ~5 ~3 ~-36 $(d)_fence
setblock ~5 ~4 ~-36 lantern
$fill ~-5 ~1 ~-36 ~-5 ~3 ~-36 $(d)_fence
setblock ~-5 ~4 ~-36 lantern
$place feature $(t) ~36 ~1 ~36
$place feature $(t) ~30 ~1 ~36
$place feature $(t) ~-38 ~1 ~-37
$place feature $(t) ~-20 ~1 ~-37
$place feature $(t) ~20 ~1 ~-37
$place feature $(t) ~38 ~1 ~-37
$place feature $(t) ~-30 ~1 ~37
$place feature $(t) ~-10 ~1 ~37
$place feature $(t) ~14 ~1 ~37
$fill ~-12 ~ ~-17 ~-6 ~ ~-15 $(g)
$fill ~-12 ~1 ~-16 ~-12 ~3 ~-16 $(l)
$setblock ~-12 ~4 ~-16 $(rb)
setblock ~-12 ~5 ~-16 lantern
$fill ~-6 ~1 ~-16 ~-6 ~3 ~-16 $(l)
$setblock ~-6 ~4 ~-16 $(rb)
setblock ~-6 ~5 ~-16 lantern
$fill ~-11 ~4 ~-16 ~-7 ~4 ~-16 $(d)_slab[type=top]
$setblock ~-11 ~1 ~-16 $(w)
$setblock ~-11 ~2 ~-16 potted_$(flor)
$setblock ~-7 ~1 ~-16 $(w)
$setblock ~-7 ~2 ~-16 potted_$(flor)
$fill ~-10 ~1 ~-16 ~-8 ~1 ~-16 $(d)_stairs[facing=north]
setblock ~-9 ~3 ~-16 lantern[hanging=true]
$fill ~-12 ~ ~15 ~-6 ~ ~17 $(g)
$fill ~-12 ~1 ~16 ~-12 ~3 ~16 $(l)
$setblock ~-12 ~4 ~16 $(rb)
setblock ~-12 ~5 ~16 lantern
$fill ~-6 ~1 ~16 ~-6 ~3 ~16 $(l)
$setblock ~-6 ~4 ~16 $(rb)
setblock ~-6 ~5 ~16 lantern
$fill ~-11 ~4 ~16 ~-7 ~4 ~16 $(d)_slab[type=top]
$setblock ~-11 ~1 ~16 $(w)
$setblock ~-11 ~2 ~16 potted_$(flor)
$setblock ~-7 ~1 ~16 $(w)
$setblock ~-7 ~2 ~16 potted_$(flor)
$fill ~-10 ~1 ~16 ~-8 ~1 ~16 $(d)_stairs[facing=south]
setblock ~-9 ~3 ~16 lantern[hanging=true]
$fill ~6 ~ ~-17 ~12 ~ ~-15 $(g)
$fill ~6 ~1 ~-16 ~6 ~3 ~-16 $(l)
$setblock ~6 ~4 ~-16 $(rb)
setblock ~6 ~5 ~-16 lantern
$fill ~12 ~1 ~-16 ~12 ~3 ~-16 $(l)
$setblock ~12 ~4 ~-16 $(rb)
setblock ~12 ~5 ~-16 lantern
$fill ~7 ~4 ~-16 ~11 ~4 ~-16 $(d)_slab[type=top]
$setblock ~7 ~1 ~-16 $(w)
$setblock ~7 ~2 ~-16 potted_$(flor)
$setblock ~11 ~1 ~-16 $(w)
$setblock ~11 ~2 ~-16 potted_$(flor)
$fill ~8 ~1 ~-16 ~10 ~1 ~-16 $(d)_stairs[facing=north]
setblock ~9 ~3 ~-16 lantern[hanging=true]
$fill ~6 ~ ~15 ~12 ~ ~17 $(g)
$fill ~6 ~1 ~16 ~6 ~3 ~16 $(l)
$setblock ~6 ~4 ~16 $(rb)
setblock ~6 ~5 ~16 lantern
$fill ~12 ~1 ~16 ~12 ~3 ~16 $(l)
$setblock ~12 ~4 ~16 $(rb)
setblock ~12 ~5 ~16 lantern
$fill ~7 ~4 ~16 ~11 ~4 ~16 $(d)_slab[type=top]
$setblock ~7 ~1 ~16 $(w)
$setblock ~7 ~2 ~16 potted_$(flor)
$setblock ~11 ~1 ~16 $(w)
$setblock ~11 ~2 ~16 potted_$(flor)
$fill ~8 ~1 ~16 ~10 ~1 ~16 $(d)_stairs[facing=south]
setblock ~9 ~3 ~16 lantern[hanging=true]
$fill ~28 ~ ~25 ~34 ~ ~31 $(g)
$fill ~29 ~1 ~26 ~33 ~1 ~30 $(w)
fill ~30 ~1 ~27 ~32 ~1 ~29 water
$setblock ~31 ~1 ~28 $(w)
$setblock ~31 ~2 ~28 $(s)
setblock ~31 ~3 ~28 sea_lantern
