$tellraw @a {"text":"$(t)","color":"$(c)","bold":true}
bossbar remove isekai:ev
execute as @e[tag=isekai_ev] at @s run function isekai:borrar
execute as @e[tag=isekai_refuerzo] at @s run function isekai:borrar
scoreboard players set #ev isekai_t 0
scoreboard players set #ev_c isekai_t 0
scoreboard players set #ev_n isekai_t 3600
