scoreboard players add @s saldo 0
execute unless score @s espacios matches 1.. run scoreboard players set @s espacios 540
execute if score @s banco matches 1 run tellraw @s ["Banco · Plata ",{"score":{"name":"@s","objective":"saldo"}}," · Espacios ",{"score":{"name":"@s","objective":"espacios"}}," · /trigger banco set 2 deposita 10, 3 retira 10, 4 compra 540 espacios por 5 oro. Guardar 1001, retirar 10001, consultar 20001 para el espacio 1."]
execute if score @s banco matches 2 run function isekai:banco/deposito
execute if score @s banco matches 3 run function isekai:banco/retiro
execute if score @s banco matches 4 run function isekai:banco/ampliar
execute if score @s banco matches 1001.. run function isekai:banco/espacio
