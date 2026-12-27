$execute if score @s hospedaje matches 4 run return run tp @s $(x) $(alto) $(puerta)
$execute if score @s hospedaje matches 11..13 run return run function isekai:posada/pagar {k:"$(k)",letra:"$(letra)"}
$tellraw @s ["Cuarto $(letra) · Pagado hasta el amanecer del día ",{"score":{"name":"#$(k)","objective":"salida"}},". Entrar: /trigger hospedaje set 4 · Renovar: 11, 12 o 13."]
