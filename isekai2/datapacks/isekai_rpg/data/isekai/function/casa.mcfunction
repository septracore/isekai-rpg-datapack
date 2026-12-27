# Usa un Plano de Casa: reclama el terreno (16x16) donde esta el jugador y construye la casa
execute unless dimension minecraft:overworld run return run title @s actionbar {"text":"Las casas solo se construyen en el mundo normal","color":"red"}
execute if entity @s[tag=isekai_ahora] run return run title @s actionbar {"text":"No puedes construir dentro de una ciudad","color":"red"}
scoreboard players set @s isekai_t 0
execute store result score @s isekai_t run ftbchunks claim
execute if score @s isekai_t matches ..0 run return run title @s actionbar {"text":"Usa el plano en un terreno libre (y con terrenos disponibles)","color":"red"}
$clear @s minecraft:paper[minecraft:custom_data~{isekai:"$(tipo)"}] 1
scoreboard players set #16 isekai_t 16
execute store result score #x isekai_t run data get entity @s Pos[0]
execute store result score #y isekai_t run data get entity @s Pos[1]
execute store result score #z isekai_t run data get entity @s Pos[2]
scoreboard players operation #x isekai_t /= #16 isekai_t
scoreboard players operation #x isekai_t *= #16 isekai_t
scoreboard players operation #z isekai_t /= #16 isekai_t
scoreboard players operation #z isekai_t *= #16 isekai_t
execute store result storage isekai:casa x int 1 run scoreboard players get #x isekai_t
execute store result storage isekai:casa y int 1 run scoreboard players get #y isekai_t
execute store result storage isekai:casa z int 1 run scoreboard players get #z isekai_t
$data modify storage isekai:casa plano set value "$(plano)"
function isekai:casa_poner with storage isekai:casa
tellraw @s {"text":"¡Casa construida! El terreno ya es tuyo y está protegido.","color":"green"}
playsound minecraft:entity.player.levelup player @s
