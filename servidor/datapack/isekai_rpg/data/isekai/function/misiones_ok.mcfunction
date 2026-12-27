$scoreboard players set @s isekai_h$(h) 1
scoreboard players add @s isekai_hechas 1
execute if entity @s[tag=socio_aventura] run scoreboard players add @s meritos 1
$give @s magic_coins:silver_coin $(g)
experience add @s 40 points
playsound entity.player.levelup player @s
$tellraw @s {"text":"Misión diaria completada: $(t). +$(g) de plata","color":"green"}
execute if score @s isekai_hechas matches 3 run give @s magic_coins:gold_coin 1
execute if score @s isekai_hechas matches 3 run advancement grant @s only isekai:diaria
execute if score @s isekai_hechas matches 3 run tellraw @s {"text":"¡Las 3 misiones del día! Premio extra: +1 de oro","color":"gold"}
