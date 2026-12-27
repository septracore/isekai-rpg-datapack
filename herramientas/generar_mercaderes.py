import re
S,G,C='magic_coins:silver_coin','magic_coins:gold_coin','magic_coins:crystal_coin'
m=lambda i:i if ':' in i else 'minecraft:'+i
def it(t): return '{id:"%s",count:%d}'%(m(t[0]),t[1])
def r(buy,sell): return '{buy:%s,sell:%s,maxUses:999999,rewardExp:0b}'%(it(buy),it(sell))
V=[
('Herrero','gold','weaponsmith',-38,41.5,0,[((S,12),('iron_sword',1)),((S,12),('iron_axe',1)),((S,14),('iron_pickaxe',1)),((S,8),('shield',1)),((S,20),('iron_helmet',1)),((S,32),('iron_chestplate',1)),((S,28),('iron_leggings',1)),((S,16),('iron_boots',1)),((G,3),('diamond_sword',1)),((G,3),('diamond_pickaxe',1)),((G,8),('diamond_chestplate',1))]),
('Maga','light_purple','cleric',-32,41.5,0,[((S,6),('irons_spellbooks:arcane_essence',1)),((S,8),('irons_spellbooks:common_ink',1)),((G,2),('irons_spellbooks:iron_spell_book',1)),((S,10),('ender_pearl',1)),((S,5),('experience_bottle',2)),((S,20),('enchanting_table',1)),((G,4),('totem_of_undying',1))]),
('Posadera','green','butcher',-26,41.5,0,[((S,2),('bread',6)),((S,5),('cooked_beef',8)),((S,3),('baked_potato',8)),((S,20),('golden_apple',1)),((S,4),('white_bed',1)),((S,3),('milk_bucket',1))]),
('Constructor','aqua','mason',-38,55.5,180,[((S,3),('stone_bricks',32)),((S,3),('oak_log',16)),((S,3),('spruce_log',16)),((S,4),('glass',32)),((S,4),('bricks',32)),((S,5),('quartz_block',16)),((S,4),('deepslate_bricks',32)),((S,4),('white_concrete',32)),((S,5),('lantern',8))]),
('Gremio - Compra botin','yellow','cartographer',-32,55.5,180,[(('tensura:low_quality_magic_crystal',2),(S,1)),(('tensura:medium_quality_magic_crystal',1),(S,4)),(('tensura:high_quality_magic_crystal',1),(S,15)),(('rotten_flesh',16),(S,1)),(('bone',16),(S,2)),(('string',16),(S,2)),(('gunpowder',8),(S,3)),(('ender_pearl',2),(S,4)),(('diamond',1),(S,12)),((S,50),(G,1)),((G,1),(S,50)),((G,50),(C,1)),((C,1),(G,50))]),
('Aventurero','red','leatherworker',-26,55.5,180,[((G,1),('sophisticatedbackpacks:backpack',1)),((G,2),('sophisticatedbackpacks:pickup_upgrade',1)),((S,2),('torch',16)),((S,30),('saddle',1)),((S,5),('oak_boat',1)),((S,4),('arrow',16)),((S,10),('bow',1)),((S,6),('compass',1))]),
]
out=['kill @e[type=minecraft:villager,tag=isekai_npc]']
for n,c,p,x,z,rot,of in V:
    out.append('summon minecraft:villager %s 74 %s {Tags:["isekai_npc"],Invulnerable:1b,NoAI:1b,Silent:1b,PersistenceRequired:1b,Rotation:[%d.0f,0.0f],CustomNameVisible:1b,CustomName:\'{"text":"%s","color":"%s","bold":true}\',VillagerData:{profession:"minecraft:%s",level:5,type:"minecraft:plains"},Xp:250,Offers:{Recipes:[%s]}}'%(x+.5,z,rot,n,c,p,','.join(r(a,b) for a,b in of)))
# exploit check: comprar barato y revender caro
val={S:1,G:50,C:2500}; buy={};sell={}
for *_,of in V:
    for a,b in of:
        if a[0] in val and b[0] not in val: buy[b[0]]=val[a[0]]*a[1]/b[1]
        if b[0] in val and a[0] not in val: sell[a[0]]=val[b[0]]*b[1]/a[1]
print('exploits:',[k for k in sell if k in buy and sell[k]>buy[k]])
open('mercaderes.mcfunction','w').write('\n'.join(out))
P=['fill -41 74 39 -23 84 57 minecraft:air','fill -41 70 39 -23 72 57 minecraft:stone_bricks replace minecraft:air','fill -41 73 39 -23 73 57 minecraft:polished_andesite','fill -40 73 40 -24 73 56 minecraft:stone_bricks','fill -33 73 39 -31 73 57 minecraft:polished_deepslate','fill -41 73 47 -23 73 49 minecraft:polished_deepslate']
for *_,x,z,rot,of in V:
    z=int(z); col={-38:'red',-32:'purple',-26:'green'}[x] if z<48 else {-38:'cyan',-32:'yellow',-26:'orange'}[x]
    front=z+1 if z<48 else z-1; a,b=z-1,z+1
    for dx in(-2,2):
        for zz in(a,b): P.append(f'fill {x+dx} 74 {zz} {x+dx} 76 {zz} minecraft:oak_fence')
    P.append(f'fill {x-2} 77 {a} {x+2} 77 {b} minecraft:{col}_wool')
    P.append(f'setblock {x} 76 {z} minecraft:lantern[hanging=true]')
for x in(-41,-23):
    for z in(39,48,57): P+= [f'fill {x} 74 {z} {x} 75 {z} minecraft:stone_brick_wall',f'setblock {x} 76 {z} minecraft:lantern']
P+=['setworldspawn -32 74 48','gamerule spawnRadius 2','kill @e[tag=prueba]','kill @e[tag=prueba2]','kill @e[tag=esq]','kill @e[tag=suelo]','kill @e[type=minecraft:item,x=-60,y=60,z=20,dx=60,dy=260,dz=60]','function isekai:mercaderes']
open('plaza.mcfunction','w').write('\n'.join(P))
