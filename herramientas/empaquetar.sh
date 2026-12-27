#!/bin/bash
# Crea los cuatro paquetes y SHA256SUMS (lo que se descomprime en la raiz del servidor), guarda los cambios y los sube.
# Uso: bash herramientas/empaquetar.sh "mensaje"      Imprime el SHA para armar el enlace.
#      bash herramientas/empaquetar.sh --solo-zip      Solo crea los cuatro paquetes y SHA256SUMS, sin subir nada.
set -e
M="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 "$M/herramientas/paquetes.py"
[ "$1" = "--solo-zip" ] && exit 0
cd "$M"; git add -A; git commit -qm "${1:-Actualiza el mundo}"; git push -q origin HEAD; git rev-parse HEAD
