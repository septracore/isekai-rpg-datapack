$item modify entity @s weapon.mainhand {function:"minecraft:set_enchantments",enchantments:{"isekai:$(k)":1},add:true}
playsound block.anvil.use player @s
particle flame ~ ~1 ~ .4 .4 .4 .05 30
title @s actionbar {"text":"¡Forja lograda! Tu equipo es más fuerte","color":"gold"}
advancement grant @s only isekai:forja
