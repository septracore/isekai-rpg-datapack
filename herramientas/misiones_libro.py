import sys
Q=sys.argv[1]; n=[20]; B=0x15EC000000000000; G=0x1F3D5B79
I=lambda k:"%016X"%(B+G*k)
def nx(): n[0]+=1; return I(n[0])
def dump(v,ind=0):
    t="\t"*ind
    if isinstance(v,raw): return v.s
    if isinstance(v,dict): return "{\n"+"".join(f"{t}\t{k}: {dump(x,ind+1)}\n" for k,x in v.items())+t+"}"
    if isinstance(v,list):
        if not v: return "[ ]"
        if len(v)==1: return "["+dump(v[0],ind)+"]"
        return "[\n"+"".join(f"{t}\t{dump(x,ind+1)}\n" for x in v)+t+"]"
    if isinstance(v,bool): return str(v).lower()
    if isinstance(v,str): return '"'+v+'"'
    return str(v)
class raw:
    def __init__(s,x): s.s=x
S,O="magic_coins:silver_coin","magic_coins:gold_coin"; m="minecraft:"
def rew(r):
    if r[0]=="cmd": return {"command":r[1],"id":nx(),"permission_level":2,"type":"command"}
    d={} if r[1]==1 else {"count":r[1]}
    return {**d,"id":nx(),"item":{"count":1,"id":r[0]},"type":"item"}
def task(t):
    if t is None: return {"id":nx(),"type":"checkmark"}
    if t[0]=="adv": return {"advancement":t[1],"criterion":"","id":nx(),"type":"advancement"}
    if t[0]=="kill": return {"entity":t[1],"id":nx(),"type":"kill","value":raw(f"{t[2]}L")}
    d={} if t[1]==1 else {"count":raw(f"{t[1]}L")}
    it=t[2] if len(t)>2 else f'{{ count: 1, id: "{t[0]}" }}'
    return {**d,"id":nx(),"item":raw(it),"type":"item"}
def ch(name,icon,order,qs):
    c=nx(); out=[]
    for (num,deps,ic,rs,t,x,y) in qs:
        d={}
        if deps: d["dependencies"]=[I(k) for k in deps]
        if ic: d["icon"]={"id":ic}
        d["id"]=I(num); d["rewards"]=[rew(r) for r in rs]; d["tasks"]=[task(t)]; d["x"]=raw(f"{x}.0d"); d["y"]=raw(f"{y}.0d"); out.append(d)
    s=dump({"default_hide_dependency_lines":False,"default_quest_shape":"","filename":name,"group":"","icon":{"id":icon},"id":c,"images":[],"order_index":order,"quest_links":[],"quests":out})+"\n"
    open(f"{Q}/chapters/{name}.snbt","w").write(s); print(name,len(s.encode()),s.count("\n")+1,c,I(n[0]))
ch("inicio",m+"grass_block",0,[(1,[],m+"compass",[(m+"bread",16),(m+"torch",16),(S,5)],None,0,0),(2,[1],None,[(S,3),(m+"apple",8)],(m+"crafting_table",1),2,0),(3,[2],None,[(S,3),(m+"torch",16)],(m+"stone_pickaxe",1),4,0),(4,[3],None,[(S,10)],(m+"iron_ingot",16),6,0),(5,[4],None,[(S,5),(m+"cooked_beef",16)],(m+"shield",1),8,-1),(6,[4],None,[(O,1)],(m+"diamond",5),8,1)])
ch("monstruos",m+"iron_sword",1,[(7,[2],m+"slime_ball",[(S,8)],("kill","tensura:slime",5),0,0),(8,[7],m+"rotten_flesh",[(S,10)],("kill",m+"zombie",15),2,-1),(9,[7],m+"bone",[(S,10),(m+"arrow",32)],("kill",m+"skeleton",15),2,1),(10,[8,9],m+"leather",[(O,1)],("kill","tensura:direwolf",5),4,0),(11,[10],m+"blaze_rod",[(O,3)],("kill",m+"blaze",8),6,0),(12,[11],m+"dragon_head",[(O,20)],("kill",m+"ender_dragon",1),8,0)])
i="irons_spellbooks:"
book='{ components: { "irons_spellbooks:spell_container": { data: [ ], maxSpells: 6, mustEquip: 1b, spellWheel: 1b } }, count: 1, id: "irons_spellbooks:iron_spell_book" }'
ch("magia",i+"arcane_essence",2,[(13,[4],None,[(S,10)],(i+"arcane_essence",8),0,0),(14,[13],None,[(S,10),(m+"lapis_lazuli",16)],(i+"inscription_table",1),2,0),(15,[14],None,[(O,2)],("b",1,book),4,0),(16,[6],None,[(O,2)],(m+"enchanting_table",1),2,2)])
g=lambda r:("cmd","/ftbranks add @p "+r)
ch("gremio",O,3,[(17,[4,7],m+"copper_ingot",[g("bronce"),(S,10)],None,0,0),(18,[17,6,10],S,[g("plata"),(O,2)],None,2,0),(19,[18,15,11],O,[g("oro"),(O,5)],None,4,0),(20,[19,12],m+"nether_star",[g("heroe"),(O,10)],None,6,0)])
A=lambda k:("adv","isekai:"+k)
ch("ciudades",m+"lodestone",4,[(1001,[1],m+"lodestone",[(S,10)],A("ciudad"),0,0),(1002,[1001],m+"writable_book",[(S,20)],A("diaria"),2,-1),(1003,[1001],m+"spawner",[(S,20),(m+"golden_apple",1)],A("mazmorra"),2,1),(1004,[1002,1003],m+"bell",[(O,2)],A("incursion"),4,0)])
ch("oficios",m+"smithing_table",5,[(1005,[4],None,[(S,5)],(m+"blast_furnace",1),0,0),(1006,[1005],None,[(S,8)],(m+"smithing_table",1),2,0),(1007,[1006],m+"anvil",[(S,20),(m+"iron_ingot",8)],A("forja"),4,0),(1008,[1007,6],None,[(O,2)],(m+"diamond_chestplate",1),6,0),(1009,[1008],None,[(O,5)],(m+"netherite_ingot",1),8,0),(1010,[3],None,[(S,5)],(m+"stonecutter",1),0,2),(1011,[1010],None,[(S,10),(m+"lantern",8)],(m+"bricks",64),2,2),(1012,[1011],None,[(S,15)],(m+"bookshelf",16),4,2),(1013,[2],None,[(S,8)],(m+"fishing_rod",1),0,4),(1014,[1013],None,[(S,15)],(m+"cod",10),2,4),(1015,[1013],None,[(S,15)],(m+"golden_carrot",8),2,6),(1016,[11],None,[(O,1)],(m+"brewing_stand",1),4,4)])
T=["Bienvenido al nuevo mundo|Has reencarnado. Marca esta misión y recoge tu equipo inicial.","Primeras herramientas|Consigue una mesa de trabajo.","Pico de piedra|Fabrica un pico de piedra para empezar a minar.","Edad de Hierro|Funde 16 lingotes de hierro.","Defensa básica|Un aventurero necesita un escudo.","Brillo azul|Encuentra 5 diamantes.","Slimes salvajes|Derrota 5 slimes de Tensura.","Muertos vivientes|Derrota 15 zombis.","Arqueros de hueso|Derrota 15 esqueletos.","Lobos terribles|Derrota 5 lobos terribles (Direwolf).","Fuego del Nether|Derrota 8 blazes en el Nether.","El dragón del fin|Derrota al Dragón del End.","Esencia arcana|Reúne 8 esencias arcanas.","Mesa de inscripción|Fabrica la mesa donde se inscriben los hechizos.","Libro de hechizos|Consigue un libro de hechizos de hierro.","Encantador|Fabrica una mesa de encantamientos.","Rango Bronce|Requiere Edad de Hierro y Slimes salvajes.","Rango Plata|Requiere Brillo azul y Lobos terribles.","Rango Oro|Requiere Libro de hechizos y Fuego del Nether.","Héroe del reino|Requiere derrotar al Dragón del End."]
T2=["Pilar de viaje|Acércate al pilar de una ciudad.","Trabajo del día|Completa las 3 misiones diarias.","Explorador de mazmorras|Llega al campamento de una mazmorra.","Defensor del reino|Ayuda a derrotar una incursión.","Alto horno|Fabrica un alto horno.","Mesa de herrería|Fabrica una mesa de herrería.","Primera forja|Mejora un arma o armadura en la Herrería y Forja de una ciudad.","Peto de diamante|Consigue un peto de diamante.","Metal legendario|Consigue un lingote de netherita.","Cantero|Fabrica un cortapiedras.","Constructor|Reúne 64 bloques de ladrillo.","Biblioteca|Reúne 16 estanterías.","Pescador|Consigue una caña de pescar.","Buena pesca|Pesca 10 bacalaos.","Cocina de lujo|Prepara 8 zanahorias doradas.","Alquimista|Fabrica un soporte para pociones."]
s="{\n"
for k,x in [*enumerate(T,1),*enumerate(T2,1001)]:
    a,b=x.split("|"); s+=f'quest.{I(k)}.title: "{a}"\nquest.{I(k)}.quest_desc: ["{b}"]\n'
s+="}\n"; open(Q+"/lang/en_us/chapters/inicio.snbt","w").write(s); print("lang",len(s.encode()),s.count("\n")+1)
