$summon item ~ ~ ~ {Tags:["isekai_pi"],Item:{id:"magistuarmory:$(a)",count:1}}
$execute if entity @e[type=item,tag=isekai_pi] run say ARMA $(a)
kill @e[tag=isekai_pi]
