# Canjea 1 Titulo de Terreno: +1 terreno (16x16) para reclamar en el mapa
scoreboard players set @s isekai_t 0
execute store success score @s isekai_t run ftbchunks admin extra_claim_chunks @s add 1
execute if score @s isekai_t matches 0 run return run title @s actionbar {"text":"No se pudo canjear el título","color":"red"}
clear @s minecraft:paper[minecraft:custom_data~{isekai:"terreno"}] 1
tellraw @s {"text":"Compraste 1 terreno. Abre el mapa (tecla M) y reclama el lugar que quieras.","color":"green"}
playsound minecraft:entity.player.levelup player @s
