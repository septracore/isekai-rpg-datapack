execute unless entity @s[tag=socio_herreria] run return run tellraw @s {"text":"Inscríbete en el gremio central con /trigger gremio set 4."}
execute unless score #dia isekai_t matches 1.. run return 0
execute if score @s of_dia4 = #dia isekai_t run return run tellraw @s {"text":"Ya cobraste este turno."}
scoreboard players add @s of_act4 0
execute unless score @s of_base4 matches 0.. run scoreboard players operation @s of_base4 = @s of_act4
scoreboard players operation #avance isekai_t = @s of_act4
scoreboard players operation #avance isekai_t -= @s of_base4
execute if score #avance isekai_t matches ..1 run return run tellraw @s ["Forja dos picos de hierro · ",{"score":{"name":"#avance","objective":"isekai_t"}},"/2 · Vuelve aquí para cobrar 12 de plata."]
scoreboard players operation @s of_dia4 = #dia isekai_t
scoreboard players reset @s of_base4
scoreboard players add @s of_total4 1
give @s magic_coins:silver_coin 12
advancement grant @s only isekai:oficio_herreria
tellraw @s ["Herrería · +12 de plata. Encargos completados ",{"score":{"name":"@s","objective":"of_total4"}}]
