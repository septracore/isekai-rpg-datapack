$execute if score @s isekai_h$(h) matches 1 run return 0
$scoreboard players operation #p isekai_t = @s $(o)
$scoreboard players operation #p isekai_t -= @s isekai_b$(h)
$scoreboard players operation @s isekai_p$(h) = #p isekai_t
$execute if score #p isekai_t matches $(n).. run function isekai:misiones_ok with storage isekai:m h$(h)
