# Se ejecuta como cada jugador, 2 veces por segundo
execute at @e[type=marker,tag=isekai_plaza,distance=..35,limit=1,sort=nearest] run function isekai:servicios
scoreboard players set @s banco 0
scoreboard players set @s hospedaje 0
scoreboard players set @s gremio 0
scoreboard players enable @s banco
scoreboard players enable @s hospedaje
scoreboard players enable @s gremio
scoreboard players enable @s hogar
scoreboard players enable @s viaje
scoreboard players enable @s raza
scoreboard players enable @s forjar
scoreboard players enable @s misiones
scoreboard players add @s isekai_cd 0
scoreboard players add @s isekai_casa 0
execute if score @s isekai_cd matches 1.. run scoreboard players remove @s isekai_cd 1
execute if score @s hogar matches 1.. run function isekai:hogar
execute if score @s viaje matches 1.. run function isekai:viaje
execute if score @s raza matches 1.. run function isekai:raza
execute if score @s forjar matches 1.. run function isekai:forjar
execute if score #dia isekai_t matches 1.. run function isekai:misiones_jugador

# Pilar, forja y gremio: menu al acercarse
execute if entity @s[tag=!isekai_cerca] if entity @e[type=marker,tag=isekai_pilar,distance=..5] run function isekai:cerca_pilar
execute if entity @s[tag=!isekai_cerca] if entity @e[type=marker,tag=isekai_forja,distance=..5] run function isekai:cerca_forja
execute if entity @s[tag=!isekai_cerca] if entity @e[type=marker,tag=isekai_gremio,distance=..5] run function isekai:cerca_gremio
execute unless entity @e[type=marker,tag=isekai_pilar,distance=..9] unless entity @e[type=marker,tag=isekai_forja,distance=..9] unless entity @e[type=marker,tag=isekai_gremio,distance=..9] run tag @s remove isekai_cerca

# Mazmorras: campamento seguro donde entra el primer jugador
execute if predicate {condition:"minecraft:location_check",predicate:{structures:"#isekai:mazmorras"}} if predicate {condition:"minecraft:entity_properties",entity:"this",predicate:{flags:{is_on_ground:true}}} unless entity @e[type=minecraft:marker,tag=isekai_campamento,distance=..80] run function isekai:campamento
execute if entity @s[tag=!isekai_junto] if entity @e[type=minecraft:marker,tag=isekai_campamento,distance=..10] run function isekai:campamento_llegar
execute unless entity @e[type=minecraft:marker,tag=isekai_campamento,distance=..14] run tag @s remove isekai_junto

# Al volver a una ciudad, vincula su iglesia
execute if score @s dormir matches 1.. run tag @s remove iglesia_local
scoreboard players reset @s dormir
execute unless entity @e[type=marker,tag=isekai_plaza,distance=..72] run tag @s remove iglesia_local
execute if entity @s[tag=!iglesia_local] if entity @e[type=marker,tag=isekai_plaza,distance=..60] run function isekai:respawn_ciudad
execute if entity @s[tag=isekai_en_camp] if entity @e[type=marker,tag=isekai_plaza,distance=..48] run function isekai:respawn_ciudad

# Titulos de tierras y planos de casas: papel en la mano + agacharse
execute if predicate {condition:"minecraft:entity_properties",entity:"this",predicate:{flags:{is_sneaking:true}}} if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{isekai:"terreno"}] run function isekai:terreno
execute if predicate {condition:"minecraft:entity_properties",entity:"this",predicate:{flags:{is_sneaking:true}}} if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{isekai:"casa"}] run function isekai:casa {tipo:"casa",plano:"plains_small_house_1"}
execute if predicate {condition:"minecraft:entity_properties",entity:"this",predicate:{flags:{is_sneaking:true}}} if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{isekai:"casa_grande"}] run function isekai:casa {tipo:"casa_grande",plano:"plains_medium_house_1"}
