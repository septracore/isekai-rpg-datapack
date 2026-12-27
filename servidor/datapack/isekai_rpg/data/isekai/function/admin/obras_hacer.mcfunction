execute if entity @a run return run say ISEKAI: entro un jugador. Obras detenidas.
execute if score #obra isekai_t matches 1 in overworld positioned 75 68 -195 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 1 in overworld run setblock 96 74 -185 air
execute if score #obra isekai_t matches 1 in overworld positioned 75 68 -195 run function isekai:admin/obra1
execute if score #obra isekai_t matches 1 in overworld unless block 96 74 -185 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 2 in overworld positioned 1141 74 650 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 2 in overworld run setblock 1162 80 660 air
execute if score #obra isekai_t matches 2 in overworld positioned 1141 74 650 run function isekai:admin/obra2
execute if score #obra isekai_t matches 2 in overworld unless block 1162 80 660 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 3 in overworld positioned 52 66 640 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 3 in overworld run setblock 73 72 650 air
execute if score #obra isekai_t matches 3 in overworld positioned 52 66 640 run function isekai:admin/obra3
execute if score #obra isekai_t matches 3 in overworld unless block 73 72 650 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 4 in overworld positioned 1660 66 -1200 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 4 in overworld run setblock 1681 72 -1190 air
execute if score #obra isekai_t matches 4 in overworld positioned 1660 66 -1200 run function isekai:admin/obra4
execute if score #obra isekai_t matches 4 in overworld unless block 1681 72 -1190 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 5 in overworld positioned 1072 69 -130 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 5 in overworld run setblock 1093 75 -120 air
execute if score #obra isekai_t matches 5 in overworld positioned 1072 69 -130 run function isekai:admin/obra5
execute if score #obra isekai_t matches 5 in overworld unless block 1093 75 -120 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 6 in overworld positioned 1893 63 -1762 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 6 in overworld run setblock 1914 69 -1752 air
execute if score #obra isekai_t matches 6 in overworld positioned 1893 63 -1762 run function isekai:admin/obra6
execute if score #obra isekai_t matches 6 in overworld unless block 1914 69 -1752 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 7 in overworld positioned -1394 66 298 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 7 in overworld run setblock -1373 72 308 air
execute if score #obra isekai_t matches 7 in overworld positioned -1394 66 298 run function isekai:admin/obra7
execute if score #obra isekai_t matches 7 in overworld unless block -1373 72 308 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 8 in overworld positioned -3115 63 -2042 unless entity @e[type=marker,tag=isekai_plaza,distance=..5] run return run schedule function isekai:admin/obras_hacer 60t replace
execute if score #obra isekai_t matches 8 in overworld run setblock -3094 69 -2032 air
execute if score #obra isekai_t matches 8 in overworld positioned -3115 63 -2042 run function isekai:admin/obra8
execute if score #obra isekai_t matches 8 in overworld unless block -3094 69 -2032 iron_door run return run schedule function isekai:admin/obras_hacer 60t replace
schedule function isekai:admin/obras_revisa 40t replace
