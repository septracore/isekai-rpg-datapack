$execute store result score #propio isekai_t run function isekai:posada/propio {k:"$(k)"}
$execute unless score #propio isekai_t matches 1 run return run tp @s $(x) $(y) $(z)
$execute if score @s hospedaje matches 5 run return run tp @s $(x) $(y) $(z)
execute if score @s hospedaje matches 1001.. run function isekai:posada/armario
