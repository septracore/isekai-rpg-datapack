$summon villager ~ ~ ~ {Tags:["isekai_c","isekai_npc","isekai_protegido","isekai_nuevo"],Invulnerable:1b,NoAI:1b,Silent:1b,PersistenceRequired:1b,CustomNameVisible:1b,CustomName:'{"text":"$(n)","color":"$(col)","bold":true}',VillagerData:{profession:"$(pr)",level:5,type:"$(vv)"},Xp:250}
$data modify entity @e[tag=isekai_nuevo,limit=1,sort=nearest] Offers.Recipes set from storage isekai:n $(k)
tag @e[tag=isekai_nuevo] remove isekai_nuevo
