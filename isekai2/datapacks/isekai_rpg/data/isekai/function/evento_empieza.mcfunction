# Una ciudad al azar es atacada fuera de su puerta sur
execute store result score #ev_c isekai_t run random value 1..8
execute store result score #ev_t isekai_t run random value 1..4
scoreboard players set #ev isekai_t 1
scoreboard players set #ev_o isekai_t 0
scoreboard players set #ev_s isekai_t 1200
execute store result storage isekai:v i int 1 run scoreboard players get #ev_c isekai_t
function isekai:evento_datos with storage isekai:v
function isekai:evento_aviso with storage isekai:e p
