# /trigger forjar : mejora el arma o la armadura que llevas en la mano (hasta +10)
scoreboard players set @s forjar 0
execute unless entity @e[type=marker,tag=isekai_forja,distance=..9] run return run title @s actionbar {"text":"Ve a la Herrería y Forja de una ciudad","color":"red"}
data modify storage isekai:f k set value ""
execute if items entity @s weapon.mainhand #isekai:forja_arma run data modify storage isekai:f k set value "forja_arma"
execute if items entity @s weapon.mainhand #isekai:forja_armadura run data modify storage isekai:f k set value "forja_armadura"
execute if data storage isekai:f {k:""} run return run title @s actionbar {"text":"Pon en tu mano un arma o una pieza de armadura","color":"red"}
function isekai:forjar_nivel with storage isekai:f
execute if score #l isekai_t matches 10.. run return run title @s actionbar {"text":"Ya está al máximo: +10","color":"gold"}
execute store result score #m isekai_t run clear @s iron_ingot 0
execute if score #l isekai_t matches 5.. store result score #m isekai_t run clear @s diamond 0
execute if score #l isekai_t matches ..4 if score #m isekai_t matches ..3 run return run tellraw @s {"text":"Te faltan 4 lingotes de hierro.","color":"red"}
execute if score #l isekai_t matches 5.. if score #m isekai_t matches ..1 run return run tellraw @s {"text":"Desde +5 hacen falta 2 diamantes.","color":"red"}
execute store result score #ok isekai_t run function isekai:pagar with storage isekai:f
execute if score #ok isekai_t matches 0 run return run tellraw @s ["",{"text":"No te alcanza. Esta mejora cuesta (plata): ","color":"red"},{"nbt":"n","storage":"isekai:f","color":"gold"}]
execute if score #l isekai_t matches ..4 run clear @s iron_ingot 4
execute if score #l isekai_t matches 5.. run clear @s diamond 2
execute store result score #d isekai_t run random value 1..100
scoreboard players operation #d isekai_t += #l7 isekai_t
execute if score #l isekai_t matches 3.. if score #d isekai_t matches 101.. run playsound entity.item.break player @s
execute if score #l isekai_t matches 3.. if score #d isekai_t matches 101.. run return run title @s actionbar {"text":"La forja falló. El objeto no se dañó.","color":"red"}
function isekai:forjar_ok with storage isekai:f
