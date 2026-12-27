$summon guardvillagers:guard ~ ~ ~ {Tags:["isekai_c","isekai_guardia","isekai_nueva","$(t)"],PersistenceRequired:1b,DeathLootTable:"minecraft:empty",CustomName:'{"text":"Guardia","color":"aqua"}',attributes:[{id:"minecraft:generic.max_health",base:100d},{id:"minecraft:generic.follow_range",base:48d},{id:"minecraft:generic.attack_damage",base:5d}],Health:100f}
item replace entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_nueva,limit=1,sort=nearest] weapon.mainhand with iron_sword[unbreakable={}]
item replace entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_nueva,limit=1,sort=nearest] weapon.offhand with shield[unbreakable={}]
item replace entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_nueva,limit=1,sort=nearest] armor.head with iron_helmet[unbreakable={}]
item replace entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_nueva,limit=1,sort=nearest] armor.chest with iron_chestplate[unbreakable={}]
item replace entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_nueva,limit=1,sort=nearest] armor.legs with iron_leggings[unbreakable={}]
item replace entity @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_nueva,limit=1,sort=nearest] armor.feet with iron_boots[unbreakable={}]
execute as @e[type=guardvillagers:guard,tag=isekai_guardia,tag=isekai_nueva,limit=1,sort=nearest] run function isekai:c/guardia_puesto
tag @e[type=guardvillagers:guard,tag=isekai_guardia] remove isekai_nueva
