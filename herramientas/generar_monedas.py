import json,os
def w(p,o):
    p='isekai_rpg/'+p; os.makedirs(os.path.dirname(p),exist_ok=True)
    s=json.dumps(o,ensure_ascii=False,separators=(',',':')); json.loads(s); open(p,'w').write(s); print('##',p,len(s)); print(s)
opt=lambda l:[{"id":x,"required":False} for x in l]
T=lambda ns,l:[ns+':'+x for x in l]
w('pack.mcmeta',{"pack":{"pack_format":48,"description":"Isekai RPG: monedas por mobs"}})
w('data/neoforge/loot_modifiers/global_loot_modifiers.json',{"replace":False,"entries":["isekai:monedas_mobs"]})
w('data/isekai/loot_modifiers/monedas_mobs.json',{"type":"neoforge:add_table","conditions":[{"condition":"minecraft:killed_by_player"}],"table":"isekai:monedas_mobs"})
comun=T('minecraft','zombie husk drowned zombie_villager skeleton stray bogged spider cave_spider creeper slime magma_cube silverfish endermite phantom witch pillager zombified_piglin hoglin zoglin piglin'.split())+T('tensura','slime goblin direwolf horned_rabbit giant_ant black_spider hell_moth lizardman giant_bat barghest feathered_serpent leech_lizard hover_lizard landfish'.split())+T('irons_spellbooks','catacombs_zombie cultist'.split())
fuerte=T('minecraft','enderman blaze ghast wither_skeleton guardian vindicator evoker ravager shulker piglin_brute breeze vex'.split())+T('tensura','orc orc_lord blade_tiger giant_bear knight_spider evil_centipede tempest_serpent armoursaurus salamander spear_toro metal_slime hound_dog war_gnome undine sylphide'.split())+T('irons_spellbooks','necromancer archevoker pyromancer cryomancer apothecarist priest citadel_keeper keeper magehunter_vindicator'.split())
jefe=T('minecraft','ender_dragon wither warden elder_guardian'.split())+T('tensura','orc_disaster ifrit charybdis supermassive_slime megalodon hinata_sakaguchi'.split())+T('irons_spellbooks','dead_king fire_boss'.split())
for n,l in(('comun',comun),('fuerte',fuerte),('jefe',jefe)): w(f'data/isekai/tags/entity_type/{n}.json',{"values":opt(l)})
def pool(tag,item,a,b,ch=None):
    c=[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"type":"#isekai:"+tag}}]
    if ch: c.append({"condition":"minecraft:random_chance","chance":ch})
    return {"rolls":1,"conditions":c,"entries":[{"type":"minecraft:item","name":item,"functions":[{"function":"minecraft:set_count","count":{"type":"minecraft:uniform","min":a,"max":b}}]}]}
S,G,C='magic_coins:silver_coin','magic_coins:gold_coin','magic_coins:crystal_coin'
w('data/isekai/loot_table/monedas_mobs.json',{"type":"minecraft:entity","pools":[
 pool('comun',S,1,3,.6),pool('comun','irons_spellbooks:arcane_essence',1,1,.03),
 pool('fuerte',S,4,10),pool('fuerte',G,1,1,.12),pool('fuerte','irons_spellbooks:arcane_essence',1,2,.15),
 pool('jefe',G,3,6),pool('jefe',C,1,1,.25),pool('jefe','irons_spellbooks:arcane_essence',4,8),pool('jefe','minecraft:experience_bottle',8,16)]})
for n,t,d,i in(('thornborn_towers','Torres de Espinas','Encuentra las Thornborn Towers','minecraft:sweet_berries'),('fishing_hut','Cabaña de Pesca','Encuentra la cabaña de pesca','minecraft:fishing_rod')):
    w(f'data/dungeons_arise/advancement/find_{n}.json',{"parent":"minecraft:adventure/root","display":{"icon":{"id":i},"title":t,"description":d},"criteria":{"found":{"trigger":"minecraft:location","conditions":{"player":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"location":{"structures":"dungeons_arise:"+n}}}]}}}})
