# Elige 3 misiones nuevas (cada hora de juego = 3 dias del mundo)
scoreboard players operation #dia isekai_t = #d isekai_dia
execute store result storage isekai:m a int 1 run random value 0..7
execute store result storage isekai:m b int 1 run random value 8..15
execute store result storage isekai:m c int 1 run random value 16..23
function isekai:misiones_elige with storage isekai:m
