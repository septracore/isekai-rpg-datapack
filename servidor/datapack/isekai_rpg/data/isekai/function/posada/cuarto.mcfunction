execute store result score #hoy isekai_t run time query day
execute if score @s salida > #hoy isekai_t run return 1
tp @s ~5 ~-5 ~5
tellraw @s {"text":"Recepción · 1, 7 o 30 días de juego. Usa /trigger hospedaje set 1, 2 o 3. Precios 5, 25 o 90 plata.","color":"yellow"}
