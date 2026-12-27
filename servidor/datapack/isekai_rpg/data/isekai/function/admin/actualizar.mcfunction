execute unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return 0
execute at @e[type=marker,tag=isekai_plaza,distance=..5,limit=1,sort=nearest] run function isekai:admin/comercio
