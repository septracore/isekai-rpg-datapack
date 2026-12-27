# Cobra n de plata (usa oro y da cambio si hace falta). Devuelve 1 si pago
execute store result score #s isekai_t run clear @s magic_coins:silver_coin 0
execute store result score #o isekai_t run clear @s magic_coins:gold_coin 0
$scoreboard players set #n isekai_t $(n)
$execute if score #s isekai_t >= #n isekai_t run clear @s magic_coins:silver_coin $(n)
execute if score #s isekai_t >= #n isekai_t run return 1
scoreboard players set #g isekai_t 0
execute store result score #g isekai_t run function isekai:pagar_oro
return run scoreboard players get #g isekai_t
