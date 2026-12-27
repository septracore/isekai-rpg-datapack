$data modify storage isekai:b p set from storage isekai:c c$(i)
gamerule commandModificationBlockLimit 300000
function isekai:c/ciudad with storage isekai:b p
execute positioned ~ ~1 ~6 run tp @a[distance=..75,tag=!isekai_portal] ~ ~ ~
