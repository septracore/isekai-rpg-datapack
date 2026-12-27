execute if score @s hospedaje matches 1..13 run function isekai:posada/recepcion
execute if score @s banco matches 1.. positioned ~-19 ~ ~-12 if entity @s[distance=..7] run function isekai:banco/menu
execute if score @s gremio matches 13..16 run function isekai:gremio/sedes
execute if score @s gremio matches 1..6 positioned ~-19 ~ ~12 if entity @s[distance=..7] run function isekai:gremio/menu
