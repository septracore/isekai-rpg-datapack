data modify storage isekai:tmp llave.tipo set value u
data modify storage isekai:tmp llave.u0 set from entity @s UUID[0]
data modify storage isekai:tmp llave.u1 set from entity @s UUID[1]
data modify storage isekai:tmp llave.u2 set from entity @s UUID[2]
data modify storage isekai:tmp llave.u3 set from entity @s UUID[3]
scoreboard players operation #operacion isekai_t = @s banco
scoreboard players operation #slot isekai_t = @s banco
execute if score @s banco matches 1001..9999 run scoreboard players remove #slot isekai_t 1000
execute if score @s banco matches 10000..19999 run scoreboard players remove #slot isekai_t 10000
execute if score @s banco matches 20000.. run scoreboard players remove #slot isekai_t 20000
execute unless score #slot isekai_t matches 1.. run return 0
execute if score #slot isekai_t > @s espacios run return run tellraw @s {"text":"Espacio no contratado."}
execute store result storage isekai:tmp llave.s int 1 run scoreboard players get #slot isekai_t
function isekai:banco/operar with storage isekai:tmp llave
