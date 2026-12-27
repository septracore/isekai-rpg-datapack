execute store result score #hoy isekai_t run time query day
execute unless block ~2 ~5 ~-2 minecraft:iron_door run return run tellraw @s {"text":"Esta posada necesita la reforma de habitaciones."}
execute store result score #propio isekai_t run function isekai:posada/propio {k:"r3A"}
execute if score #propio isekai_t matches 1 run return run function isekai:posada/cliente {k:"r3A",x:71,y:67,z:652,alto:72,puerta:650,letra:"A"}
execute unless block ~2 ~5 ~2 minecraft:iron_door run return run tellraw @s {"text":"Esta posada necesita la reforma de habitaciones."}
execute store result score #propio isekai_t run function isekai:posada/propio {k:"r3B"}
execute if score #propio isekai_t matches 1 run return run function isekai:posada/cliente {k:"r3B",x:71,y:67,z:652,alto:72,puerta:654,letra:"B"}
execute unless score @s hospedaje matches 1..3 run return run tellraw @s {"text":"Sin reserva aquí. Usa /trigger hospedaje set 1, 2 o 3 para 1, 7 o 30 días por 5, 25 o 90 de plata."}
execute unless score #r3A salida > #hoy isekai_t run return run function isekai:posada/pagar {k:"r3A",x:71,y:67,z:652,alto:72,puerta:650,letra:"A"}
execute unless score #r3B salida > #hoy isekai_t run return run function isekai:posada/pagar {k:"r3B",x:71,y:67,z:652,alto:72,puerta:654,letra:"B"}
tellraw @s {"text":"Posada completa. No se ha cobrado nada."}
