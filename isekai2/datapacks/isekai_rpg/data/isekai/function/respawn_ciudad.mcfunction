# El jugador revive en la plaza de la ciudad donde esta
execute at @e[type=marker,tag=isekai_plaza,distance=..60,limit=1,sort=nearest] run spawnpoint @s ~ ~ ~6
tag @s remove isekai_en_camp
tag @s remove isekai_junto
