$execute positioned ~-4 ~ ~0 positioned over motion_blocking_no_leaves run summon $(a) ~ ~1 ~ {Tags:["isekai_ev"],PersistenceRequired:1b}
$execute positioned ~4 ~ ~0 positioned over motion_blocking_no_leaves run summon $(a) ~ ~1 ~ {Tags:["isekai_ev"],PersistenceRequired:1b}
$execute positioned ~ ~ ~-5 positioned over motion_blocking_no_leaves run summon $(a) ~ ~1 ~ {Tags:["isekai_ev"],PersistenceRequired:1b}
$execute positioned ~-6 ~ ~5 positioned over motion_blocking_no_leaves run summon $(b) ~ ~1 ~ {Tags:["isekai_ev"],PersistenceRequired:1b}
$execute positioned ~6 ~ ~5 positioned over motion_blocking_no_leaves run summon $(b) ~ ~1 ~ {Tags:["isekai_ev"],PersistenceRequired:1b}
$execute if score #ev_o isekai_t matches 2.. run execute positioned ~-3 ~ ~7 positioned over motion_blocking_no_leaves run summon $(c) ~ ~1 ~ {Tags:["isekai_ev"],PersistenceRequired:1b}
$execute if score #ev_o isekai_t matches 3.. run execute positioned ~3 ~ ~7 positioned over motion_blocking_no_leaves run summon $(c) ~ ~1 ~ {Tags:["isekai_ev"],PersistenceRequired:1b}
$execute if score #ev_o isekai_t matches 4 run execute positioned ~ ~ ~9 positioned over motion_blocking_no_leaves run summon $(j) ~ ~1 ~ {Tags:["isekai_ev","isekai_jefe"],CustomName:'{"text":"Jefe de la incursión","color":"dark_red"}',PersistenceRequired:1b}
