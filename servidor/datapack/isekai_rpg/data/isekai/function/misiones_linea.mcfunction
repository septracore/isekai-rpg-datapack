$execute if score @s isekai_h$(h) matches 1 run return run tellraw @s {"text":" ✔ $(t)","color":"green"}
$tellraw @s ["",{"text":" • $(t): ","color":"white"},{"score":{"name":"@s","objective":"isekai_p$(h)"},"color":"aqua"},{"text":"/$(n)","color":"aqua"},{"text":"  (+$(g) plata)","color":"gray"}]
