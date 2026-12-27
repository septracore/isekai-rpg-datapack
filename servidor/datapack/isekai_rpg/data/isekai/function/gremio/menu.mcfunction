tellraw @s {"text":"Gremio · /trigger gremio set 2 para registrarte. Oficios adicionales: 3 artesanía, 4 herrería, 5 cocina, 6 magia."}
execute if score @s gremio matches 2 run tag @s add socio_aventura
execute if entity @s[tag=socio_aventura] run tellraw @s {"text":"Miembro de aventura","color":"green"}
execute if score @s gremio matches 3 run tag @s add socio_artesania
execute if entity @s[tag=socio_artesania] run tellraw @s {"text":"Miembro de artesania","color":"green"}
execute if score @s gremio matches 4 run tag @s add socio_herreria
execute if entity @s[tag=socio_herreria] run tellraw @s {"text":"Miembro de herreria","color":"green"}
execute if score @s gremio matches 5 run tag @s add socio_cocina
execute if entity @s[tag=socio_cocina] run tellraw @s {"text":"Miembro de cocina","color":"green"}
execute if score @s gremio matches 6 run tag @s add socio_magia
execute if entity @s[tag=socio_magia] run tellraw @s {"text":"Miembro de magia","color":"green"}
function isekai:gremio/oficios
function isekai:gremio/logros
execute unless entity @s[tag=socio_aventura] run return 0
scoreboard players add @s meritos 0
tellraw @s ["Méritos ",{"score":{"name":"@s","objective":"meritos"}}]
execute if score #ev isekai_t matches 1 run function isekai:gremio/emergencia with storage isekai:e p
function isekai:misiones_lista
execute if score @s meritos matches 0..4 run tellraw @s {"text":"Rango de aventura · Novato","color":"gold"}
execute if score @s meritos matches 5..14 run tellraw @s {"text":"Rango de aventura · Bronce","color":"gold"}
execute if score @s meritos matches 15..34 run tellraw @s {"text":"Rango de aventura · Plata","color":"gold"}
execute if score @s meritos matches 35..69 run tellraw @s {"text":"Rango de aventura · Oro","color":"gold"}
execute if score @s meritos matches 70.. run tellraw @s {"text":"Rango de aventura · Héroe","color":"gold"}
tellraw @s {"text": "[Crear]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party create "}}
tellraw @s {"text": "[Invitar]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party invite "}}
tellraw @s {"text": "[Unirse]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party join "}}
tellraw @s {"text": "[Expulsar]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party kick "}}
tellraw @s {"text": "[Salir]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party leave "}}
tellraw @s {"text": "[Aliar]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party allies add "}}
tellraw @s {"text": "[Quitar alianza]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party allies remove "}}
tellraw @s {"text": "[Aliados]", "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/ftbteams party allies list "}}
