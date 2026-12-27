execute if score @s saldo matches 2147483638.. run return 0
execute store result score #mon isekai_t run clear @s magic_coins:silver_coin 0
execute if score #mon isekai_t matches ..9 run return run tellraw @s {"text":"Necesitas 10 de plata."}
clear @s magic_coins:silver_coin 10
scoreboard players add @s saldo 10
tellraw @s ["Saldo ",{"score":{"name":"@s","objective":"saldo"}}]
