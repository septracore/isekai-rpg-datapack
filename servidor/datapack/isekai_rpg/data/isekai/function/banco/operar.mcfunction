execute if score #operacion isekai_t matches 1001..9999 run return run function isekai:banco/guardar with storage isekai:tmp llave
$execute unless data storage isekai:bovedas $(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s) run return run tellraw @s {"text":"Espacio vacío."}
$execute if score #operacion isekai_t matches 20001.. run return run tellraw @s ["Contenido ",{"nbt":"$(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s).id","storage":"isekai:bovedas"}," × ",{"nbt":"$(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s).count","storage":"isekai:bovedas"}]
execute if data entity @s SelectedItem run return run tellraw @s {"text":"Deja la mano libre."}
execute if entity @e[tag=isekai_aux,type=armor_stand,distance=..1] run return 0
summon armor_stand ~ ~ ~ {Tags:["isekai_aux"],Invisible:1b,Marker:1b,NoGravity:1b}
$execute store success score #copia isekai_t run data modify entity @e[type=armor_stand,tag=isekai_aux,distance=..1,limit=1] HandItems[0] set from storage isekai:bovedas $(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s)
scoreboard players set #ok isekai_t 0
execute if score #copia isekai_t matches 1 store success score #ok isekai_t run item replace entity @s weapon.mainhand from entity @e[type=armor_stand,tag=isekai_aux,distance=..1,limit=1] weapon.mainhand
item replace entity @e[type=armor_stand,tag=isekai_aux,distance=..1,limit=1] weapon.mainhand with air
kill @e[type=armor_stand,tag=isekai_aux,distance=..1,limit=1]
$execute if score #ok isekai_t matches 1 run data remove storage isekai:bovedas $(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s)
