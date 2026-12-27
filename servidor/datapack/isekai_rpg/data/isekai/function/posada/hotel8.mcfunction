execute store result score #hoy isekai_t run time query day
execute unless block ~2 ~5 ~-2 minecraft:iron_door run return run tellraw @s {"text":"Esta posada necesita la reforma de habitaciones."}
execute store result score #propio isekai_t run function isekai:posada/propio {k:"r8A"}
execute if score #propio isekai_t matches 1 run return run function isekai:posada/cliente {k:"r8A",x:-3096,y:64,z:-2030,alto:69,puerta:-2032,letra:"A"}
execute unless block ~2 ~5 ~2 minecraft:iron_door run return run tellraw @s {"text":"Esta posada necesita la reforma de habitaciones."}
execute store result score #propio isekai_t run function isekai:posada/propio {k:"r8B"}
execute if score #propio isekai_t matches 1 run return run function isekai:posada/cliente {k:"r8B",x:-3096,y:64,z:-2030,alto:69,puerta:-2028,letra:"B"}
execute unless score @s hospedaje matches 1..3 run return run tellraw @s {"text":"Sin reserva aquí. Usa /trigger hospedaje set 1, 2 o 3 para 1, 7 o 30 días por 5, 25 o 90 de plata."}
execute unless score #r8A salida > #hoy isekai_t run return run function isekai:posada/pagar {k:"r8A",x:-3096,y:64,z:-2030,alto:69,puerta:-2032,letra:"A"}
execute unless score #r8B salida > #hoy isekai_t run return run function isekai:posada/pagar {k:"r8B",x:-3096,y:64,z:-2030,alto:69,puerta:-2028,letra:"B"}
tellraw @s {"text":"Posada completa. No se ha cobrado nada."}
