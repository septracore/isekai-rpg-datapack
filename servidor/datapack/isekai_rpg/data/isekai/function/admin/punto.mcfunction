summon marker ~ ~ ~ {Tags:["isekai_alt"]}
execute store result score #h isekai_t run data get entity @e[tag=isekai_alt,limit=1] Pos[1]
kill @e[tag=isekai_alt]
scoreboard players operation #sum isekai_t += #h isekai_t
scoreboard players operation #min isekai_t < #h isekai_t
scoreboard players operation #max isekai_t > #h isekai_t
execute if block ~ ~-1 ~ water run scoreboard players add #agua isekai_t 1
