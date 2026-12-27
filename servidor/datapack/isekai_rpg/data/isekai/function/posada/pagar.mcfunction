execute store result score #hoy isekai_t run time query day
execute if score @s salida > #hoy isekai_t run return run tellraw @s {"text":"Tu estancia sigue activa."}
execute if score @s hospedaje matches 1 run function isekai:posada/reserva {n:5,dias:1}
execute if score @s hospedaje matches 2 run function isekai:posada/reserva {n:25,dias:7}
execute if score @s hospedaje matches 3 run function isekai:posada/reserva {n:90,dias:30}
