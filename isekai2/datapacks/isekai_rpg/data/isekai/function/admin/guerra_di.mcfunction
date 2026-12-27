execute store result storage isekai:a g.a int 1 run scoreboard players get #a isekai_t
execute store result storage isekai:a g.b int 1 run scoreboard players get #b isekai_t
execute store result storage isekai:a g.c int 1 run scoreboard players get #c isekai_t
execute store result storage isekai:a g.d int 1 run scoreboard players get #d isekai_t
$data modify storage isekai:a g.t set value "$(t)"
function isekai:admin/guerra_di2 with storage isekai:a g
