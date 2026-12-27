execute positioned ~19 ~5 ~12 positioned ~-5 ~ ~-5 if entity @s[dx=10,dy=4,dz=10] run function isekai:posada/cuarto
execute if score @s hospedaje matches 1..3 positioned ~19 ~ ~12 if entity @s[distance=..7] run function isekai:posada/pagar
execute if score @s banco matches 1.. positioned ~-19 ~ ~-12 if entity @s[distance=..7] run function isekai:banco/menu
execute if score @s gremio matches 13..16 run function isekai:gremio/sedes
execute if score @s gremio matches 1..6 positioned ~-19 ~ ~12 if entity @s[distance=..7] run function isekai:gremio/menu
