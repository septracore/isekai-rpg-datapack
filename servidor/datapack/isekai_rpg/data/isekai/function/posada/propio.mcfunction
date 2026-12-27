execute store result score #hoy isekai_t run time query day
$execute unless score #$(k) salida > #hoy isekai_t run return 0
$execute unless data storage isekai:hotel $(k) run return 0
data modify storage isekai:tmp ocupante set from entity @s UUID
$execute store success score #otro isekai_t run data modify storage isekai:tmp ocupante set from storage isekai:hotel $(k)
execute if score #otro isekai_t matches 1 run return 0
return 1
