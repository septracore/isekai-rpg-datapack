execute unless entity @s[type=player] run return 0
execute align xyz positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:command_block run return run function isekai:admin/cubierta
execute align xyz positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:chain_command_block run return run function isekai:admin/cubierta
execute align xyz positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:repeating_command_block run return run function isekai:admin/cubierta
execute align xyz positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:jigsaw run return run function isekai:admin/cubierta
execute align xyz positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:structure_block run return run function isekai:admin/cubierta
tellraw @s {"text":"Colócate sobre el bloque técnico."}
