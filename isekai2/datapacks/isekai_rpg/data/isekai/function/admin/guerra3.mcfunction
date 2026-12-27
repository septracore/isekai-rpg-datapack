scoreboard players add #gs isekai_t 5
execute in overworld positioned 75 68 -116 positioned over motion_blocking_no_leaves run function isekai:evento_guardias
execute store result score #a isekai_t if entity @e[tag=isekai_ev]
execute store result score #b isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_guardia]
scoreboard players operation #c isekai_t = #gt isekai_t
scoreboard players operation #d isekai_t = #gs isekai_t
function isekai:admin/guerra_di {t:"enemigos, guardias, tipo, segundos"}
execute if score #a isekai_t matches 0 run return run schedule function isekai:admin/guerra2 20t replace
execute if score #gs isekai_t matches 120.. run say PRUEBA no vencieron a tiempo
execute if score #gs isekai_t matches 120.. as @e[tag=isekai_ev] run say PRUEBA sobrevive
execute if score #gs isekai_t matches 120.. as @e[tag=isekai_ev] at @s run function isekai:borrar
execute if score #gs isekai_t matches 120.. run return run schedule function isekai:admin/guerra2 20t replace
schedule function isekai:admin/guerra3 100t replace
