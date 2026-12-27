execute if score #o isekai_t matches 0 run return 0
scoreboard players remove #o isekai_t 1
scoreboard players add #s isekai_t 50
clear @s magic_coins:gold_coin 1
give @s magic_coins:silver_coin 50
execute if score #s isekai_t < #n isekai_t run return run function isekai:pagar_oro
execute store result storage isekai:v n int 1 run scoreboard players get #n isekai_t
function isekai:pagar_quita with storage isekai:v
return 1
