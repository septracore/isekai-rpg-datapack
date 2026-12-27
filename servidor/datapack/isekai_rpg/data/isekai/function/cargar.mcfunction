# Al encender el servidor
scoreboard objectives add isekai_t dummy
scoreboard objectives add isekai_cd dummy
scoreboard objectives add isekai_v dummy
scoreboard objectives add isekai_casa dummy
scoreboard objectives add isekai_dia dummy
scoreboard objectives add isekai_hechas dummy
scoreboard objectives add banco trigger
scoreboard objectives add hospedaje trigger
scoreboard objectives add gremio trigger
scoreboard objectives add saldo dummy
scoreboard objectives add espacios dummy
scoreboard objectives add salida dummy
scoreboard objectives add meritos dummy
scoreboard objectives add ir_iglesia dummy
scoreboard objectives add dormir minecraft.custom:minecraft.sleep_in_bed
scoreboard objectives add hogar trigger
scoreboard objectives add viaje trigger
scoreboard objectives add raza trigger
scoreboard objectives add forjar trigger
scoreboard objectives add misiones trigger
scoreboard objectives add isekai_b1 dummy
scoreboard objectives add isekai_h1 dummy
scoreboard objectives add isekai_p1 dummy
scoreboard objectives add isekai_b2 dummy
scoreboard objectives add isekai_h2 dummy
scoreboard objectives add isekai_p2 dummy
scoreboard objectives add isekai_b3 dummy
scoreboard objectives add isekai_h3 dummy
scoreboard objectives add isekai_p3 dummy
gamerule sendCommandFeedback false
gamerule spawnRadius 0
gamerule mobGriefing false
gamerule commandModificationBlockLimit 300000
function isekai:c/datos
function isekai:c/inicio with storage isekai:c c1
function isekai:misiones_datos
function isekai:gremio/cargar
scoreboard players set #ev isekai_t 0
scoreboard players set #ev_c isekai_t 0
scoreboard players add #ev_n isekai_t 0
execute if score #ev_n isekai_t matches 0 run scoreboard players set #ev_n isekai_t 2400
bossbar remove isekai:ev
schedule function isekai:zona_segura 10t replace
schedule function isekai:lento 60t replace
