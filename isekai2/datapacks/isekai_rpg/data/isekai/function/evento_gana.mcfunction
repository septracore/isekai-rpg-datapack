give @a[distance=..80] magic_coins:gold_coin 2
give @a[distance=..80] magic_coins:silver_coin 20
experience add @a[distance=..80] 200 points
advancement grant @a[distance=..80] only isekai:incursion
execute as @a[distance=..80] at @s run playsound ui.toast.challenge_complete player @s
summon firework_rocket ~ ~2 ~
function isekai:evento_fin {t:"¡Incursión derrotada! Los defensores ganan 2 de oro, 20 de plata y experiencia.",c:"gold"}
