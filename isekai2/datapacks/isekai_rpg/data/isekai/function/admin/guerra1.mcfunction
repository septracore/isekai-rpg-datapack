execute in overworld positioned 75 68 -195 run function isekai:c/guardias with storage isekai:c c1
execute store result score #a isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_fijo]
execute store result score #b isekai_t if entity @e[type=guardvillagers:guard,tag=isekai_fijo,nbt={Patrolling:1b}]
execute store result score #c isekai_t if items entity @e[type=guardvillagers:guard,tag=isekai_fijo] armor.chest iron_chestplate
execute store result score #d isekai_t if entity @e[type=iron_golem,tag=isekai_c]
function isekai:admin/guerra_di {t:"guardias"}
schedule function isekai:admin/guerra2 20t replace
