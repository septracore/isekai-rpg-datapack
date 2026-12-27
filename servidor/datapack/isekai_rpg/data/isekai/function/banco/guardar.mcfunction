$execute if data storage isekai:bovedas $(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s) run return run tellraw @s {"text":"Espacio ocupado."}
execute unless data entity @s SelectedItem run return run tellraw @s {"text":"Sostén el objeto."}
$execute store success score #ok isekai_t run data modify storage isekai:bovedas $(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s) set from entity @s SelectedItem
execute unless score #ok isekai_t matches 1 run return 0
execute store success score #ok isekai_t run item replace entity @s weapon.mainhand with air
$execute if score #ok isekai_t matches 0 run data remove storage isekai:bovedas $(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s)
$execute if score #ok isekai_t matches 1 run tellraw @s {"text":"Guardado en $(s).","color":"green"}
