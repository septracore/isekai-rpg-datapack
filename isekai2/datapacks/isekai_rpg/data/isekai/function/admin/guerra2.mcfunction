scoreboard players add #gt isekai_t 1
scoreboard players set #gs isekai_t 0
execute if score #gt isekai_t matches 5.. run return run function isekai:admin/guerra_fin
execute if score #gt isekai_t matches 1 in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_m {a:"zombie",b:"skeleton",c:"husk",j:"irons_spellbooks:necromancer"}
execute if score #gt isekai_t matches 2 in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_m {a:"tensura:goblin",b:"tensura:direwolf",c:"tensura:orc",j:"tensura:orc_lord"}
execute if score #gt isekai_t matches 3 in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_m {a:"pillager",b:"vindicator",c:"witch",j:"ravager"}
execute if score #gt isekai_t matches 4 in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_m {a:"spider",b:"tensura:black_spider",c:"tensura:giant_ant",j:"tensura:knight_spider"}
schedule function isekai:admin/guerra3 10t replace
