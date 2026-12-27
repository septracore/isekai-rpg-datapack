# Cada 5 segundos: ciudades, dia de misiones y turno de incursion
schedule function isekai:lento 100t replace
execute unless entity @a run return 0
function isekai:c/revisar with storage isekai:c c1
function isekai:c/revisar with storage isekai:c c2
function isekai:c/revisar with storage isekai:c c3
function isekai:c/revisar with storage isekai:c c4
function isekai:c/revisar with storage isekai:c c5
function isekai:c/revisar with storage isekai:c c6
function isekai:c/revisar with storage isekai:c c7
function isekai:c/revisar with storage isekai:c c8
execute store result score #d isekai_dia run time query gametime
scoreboard players set #hora isekai_t 72000
scoreboard players operation #d isekai_dia /= #hora isekai_t
scoreboard players add #d isekai_dia 1
execute unless score #dia isekai_t = #d isekai_dia run function isekai:misiones_dia
execute if score #ev isekai_t matches 0 as @e[tag=isekai_refuerzo] at @s run function isekai:borrar
execute if score #ev isekai_t matches 0 as @e[tag=isekai_ev] at @s run function isekai:borrar
execute if score #ev isekai_t matches 0 run scoreboard players remove #ev_n isekai_t 10
execute if score #ev isekai_t matches 0 if score #ev_n isekai_t matches ..0 run function isekai:evento_empieza
