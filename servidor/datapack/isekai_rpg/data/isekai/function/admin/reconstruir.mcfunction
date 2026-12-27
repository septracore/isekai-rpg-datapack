execute unless entity @s[type=player] run return 0
execute unless dimension minecraft:overworld run return 0
execute if score #ev isekai_t matches 1 run return run tellraw @s {"text":"Hay una incursión activa."}
execute store result score #presentes isekai_t if entity @a[distance=..160]
execute if score #presentes isekai_t matches 2.. run return run tellraw @s {"text":"Hay otros jugadores cerca."}
execute positioned 75 68 -195 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra1
execute positioned 1141 74 650 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra2
execute positioned 52 66 640 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra3
execute positioned 1660 66 -1200 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra4
execute positioned 1072 69 -130 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra5
execute positioned 1893 63 -1762 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra6
execute positioned -1394 66 298 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra7
execute positioned -3115 63 -2042 if entity @s[distance=..7] if block ~ ~ ~ lodestone run return run function isekai:admin/obra8
tellraw @s {"text":"Acércate al pilar de la ciudad."}
