execute unless entity @s[tag=socio_cocina] run return run tellraw @s {"text":"Inscríbete en el gremio central con /trigger gremio set 5."}
execute unless score #dia isekai_t matches 1.. run return 0
execute if score @s of_dia5 = #dia isekai_t run return run tellraw @s {"text":"Ya cobraste este turno."}
scoreboard players add @s of_act5 0
execute unless score @s of_base5 matches 0.. run scoreboard players operation @s of_base5 = @s of_act5
scoreboard players operation #avance isekai_t = @s of_act5
scoreboard players operation #avance isekai_t -= @s of_base5
execute if score #avance isekai_t matches ..7 run return run tellraw @s ["Prepara ocho panes · ",{"score":{"name":"#avance","objective":"isekai_t"}},"/8 · Vuelve aquí para cobrar 12 de plata."]
scoreboard players operation @s of_dia5 = #dia isekai_t
scoreboard players reset @s of_base5
scoreboard players add @s of_total5 1
give @s magic_coins:silver_coin 12
advancement grant @s only isekai:oficio_cocina
tellraw @s ["Cocina · +12 de plata. Encargos completados ",{"score":{"name":"@s","objective":"of_total5"}}]
