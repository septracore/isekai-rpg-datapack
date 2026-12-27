$tag @a[distance=..$(S)] add isekai_ahora
$effect give @a[distance=..$(S)] minecraft:resistance 3 4 true
# Quita criaturas peligrosas. Respeta animales, mercaderes, mascotas con dueno y criaturas con nombre
$execute as @e[type=!#isekai:pacificos,tag=!isekai_npc,tag=!isekai_ev,distance=..$(S)] if data entity @s PersistenceRequired unless data entity @s Owner unless data entity @s CustomName run function isekai:borrar
