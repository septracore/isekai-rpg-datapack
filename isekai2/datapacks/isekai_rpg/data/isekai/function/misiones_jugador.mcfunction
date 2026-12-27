# Revisa el avance de cada jugador
execute unless score @s isekai_dia = #dia isekai_t run function isekai:misiones_nuevas
function isekai:misiones_ver with storage isekai:m h1
function isekai:misiones_ver with storage isekai:m h2
function isekai:misiones_ver with storage isekai:m h3
execute if score @s misiones matches 1.. run function isekai:misiones_lista
