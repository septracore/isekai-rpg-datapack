$forceload add ~-$(k) ~-$(k) ~$(k) ~$(k)
$execute unless loaded ~$(k) ~ ~$(k) run return 0
$execute unless loaded ~-$(k) ~ ~-$(k) run return 0
$execute unless loaded ~$(k) ~ ~-$(k) run return 0
$execute unless loaded ~-$(k) ~ ~$(k) run return 0
$function isekai:c/hacer {i:$(i)}
$forceload remove ~-$(k) ~-$(k) ~$(k) ~$(k)
