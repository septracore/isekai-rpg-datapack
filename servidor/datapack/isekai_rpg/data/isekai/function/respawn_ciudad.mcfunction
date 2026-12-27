# El jugador revive en la iglesia de la ciudad donde esta
execute at @e[type=marker,tag=isekai_plaza,distance=..60,limit=1,sort=nearest] run spawnpoint @s ~34 ~ ~-18
function isekai:iglesia_recordar
tag @s add iglesia_local
tag @s remove isekai_en_camp
tag @s remove isekai_junto
