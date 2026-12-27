execute store result score #mon isekai_t run clear @s magic_coins:silver_coin 0
$execute unless score #mon isekai_t matches $(n).. run return run tellraw @s {"text":"Faltan monedas.","color":"red"}
$clear @s magic_coins:silver_coin $(n)
$data modify storage isekai:hotel $(k) set from entity @s UUID
$execute unless score #$(k) salida > #hoy isekai_t run scoreboard players operation #$(k) salida = #hoy isekai_t
$scoreboard players add #$(k) salida $(dias)
$tellraw @s ["Cuarto $(letra) · Entrar con /trigger hospedaje set 4 · Pagado hasta el día ",{"score":{"name":"#$(k)","objective":"salida"}}]
