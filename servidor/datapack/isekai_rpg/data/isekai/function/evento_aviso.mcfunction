bossbar add isekai:ev {"text":"Incursión"}
$bossbar set isekai:ev name {"text":"Incursión en $(n): defiende la puerta sur","color":"red"}
bossbar set isekai:ev color red
bossbar set isekai:ev max 1200
bossbar set isekai:ev players @a
execute as @a at @s run playsound event.raid.horn player @s ~ ~ ~ 60
$tellraw @a ["",{"text":"\n¡INCURSIÓN en $(n)! ","color":"red","bold":true},{"text":"Los monstruos se reúnen fuera de la puerta sur. Hay 10 minutos. Sus alrededores ya NO son seguros. La guardia ya está peleando. Viajar ahí es gratis desde cualquier pilar.","color":"yellow"}]
