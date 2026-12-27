# Allana el terreno: escalones suaves hacia afuera
scoreboard players set #y isekai_t 45
function isekai:c/suelo_alto
scoreboard players set #y isekai_t -10
function isekai:c/suelo_bajo
$fill ~-$(r) ~-3 ~-$(r) ~$(r) ~-1 ~$(r) dirt
$fill ~-$(r) ~ ~-$(r) ~$(r) ~ ~$(r) $(gr)
