# Al encender el servidor
scoreboard objectives add isekai_t dummy
scoreboard objectives add isekai_cd dummy
scoreboard objectives add isekai_v dummy
scoreboard objectives add isekai_casa dummy
scoreboard objectives add isekai_dia dummy
scoreboard objectives add isekai_hechas dummy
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
gamerule spawnRadius 2
gamerule mobGriefing false
gamerule commandModificationBlockLimit 300000
function isekai:c/datos
function isekai:c/inicio with storage isekai:c c1
function isekai:misiones_datos
scoreboard players set #ev isekai_t 0
scoreboard players set #ev_c isekai_t 0
scoreboard players add #ev_n isekai_t 0
execute if score #ev_n isekai_t matches 0 run scoreboard players set #ev_n isekai_t 2400
bossbar remove isekai:ev
schedule function isekai:zona_segura 10t replace
schedule function isekai:lento 60t replace
execute unless score #probado isekai_t matches 1 run schedule function isekai:admin/probar 100t replace
