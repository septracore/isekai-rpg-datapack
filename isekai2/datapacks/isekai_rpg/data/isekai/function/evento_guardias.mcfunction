# Cada 5 segundos: refuerzos hasta 8, animo para los guardias, y ambos bandos se buscan
execute store result score #g isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_refuerzo,distance=..90]
execute if score #g isekai_t matches ..6 positioned ~3 ~ ~-22 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {t:"isekai_refuerzo"}
execute if score #g isekai_t matches ..7 positioned ~-3 ~ ~-22 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {t:"isekai_refuerzo"}
execute if score #g isekai_t matches ..5 positioned ~6 ~ ~-22 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {t:"isekai_refuerzo"}
execute if score #g isekai_t matches ..4 positioned ~-6 ~ ~-22 positioned over motion_blocking_no_leaves run function isekai:c/guardia_nueva {t:"isekai_refuerzo"}
effect give @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..90] strength 7 1 true
effect give @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..90] resistance 7 1 true
effect give @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..90] regeneration 7 1 true
effect give @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..90] speed 7 0 true
execute as @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..90] at @s if entity @e[tag=isekai_ev,distance=..48] run damage @s 0.01 minecraft:mob_attack by @e[tag=isekai_ev,distance=..48,limit=1,sort=nearest]
execute as @e[tag=isekai_ev,distance=..90] at @s if entity @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..5] run damage @s 6 minecraft:mob_attack by @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..5,limit=1,sort=nearest]
