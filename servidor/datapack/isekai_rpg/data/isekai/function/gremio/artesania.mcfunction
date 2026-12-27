execute unless entity @s[tag=socio_artesania] run return run tellraw @s {"text":"Inscríbete en el gremio central con /trigger gremio set 3."}
execute unless score #dia isekai_t matches 1.. run return 0
execute if score @s of_dia3 = #dia isekai_t run return run tellraw @s {"text":"Ya cobraste este turno."}
scoreboard players add @s of_act3 0
execute unless score @s of_base3 matches 0.. run scoreboard players operation @s of_base3 = @s of_act3
scoreboard players operation #avance isekai_t = @s of_act3
scoreboard players operation #avance isekai_t -= @s of_base3
execute if score #avance isekai_t matches ..3 run return run tellraw @s ["Fabrica cuatro faroles · ",{"score":{"name":"#avance","objective":"isekai_t"}},"/4 · Vuelve aquí para cobrar 12 de plata."]
scoreboard players operation @s of_dia3 = #dia isekai_t
scoreboard players reset @s of_base3
scoreboard players add @s of_total3 1
give @s magic_coins:silver_coin 12
advancement grant @s only isekai:oficio_artesania
tellraw @s ["Artesanía · +12 de plata. Encargos completados ",{"score":{"name":"@s","objective":"of_total3"}}]
