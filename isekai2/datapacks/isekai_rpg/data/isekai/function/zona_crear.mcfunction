# Uso (solo OP): /function isekai:zona_crear  -> zona segura de 48 bloques donde estas parado
summon minecraft:marker ~ ~ ~ {Tags:["isekai_zona"]}
tellraw @s {"text":"Zona segura creada aqui (48 bloques alrededor).","color":"green"}
