scoreboard players set #10 isekai_t 10
scoreboard players operation #t isekai_t = #ev_s isekai_t
scoreboard players operation #t isekai_t %= #10 isekai_t
execute if score #t isekai_t matches 0 run function isekai:evento_guardias
function isekai:evento_oleada
