execute unless entity @s[tag=socio_magia] run return run tellraw @s {"text":"Inscríbete en el gremio central con /trigger gremio set 6."}
execute unless score #dia isekai_t matches 1.. run return 0
execute if score @s of_dia6 = #dia isekai_t run return run tellraw @s {"text":"Ya cobraste este turno."}
scoreboard players add @s of_act6 0
execute unless score @s of_base6 matches 0.. run scoreboard players operation @s of_base6 = @s of_act6
scoreboard players operation #avance isekai_t = @s of_act6
scoreboard players operation #avance isekai_t -= @s of_base6
execute if score #avance isekai_t matches ..0 run return run tellraw @s ["Encanta un objeto en la mesa · ",{"score":{"name":"#avance","objective":"isekai_t"}},"/1 · Vuelve aquí para cobrar 12 de plata."]
scoreboard players operation @s of_dia6 = #dia isekai_t
scoreboard players reset @s of_base6
scoreboard players add @s of_total6 1
give @s magic_coins:silver_coin 12
advancement grant @s only isekai:oficio_magia
tellraw @s ["Magia · +12 de plata. Encargos completados ",{"score":{"name":"@s","objective":"of_total6"}}]
