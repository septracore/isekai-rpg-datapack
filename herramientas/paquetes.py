"""Genera o verifica los ZIP de actualización desde la raíz del repositorio."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json
import re
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "servidor/datapack/isekai_rpg"
PREFIX = "isekai2/datapacks/isekai_rpg/"
F = PACK / "data/isekai/function"


def archivos(base, destino, extensiones):
    return {destino + p.relative_to(base).as_posix(): p
            for p in sorted(base.rglob("*")) if p.is_file() and p.suffix in extensiones}


def revisar(datos):
    for ruta in datos.values():
        if ruta.suffix in (".json", ".mcmeta"):
            json.loads(ruta.read_text(encoding="utf-8"))
            continue
        for n, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(),1):
            if linea.startswith("#"):
                continue
            if "$(" in linea and not linea.startswith("$"):
                raise ValueError(f"Macro sin prefijo en {ruta}:{n}")
            for nombre in re.findall(r"\bfunction isekai:([a-z0-9_/]+)(?=\s|$)",linea):
                if not (F / (nombre+".mcfunction")).is_file():
                    raise ValueError(f"Falta {nombre} en {ruta}:{n}")
            if "tellraw @s " in linea:
                json.loads(linea.split("tellraw @s ",1)[1])
    for i in range(1,9):
        if not (F / f"admin/obra{i}.mcfunction").exists():
            raise ValueError(f"Falta la ciudad {i}")


def paquetes():
    datos = archivos(PACK,PREFIX,{".mcfunction",".json",".mcmeta"})
    revisar(datos)
    pvp = {"isekai2/serverconfig/pvptoggle-server.toml": ROOT/"servidor/isekai/serverconfig/pvptoggle-server.toml"}
    completo = {**datos, **pvp}
    for carpeta, destino in [("isekai/serverconfig/ftbranks","isekai2/serverconfig/ftbranks/"),
                              ("config/ftbquests/quests","config/ftbquests/quests/")]:
        completo.update(archivos(ROOT/"servidor"/carpeta,destino,{".snbt"}))
    completo["config/SimpleLogin/config.yml"] = ROOT/"servidor/config/SimpleLogin/config.yml"
    cliente = {n:ROOT/"cliente"/n for n in ("LEEME.txt","Teclas.html")}
    return {"solo-datapack.zip":datos,"servidor-actualizacion.zip":{**datos, **pvp},"mundo.zip":completo,"cliente-cambios.zip":cliente}


def comprobar(zipfile, entradas):
    with ZipFile(zipfile) as z:
        if sorted(z.namelist()) != sorted(entradas) or z.testzip():
            raise ValueError(f"Contenido incorrecto en {zipfile}")
        for nombre, fuente in entradas.items():
            if z.read(nombre) != fuente.read_bytes():
                raise ValueError(f"Desactualizado: {nombre}")


def main():
    if sys.argv[1:] not in ([],["--verificar"]):
        raise SystemExit("Uso: python3 herramientas/paquetes.py [--verificar]")
    verificar = len(sys.argv)>1
    with TemporaryDirectory(dir=ROOT) as tmp:
        carpeta = ROOT if verificar else Path(tmp)
        hashes = []
        lotes = paquetes()
        for nombre, entradas in lotes.items():
            ruta = carpeta/nombre
            if not verificar:
                with ZipFile(ruta,"w") as z:
                    for destino, fuente in sorted(entradas.items()):
                        if fuente.is_symlink() or ROOT not in fuente.resolve().parents:
                            raise ValueError(f"Origen externo: {fuente}")
                        info = ZipInfo(destino)
                        info.external_attr = 0o100644 << 16
                        z.writestr(info,fuente.read_bytes(),compress_type=ZIP_DEFLATED)
            comprobar(ruta,entradas)
            hashes.append(f"{sha256(ruta.read_bytes()).hexdigest()}  {nombre}\n")
            print(nombre,len(entradas),"archivos verificados")
        firma = "SHA256SUMS"
        if verificar:
            if (ROOT/firma).read_text() != "".join(hashes):
                raise ValueError("Las sumas de control no coinciden")
        else:
            (carpeta/firma).write_text("".join(hashes))
            for nombre in [*lotes,firma]:
                (carpeta/nombre).replace(ROOT/nombre)


if __name__=="__main__":
    main()
