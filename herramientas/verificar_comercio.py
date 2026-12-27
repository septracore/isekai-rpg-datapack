"""Comprueba las ofertas generadas y las condiciones del diagnóstico de consola."""
from pathlib import Path
import re
from collections import defaultdict

funciones = Path(__file__).resolve().parents[1]/"servidor/datapack/isekai_rpg/data/isekai/function"
datos = (funciones/"c/datos.mcfunction").read_text()
pruebas = (funciones/"admin/verificar.mcfunction").read_text()
ofertas = defaultdict(list)
for tienda, compra, cantidad, venta, unidades in re.findall(
        r'function isekai:c/t \{k:"([^"]+)",b:"([^"]+)",n:(\d+),s:"([^"]+)",c:(\d+)\}',datos):
    assert 1 <= int(cantidad) <= 64 and 1 <= int(unidades) <= 64, tienda
    ofertas[tienda].append({"buy":compra,"sell":venta})
for moneda in re.findall(r'inmobiliaria append value .*?buy:\{id:"([^"]+)"',datos):
    ofertas["inmobiliaria"].append({"buy":moneda,"sell":"minecraft:paper"})
assert len(ofertas)==13
checks = re.findall(r'isekai:n (\w+)\[\{(buy|sell):\{id:"([^"]+)"',pruebas)
assert len(checks)==26
for tienda,lado,moneda in checks:
    assert any(o[lado]==moneda for o in ofertas[tienda]), (tienda,lado,moneda)
print("13 catálogos con compra y venta,",sum(map(len,ofertas.values())),"ofertas")
