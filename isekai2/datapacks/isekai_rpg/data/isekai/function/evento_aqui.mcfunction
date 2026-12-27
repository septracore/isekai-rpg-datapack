scoreboard players set #10 isekai_t 10
scoreboard players operation #t isekai_t = #ev_s isekai_t
scoreboard players operation #t isekai_t %= #10 isekai_t
execute if score #t isekai_t matches 0 run function isekai:evento_guardias
scoreboard players set #2 isekai_t 2
scoreboard players operation #t isekai_t %= #2 isekai_t
execute if score #t isekai_t matches 0 run function isekai:evento_jefe
scoreboard players set #40 isekai_t 40
scoreboard players operation #t isekai_t = #ev_s isekai_t
scoreboard players operation #t isekai_t %= #40 isekai_t
execute if score #t isekai_t matches 0 run function isekai:evento_rezagados
function isekai:evento_oleada
