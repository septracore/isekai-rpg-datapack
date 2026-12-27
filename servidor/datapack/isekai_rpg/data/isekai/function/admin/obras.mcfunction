execute if entity @a run return run say ISEKAI: hay jugadores conectados. Obras canceladas.
execute if score #ev isekai_t matches 1 run return run say ISEKAI: hay una incursion activa. Obras canceladas.
scoreboard players set #obra isekai_t 1
function isekai:admin/obras_carga
