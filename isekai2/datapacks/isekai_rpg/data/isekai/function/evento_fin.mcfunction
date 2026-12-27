$tellraw @a {"text":"$(t)","color":"$(c)","bold":true}
bossbar remove isekai:ev
execute as @e[tag=isekai_ev] at @s run tp @s ~ -400 ~
execute as @e[tag=isekai_refuerzo] at @s run tp @s ~ -400 ~
scoreboard players set #ev isekai_t 0
scoreboard players set #ev_c isekai_t 0
scoreboard players set #ev_n isekai_t 3600
