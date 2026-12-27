scoreboard players add @a[distance=..100,tag=socio_aventura,gamemode=!spectator] meritos 3
give @a[distance=..100] magic_coins:gold_coin 2
give @a[distance=..100] magic_coins:silver_coin 20
experience add @a[distance=..100] 200 points
advancement grant @a[distance=..100] only isekai:incursion
execute as @a[distance=..100] at @s run playsound ui.toast.challenge_complete player @s
summon firework_rocket ~ ~2 ~
function isekai:evento_fin {t:"¡Incursión derrotada! Los defensores ganan 2 de oro, 20 de plata y experiencia.",c:"gold"}
