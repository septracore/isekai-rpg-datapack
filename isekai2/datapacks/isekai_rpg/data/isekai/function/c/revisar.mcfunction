# Construye la ciudad si falta y hay alguien cerca
$execute in overworld if loaded $(x) $(y) $(z) positioned $(x) $(y) $(z) if entity @a[distance=..100] unless block ~ ~ ~ lodestone run function isekai:c/falta {i:$(i),k:$(k)}
$execute in overworld if loaded $(x) $(y) $(z) positioned $(x) $(y) $(z) if entity @a[distance=..100] if block ~ ~ ~ lodestone run function isekai:c/guardias_ver with storage isekai:c c$(i)
