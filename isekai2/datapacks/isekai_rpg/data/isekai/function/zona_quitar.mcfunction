# Uso (solo OP): /function isekai:zona_quitar  -> quita la zona segura mas cercana (la plaza no se puede quitar)
execute unless entity @e[type=minecraft:marker,tag=isekai_zona,tag=!isekai_plaza,distance=..48] run tellraw @s {"text":"No hay ninguna zona segura tuya aqui cerca.","color":"red"}
execute if entity @e[type=minecraft:marker,tag=isekai_zona,tag=!isekai_plaza,distance=..48] run tellraw @s {"text":"Zona segura quitada.","color":"yellow"}
kill @e[type=minecraft:marker,tag=isekai_zona,tag=!isekai_plaza,distance=..48,sort=nearest,limit=1]
