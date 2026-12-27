$execute positioned $(x) 64 $(z) unless loaded ~$(k) ~ ~$(k) run return run schedule function isekai:admin/mide 40t replace
$execute positioned $(x) 64 $(z) unless loaded ~-$(k) ~ ~-$(k) run return run schedule function isekai:admin/mide 40t replace
$execute positioned $(x) 64 $(z) unless loaded ~-$(k) ~ ~$(k) run return run schedule function isekai:admin/mide 40t replace
$execute positioned $(x) 64 $(z) unless loaded ~$(k) ~ ~-$(k) run return run schedule function isekai:admin/mide 40t replace
kill @e[tag=isekai_alt]
scoreboard players set #sum isekai_t 0
scoreboard players set #min isekai_t 999
scoreboard players set #max isekai_t -99
scoreboard players set #agua isekai_t 0
$execute positioned $(x) 64 $(z) positioned ~0 ~ ~0 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~-32 ~ ~-32 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~-32 ~ ~0 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~-32 ~ ~32 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~0 ~ ~-32 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~0 ~ ~32 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~32 ~ ~-32 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~32 ~ ~0 positioned over motion_blocking_no_leaves run function isekai:admin/punto
$execute positioned $(x) 64 $(z) positioned ~32 ~ ~32 positioned over motion_blocking_no_leaves run function isekai:admin/punto
scoreboard players set #9 isekai_t 9
scoreboard players operation #sum isekai_t /= #9 isekai_t
scoreboard players remove #sum isekai_t 1
$execute store result storage isekai:c c$(i).y int 1 run scoreboard players get #sum isekai_t
execute store result storage isekai:a r.y int 1 run scoreboard players get #sum isekai_t
execute store result storage isekai:a r.a int 1 run scoreboard players get #min isekai_t
execute store result storage isekai:a r.b int 1 run scoreboard players get #max isekai_t
execute store result storage isekai:a r.w int 1 run scoreboard players get #agua isekai_t
$data modify storage isekai:a r merge value {i:$(i),x:$(x),z:$(z)}
function isekai:admin/construye with storage isekai:a r
