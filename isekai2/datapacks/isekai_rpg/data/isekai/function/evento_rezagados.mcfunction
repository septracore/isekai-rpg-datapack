# Cada 20 segundos: el que se perdio vuelve a la puerta
execute as @e[tag=isekai_ev,distance=..90] at @s unless entity @e[type=guardvillagers:guard,tag=isekai_guardia,distance=..14] unless entity @a[distance=..14] run tag @s add isekai_lejos
tp @e[tag=isekai_lejos,distance=..120] ~ ~1 ~
tag @e[tag=isekai_lejos] remove isekai_lejos
