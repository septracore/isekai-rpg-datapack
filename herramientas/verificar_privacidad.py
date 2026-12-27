"""Verifica contratos de las funciones generadas. No sustituye pruebas con jugadores."""
import json
import re
from pathlib import Path

raiz = Path(__file__).resolve().parents[1]
datos = raiz/"servidor/datapack/isekai_rpg/data"
lugares = json.loads((raiz/"herramientas/lugares.json").read_text())


def leer(nombre):
    return (datos/"isekai/function"/(nombre+".mcfunction")).read_text()


tick = leer("privacidad")
assert "isekai:privacidad" in json.loads((datos/"minecraft/tags/function/tick.json").read_text())["values"]
assert "pvpadmin forceoff @s" in leer("pvp/inicio")
assert "one-sided-toggle = false" in (raiz/"servidor/isekai/serverconfig/pvptoggle-server.toml").read_text()
claves = set()
for ciudad,(x,y,z) in lugares.items():
    hotel = leer("posada/hotel"+ciudad)
    planta = leer("posada/planta"+ciudad)
    assert f"positioned {x+15} {y+6} {z+8} as @a[dx=5,dy=3,dz=8] run function isekai:posada/planta{ciudad}\n" in tick
    assert "clear " not in hotel
    for letra,dz in (("A",-2),("B",2)):
        clave = "r"+ciudad+letra
        assert clave not in claves
        claves.add(clave)
        args = f'k:"{clave}",x:{x+19},y:{y+1},z:{z+12},alto:{y+6},puerta:{z+12+dz},letra:"{letra}"'
        assert args in planta and args in hotel
        assert hotel.index('propio {k:"'+clave+'"') < hotel.index('posada/pagar')
        assert f"unless score #{clave} salida > #hoy" in hotel
assert len(claves)==16
for ruta,tipo in (("banco/espacio","u"),("posada/armario","h")):
    selector=leer(ruta)
    assert f"llave.tipo set value {tipo}\n" in selector
    for i in range(4):
        assert f"llave.u{i} set from entity @s UUID[{i}]" in selector
for ruta in ("banco/guardar","banco/operar"):
    for linea in leer(ruta).splitlines():
        if "isekai:bovedas" in linea:
            assert "$(tipo)$(u0)_$(u1)_$(u2)_$(u3).s$(s)" in linea
        assert "tellraw @a" not in linea
cuarto = leer("posada/cuarto")
assert cuarto.index("posada/propio") < cuarto.index("unless score #propio") < cuarto.index("posada/armario")
assert "matches 55.." in leer("posada/armario")
assert "unless score #$(k) salida > #hoy" in leer("posada/propio")
tarifas = re.findall(r'matches (\d+) .*?,n:(\d+),dias:(\d+)',leer("posada/pagar"))
assert tarifas == [(str(i+offset),p,d) for offset in (0,10) for i,(p,d) in enumerate([("5","1"),("25","7"),("90","30")],1)]
print("16 habitaciones, 6 tarifas, claves privadas de 128 bits y selección PvE verificadas en archivos")
