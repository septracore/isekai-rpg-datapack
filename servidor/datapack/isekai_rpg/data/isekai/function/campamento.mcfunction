# Crea un campamento seguro en la entrada de la mazmorra
summon minecraft:marker ~ ~ ~ {Tags:["isekai_campamento"]}
summon minecraft:text_display ~ ~2.8 ~ {Tags:["isekai_campamento_txt"],billboard:"center",alignment:"center",text:'{"text":"Campamento seguro - Zona de descanso","color":"gold","bold":true}'}
tellraw @a[distance=..64] {"text":"Mazmorra descubierta. Campamento seguro creado en la entrada.","color":"gold"}
