execute positioned ~-19 ~ ~-12 run function isekai:c/base with storage isekai:b p
$execute positioned ~-19 ~5 ~-12 run function isekai:c/tejado_$(rt) with storage isekai:b p
fill ~-23 ~1 ~-16 ~-23 ~4 ~-8 iron_bars
fill ~-23 ~1 ~-15 ~-23 ~2 ~-9 gold_block
fill ~-16 ~1 ~-16 ~-16 ~1 ~-14 polished_blackstone
fill ~-16 ~1 ~-10 ~-16 ~1 ~-8 polished_blackstone
setblock ~-15 ~1 ~-8 ender_chest[facing=west]
setblock ~-15 ~1 ~-16 ender_chest[facing=west]
execute positioned ~-17 ~1 ~-12 run function isekai:c/npc {k:"banquero"}
summon text_display ~-19 ~6 ~-5 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"BANCO","color":"gold","bold":true}'}
summon text_display ~-19 ~6 ~-19 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"BANCO","color":"gold","bold":true}'}
execute positioned ~19 ~ ~-12 run function isekai:c/base with storage isekai:b p
$execute positioned ~19 ~5 ~-12 run function isekai:c/tejado_$(rt) with storage isekai:b p
setblock ~15 ~1 ~-16 white_bed[part=head,facing=north]
setblock ~15 ~1 ~-15 white_bed[part=foot,facing=north]
setblock ~15 ~1 ~-13 white_bed[part=head,facing=north]
setblock ~15 ~1 ~-12 white_bed[part=foot,facing=north]
setblock ~15 ~1 ~-10 white_bed[part=head,facing=north]
setblock ~15 ~1 ~-9 white_bed[part=foot,facing=north]
setblock ~23 ~1 ~-16 brewing_stand
setblock ~23 ~1 ~-15 water_cauldron[level=3]
fill ~23 ~1 ~-9 ~23 ~2 ~-8 bookshelf
fill ~18 ~8 ~-18 ~20 ~10 ~-18 white_concrete
fill ~19 ~8 ~-18 ~19 ~10 ~-18 red_concrete
fill ~18 ~9 ~-18 ~20 ~9 ~-18 red_concrete
fill ~18 ~8 ~-6 ~20 ~10 ~-6 white_concrete
fill ~19 ~8 ~-6 ~19 ~10 ~-6 red_concrete
fill ~18 ~9 ~-6 ~20 ~9 ~-6 red_concrete
execute positioned ~21 ~1 ~-12 run function isekai:c/npc {k:"sanadora"}
summon marker ~19 ~1 ~-12 {Tags:["isekai_c","isekai_hospital"]}
summon text_display ~19 ~6 ~-5 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"HOSPITAL","color":"gold","bold":true}'}
summon text_display ~19 ~6 ~-19 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"HOSPITAL","color":"gold","bold":true}'}
execute positioned ~-19 ~ ~12 run function isekai:c/base with storage isekai:b p
execute positioned ~-19 ~5 ~12 run function isekai:c/base with storage isekai:b p
$execute positioned ~-19 ~10 ~12 run function isekai:c/tejado_$(rt) with storage isekai:b p
$fill ~-20 ~6 ~7 ~-18 ~8 ~7 $(c)_stained_glass_pane
$fill ~-20 ~6 ~17 ~-18 ~8 ~17 $(c)_stained_glass_pane
fill ~-15 ~1 ~16 ~-15 ~6 ~16 ladder[facing=west]
fill ~-23 ~1 ~8 ~-23 ~3 ~16 bookshelf
setblock ~-15 ~1 ~8 lectern[facing=west]
setblock ~-15 ~1 ~9 cartography_table
fill ~-21 ~1 ~11 ~-17 ~1 ~13 red_carpet
$fill ~-22 ~6 ~10 ~-16 ~6 ~14 $(d)_slab[type=top]
execute positioned ~-17 ~1 ~10 run function isekai:c/npc {k:"gremio"}
summon marker ~-19 ~1 ~12 {Tags:["isekai_c","isekai_gremio"]}
summon text_display ~-19 ~11 ~19 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"GREMIO DE AVENTUREROS","color":"gold","bold":true}'}
summon text_display ~-19 ~11 ~5 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"GREMIO DE AVENTUREROS","color":"gold","bold":true}'}
execute positioned ~-32 ~ ~12 run function isekai:c/base with storage isekai:b p
$execute positioned ~-32 ~5 ~12 run function isekai:c/tejado_$(rt) with storage isekai:b p
fill ~-36 ~1 ~9 ~-36 ~1 ~15 blast_furnace[facing=east]
fill ~-36 ~2 ~9 ~-36 ~4 ~15 bricks
fill ~-36 ~2 ~12 ~-36 ~16 ~12 bricks
setblock ~-36 ~17 ~12 campfire
setblock ~-28 ~1 ~9 smithing_table
setblock ~-28 ~1 ~11 anvil[facing=north]
setblock ~-28 ~1 ~13 grindstone[face=floor,facing=west]
setblock ~-28 ~1 ~15 lava_cauldron
setblock ~-33 ~1 ~12 anvil[facing=west]
execute positioned ~-30 ~1 ~12 run function isekai:c/npc {k:"herrero"}
summon marker ~-32 ~1 ~12 {Tags:["isekai_c","isekai_forja"]}
summon text_display ~-32 ~6 ~19 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"HERRERÍA Y FORJA","color":"gold","bold":true}'}
summon text_display ~-32 ~6 ~5 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"HERRERÍA Y FORJA","color":"gold","bold":true}'}
execute positioned ~19 ~ ~12 run function isekai:c/casa2 with storage isekai:b p
execute positioned ~19 ~ ~12 run function isekai:c/habitaciones with storage isekai:b p
fill ~15 ~1 ~14 ~16 ~1 ~16 barrel[facing=up]
$fill ~22 ~1 ~11 ~22 ~1 ~14 $(d)_slab[type=top]
execute positioned ~21 ~1 ~13 run function isekai:c/npc {k:"posadera"}
summon text_display ~19 ~11 ~19 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"POSADA","color":"gold","bold":true}'}
summon text_display ~19 ~11 ~5 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"POSADA","color":"gold","bold":true}'}
execute positioned ~32 ~ ~12 run function isekai:c/base with storage isekai:b p
$execute positioned ~32 ~5 ~12 run function isekai:c/tejado_$(rt) with storage isekai:b p
setblock ~28 ~1 ~8 target
setblock ~28 ~2 ~8 target
fill ~28 ~1 ~15 ~28 ~2 ~16 hay_block
execute positioned ~36 ~1 ~9 rotated 90 0 run function isekai:c/guardia with storage isekai:b p
execute positioned ~36 ~1 ~12 rotated 90 0 run function isekai:c/guardia with storage isekai:b p
execute positioned ~36 ~1 ~15 rotated 90 0 run function isekai:c/guardia with storage isekai:b p
execute positioned ~32 ~1 ~12 run function isekai:c/npc {k:"capitan"}
summon text_display ~32 ~6 ~19 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"CUARTEL","color":"gold","bold":true}'}
summon text_display ~32 ~6 ~5 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"CUARTEL","color":"gold","bold":true}'}
execute positioned ~-32 ~ ~-12 run function isekai:c/torre with storage isekai:b p
fill ~-33 ~1 ~-15 ~-31 ~3 ~-15 air
fill ~-33 ~1 ~-9 ~-31 ~3 ~-9 air
fill ~-34 ~ ~-14 ~-30 ~ ~-10 polished_blackstone_bricks
fill ~-34 ~1 ~-14 ~-34 ~4 ~-10 bookshelf
setblock ~-30 ~1 ~-14 enchanting_table
setblock ~-30 ~1 ~-10 amethyst_block
fill ~-32 ~24 ~-12 ~-32 ~26 ~-12 amethyst_block
setblock ~-32 ~27 ~-12 end_rod[facing=up]
setblock ~-32 ~5 ~-12 sea_lantern
execute positioned ~-31 ~1 ~-12 run function isekai:c/npc {k:"maga"}
summon text_display ~-32 ~5 ~-7 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"TORRE DE MAGIA","color":"gold","bold":true}'}
summon text_display ~-32 ~5 ~-17 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"TORRE DE MAGIA","color":"gold","bold":true}'}
$fill ~28 ~ ~-29 ~38 ~9 ~-11 $(b) hollow
$fill ~28 ~ ~-29 ~38 ~ ~-11 $(g)
$fill ~28 ~ ~-29 ~28 ~10 ~-29 $(w)
$fill ~28 ~ ~-25 ~28 ~10 ~-25 $(w)
$fill ~28 ~ ~-21 ~28 ~10 ~-21 $(w)
$fill ~28 ~ ~-17 ~28 ~10 ~-17 $(w)
$fill ~28 ~ ~-11 ~28 ~10 ~-11 $(w)
fill ~28 ~3 ~-27 ~28 ~7 ~-27 yellow_stained_glass_pane
fill ~28 ~3 ~-23 ~28 ~7 ~-23 yellow_stained_glass_pane
fill ~28 ~3 ~-19 ~28 ~7 ~-19 yellow_stained_glass_pane
fill ~28 ~3 ~-14 ~28 ~7 ~-14 yellow_stained_glass_pane
$fill ~38 ~ ~-29 ~38 ~10 ~-29 $(w)
$fill ~38 ~ ~-25 ~38 ~10 ~-25 $(w)
$fill ~38 ~ ~-21 ~38 ~10 ~-21 $(w)
$fill ~38 ~ ~-17 ~38 ~10 ~-17 $(w)
$fill ~38 ~ ~-11 ~38 ~10 ~-11 $(w)
fill ~38 ~3 ~-27 ~38 ~7 ~-27 yellow_stained_glass_pane
fill ~38 ~3 ~-23 ~38 ~7 ~-23 yellow_stained_glass_pane
fill ~38 ~3 ~-19 ~38 ~7 ~-19 yellow_stained_glass_pane
fill ~38 ~3 ~-14 ~38 ~7 ~-14 yellow_stained_glass_pane
$fill ~27 ~9 ~-30 ~27 ~9 ~-10 $(tj)_stairs[facing=east]
$fill ~39 ~9 ~-30 ~39 ~9 ~-10 $(tj)_stairs[facing=west]
$fill ~28 ~10 ~-30 ~28 ~10 ~-10 $(tj)_stairs[facing=east]
$fill ~38 ~10 ~-30 ~38 ~10 ~-10 $(tj)_stairs[facing=west]
$fill ~29 ~10 ~-29 ~37 ~10 ~-11 $(b)
$fill ~29 ~11 ~-30 ~29 ~11 ~-10 $(tj)_stairs[facing=east]
$fill ~37 ~11 ~-30 ~37 ~11 ~-10 $(tj)_stairs[facing=west]
$fill ~30 ~11 ~-29 ~36 ~11 ~-11 $(b)
$fill ~30 ~12 ~-30 ~30 ~12 ~-10 $(tj)_stairs[facing=east]
$fill ~36 ~12 ~-30 ~36 ~12 ~-10 $(tj)_stairs[facing=west]
$fill ~31 ~12 ~-29 ~35 ~12 ~-11 $(b)
$fill ~31 ~13 ~-30 ~31 ~13 ~-10 $(tj)_stairs[facing=east]
$fill ~35 ~13 ~-30 ~35 ~13 ~-10 $(tj)_stairs[facing=west]
$fill ~32 ~13 ~-29 ~34 ~13 ~-11 $(b)
$fill ~32 ~14 ~-30 ~32 ~14 ~-10 $(tj)_stairs[facing=east]
$fill ~34 ~14 ~-30 ~34 ~14 ~-10 $(tj)_stairs[facing=west]
$fill ~33 ~14 ~-29 ~33 ~14 ~-11 $(b)
$fill ~33 ~15 ~-30 ~33 ~15 ~-10 $(tj)_slab
fill ~32 ~1 ~-11 ~34 ~4 ~-11 air
fill ~33 ~1 ~-28 ~33 ~1 ~-12 white_carpet
fill ~31 ~3 ~-29 ~35 ~7 ~-29 white_stained_glass
fill ~33 ~3 ~-29 ~33 ~7 ~-29 yellow_stained_glass
fill ~31 ~1 ~-27 ~35 ~1 ~-27 chiseled_quartz_block
setblock ~31 ~2 ~-27 candle[candles=3,lit=true]
setblock ~35 ~2 ~-27 candle[candles=3,lit=true]
$fill ~29 ~1 ~-20 ~31 ~1 ~-20 $(d)_stairs[facing=south]
$fill ~35 ~1 ~-20 ~37 ~1 ~-20 $(d)_stairs[facing=south]
$fill ~29 ~1 ~-17 ~31 ~1 ~-17 $(d)_stairs[facing=south]
$fill ~35 ~1 ~-17 ~37 ~1 ~-17 $(d)_stairs[facing=south]
$fill ~29 ~1 ~-14 ~31 ~1 ~-14 $(d)_stairs[facing=south]
$fill ~35 ~1 ~-14 ~37 ~1 ~-14 $(d)_stairs[facing=south]
fill ~33 ~8 ~-24 ~33 ~8 ~-24 lantern[hanging=true]
fill ~33 ~8 ~-16 ~33 ~8 ~-16 lantern[hanging=true]
fill ~33 ~16 ~-11 ~33 ~20 ~-11 gold_block
fill ~32 ~19 ~-11 ~34 ~19 ~-11 gold_block
execute positioned ~33 ~1 ~-25 run function isekai:c/npc {k:"sacerdote"}
summon marker ~33 ~1 ~-20 {Tags:["isekai_c","isekai_iglesia"]}
summon text_display ~33 ~6 ~-9 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"IGLESIA","color":"gold","bold":true}'}
summon text_display ~-9 ~3 ~-9 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"ARTESANÍA · /trigger gremio set 13","color":"gold","bold":true}'}
summon text_display ~-30 ~3 ~12 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"HERRERÍA · /trigger gremio set 14","color":"gold","bold":true}'}
summon text_display ~9 ~3 ~9 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"COCINA · /trigger gremio set 15","color":"gold","bold":true}'}
summon text_display ~-31 ~3 ~-12 {Tags:["isekai_c"],billboard:"center",alignment:"center",text:'{"text":"MAGIA · /trigger gremio set 16","color":"gold","bold":true}'}
