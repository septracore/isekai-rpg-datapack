# Bucle de la incursion (dos veces por segundo)
scoreboard players remove #ev_s isekai_t 1
execute store result bossbar isekai:ev value run scoreboard players get #ev_s isekai_t
bossbar set isekai:ev players @a
execute if score #ev_s isekai_t matches ..0 run return run function isekai:evento_fin {t:"La incursión terminó: los monstruos se retiraron.",c:"gray"}
function isekai:evento_lugar with storage isekai:e p
