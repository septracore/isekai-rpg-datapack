execute store result score #a isekai_t run data get storage isekai:b p.r
scoreboard players operation #k isekai_t = #y isekai_t
execute if score #k isekai_t matches 11.. run scoreboard players set #k isekai_t 10
scoreboard players operation #a isekai_t += #k isekai_t
data modify storage isekai:b k set value {a:0,y:0,q:"air"}
execute store result storage isekai:b k.a int 1 run scoreboard players get #a isekai_t
execute store result storage isekai:b k.y int 1 run scoreboard players get #y isekai_t
function isekai:c/capa with storage isekai:b k
scoreboard players remove #y isekai_t 1
execute if score #y isekai_t matches 1.. run function isekai:c/suelo_alto
