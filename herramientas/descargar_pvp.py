"""Descarga fuera del repositorio el único mod nuevo y verifica el archivo oficial."""
from hashlib import sha512
from pathlib import Path
from urllib.request import urlopen
import sys

URL = "https://cdn.modrinth.com/data/HmdQM9Au/versions/EgHuVW8o/pvptoggle-1.0.2.jar"
SHA512 = "6d8b3f30cd6029b0d55b635dc6cab7634bb83342f67ea13d204c0ccfe2ed8768ee90d3480abfaaa5dee19a620f7b0958e9aaaee10246ea7cdd498febe567977a"
SIZE = 2629155


def comprobar(datos):
    if len(datos) != SIZE or sha512(datos).hexdigest() != SHA512:
        raise SystemExit("El archivo no coincide con Modrinth. No instalar.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 herramientas/descargar_pvp.py DIRECTORIO_EXTERNO")
    archivo = (Path(sys.argv[1]) / URL.split("/")[-1]).resolve()
    if Path(__file__).resolve().parents[1] in archivo.parents:
        raise SystemExit("Elige un destino fuera del repositorio público.")
    if not archivo.exists():
        with urlopen(URL, timeout=30) as respuesta:
            datos = respuesta.read(SIZE+1)
        comprobar(datos)
        archivo.parent.mkdir(parents=True, exist_ok=True)
        with archivo.open("xb") as salida:
            salida.write(datos)
    comprobar(archivo.read_bytes())
    print("SHA-512 verificado:", archivo)
