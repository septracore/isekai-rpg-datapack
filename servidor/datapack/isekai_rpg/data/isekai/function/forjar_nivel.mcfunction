scoreboard players set #l isekai_t 0
$execute store result score #l isekai_t run data get entity @s SelectedItem.components."minecraft:enchantments".levels."isekai:$(k)"
scoreboard players set #7 isekai_t 7
scoreboard players operation #l7 isekai_t = #l isekai_t
scoreboard players operation #l7 isekai_t *= #7 isekai_t
scoreboard players add #l isekai_t 1
execute store result storage isekai:f n int 8 run scoreboard players get #l isekai_t
scoreboard players remove #l isekai_t 1
