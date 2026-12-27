# Se ejecuta en cada marcador de zona segura (radio 48)
tag @a[distance=..48] add isekai_ahora
effect give @a[distance=..48] minecraft:resistance 3 4 true
# Quita criaturas peligrosas. Respeta animales, mercaderes, mascotas con dueno y criaturas con nombre
execute as @e[type=!#isekai:pacificos,tag=!isekai_npc,distance=..56] if data entity @s PersistenceRequired unless data entity @s Owner unless data entity @s CustomName run tp @s ~ -400 ~
