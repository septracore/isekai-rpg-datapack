# Regreso a tu ciudad de origen (como en Log Horizon): /trigger hogar
scoreboard players set @s hogar 0
execute if score @s isekai_cd matches 1.. run return run title @s actionbar {"text":"Regreso a la ciudad: aún en recarga (15 min)","color":"red"}
scoreboard players set @s isekai_cd 1800
scoreboard players operation @s isekai_v = @s isekai_casa
execute if score @s isekai_v matches 0 run scoreboard players set @s isekai_v 1
tag @s remove isekai_en_camp
function isekai:viaje_ir
