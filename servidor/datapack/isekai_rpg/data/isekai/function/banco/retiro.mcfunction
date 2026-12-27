execute if data entity @s SelectedItem run return run tellraw @s {"text":"Deja la mano libre."}
execute if score @s saldo matches ..9 run return run tellraw @s {"text":"Saldo insuficiente."}
execute store success score #ok isekai_t run item replace entity @s weapon.mainhand with magic_coins:silver_coin 10
execute if score #ok isekai_t matches 1 run scoreboard players remove @s saldo 10
tellraw @s ["Saldo ",{"score":{"name":"@s","objective":"saldo"}}]
