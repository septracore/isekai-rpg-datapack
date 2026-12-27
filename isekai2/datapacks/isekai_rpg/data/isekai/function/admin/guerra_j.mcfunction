execute if score #gt isekai_t matches 5.. run return 0
scoreboard players add #gj isekai_t 1
execute in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_jefe
execute if score #gj isekai_t matches 20.. in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_rezagados
execute if score #gj isekai_t matches 20.. run scoreboard players set #gj isekai_t 0
schedule function isekai:admin/guerra_j 20t replace
