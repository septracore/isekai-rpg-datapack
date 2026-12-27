execute if score @s espacios matches 5400.. run return run tellraw @s {"text":"Bóveda completa."}
execute store result score #mon isekai_t run clear @s magic_coins:gold_coin 0
execute if score #mon isekai_t matches ..4 run return run tellraw @s {"text":"Necesitas 5 de oro."}
clear @s magic_coins:gold_coin 5
scoreboard players add @s espacios 540
tellraw @s ["Espacios ",{"score":{"name":"@s","objective":"espacios"}}]
