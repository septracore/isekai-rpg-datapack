# /trigger raza set N : ciudad de origen, una sola vez
scoreboard players operation #r isekai_t = @s raza
scoreboard players set @s raza 0
execute if entity @s[tag=isekai_raza] run return run title @s actionbar {"text":"Ya elegiste tu ciudad de origen","color":"red"}
execute unless score #r isekai_t matches 1..8 run return run function isekai:raza_menu
tag @s add isekai_raza
scoreboard players operation @s isekai_casa = #r isekai_t
scoreboard players operation @s isekai_v = #r isekai_t
tellraw @s {"text":"Tu ciudad de origen quedó guardada.","color":"green"}
function isekai:viaje_ir
