execute store result score #ok isekai_t run clear @s magic_coins:silver_coin 0
$execute unless score #ok isekai_t matches $(n).. run return run tellraw @s {"text":"Faltan monedas.","color":"red"}
$clear @s magic_coins:silver_coin $(n)
scoreboard players operation @s salida = #hoy isekai_t
$scoreboard players add @s salida $(dias)
tellraw @s ["Estancia pagada hasta el amanecer del día ",{"score":{"name":"@s","objective":"salida"}}]
