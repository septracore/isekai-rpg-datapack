# Vuelve a su puesto despues de pelear
data modify entity @s PatrolPosX set from entity @s Pos[0]
data modify entity @s PatrolPosY set from entity @s Pos[1]
data modify entity @s PatrolPosZ set from entity @s Pos[2]
data modify entity @s Patrolling set value 1b
