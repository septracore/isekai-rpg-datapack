$execute in overworld run tp @s $(x) 260 $(z)
effect give @s blindness 15 0 true
effect give @s slow_falling 60 0 true
effect give @s resistance 15 4 true
title @s actionbar {"text":"Preparando la ciudad...","color":"aqua"}
schedule function isekai:viaje_fin 20t replace
