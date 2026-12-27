# Zona de cada ciudad. S = radio seguro. Dentro de la muralla (k) no se construye nunca.
$execute in overworld positioned $(x) $(y) $(z) unless entity @a[distance=..400] run return 0
$execute in overworld positioned $(x) -64 $(z) positioned ~-$(k) ~ ~-$(k) run tag @a[dx=$(K2),dy=400,dz=$(K2)] add isekai_ciu
$execute if score #ev isekai_t matches 1 if score #ev_c isekai_t matches $(i) in overworld positioned $(x) $(y) $(z) run return run tag @a[distance=..$(S)] add isekai_asedio
$execute in overworld positioned $(x) $(y) $(z) run function isekai:zona_efecto {S:$(S)}
