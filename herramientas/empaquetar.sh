#!/bin/bash
# Crea mundo.zip (lo que se descomprime en la raiz del servidor), guarda los cambios y los sube.
# Uso: bash herramientas/empaquetar.sh "mensaje"      Imprime el SHA para armar el enlace.
#      bash herramientas/empaquetar.sh --solo-zip      Solo crea mundo.zip, sin subir nada.
set -e
M="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
mkdir -p "$T/isekai2/datapacks" "$T/isekai2/serverconfig" "$T/config/ftbquests" "$T/config/SimpleLogin"
cp -r "$M/servidor/datapack/isekai_rpg" "$T/isekai2/datapacks/"
cp -r "$M/servidor/isekai/serverconfig/ftbranks" "$T/isekai2/serverconfig/"
cp -r "$M/servidor/config/ftbquests/quests" "$T/config/ftbquests/"
cp "$M/servidor/config/SimpleLogin/config.yml" "$T/config/SimpleLogin/"
rm -f "$M/mundo.zip"; (cd "$T" && zip -qr "$M/mundo.zip" isekai2 config)
[ "$1" = "--solo-zip" ] && exit 0
cd "$M"; git add -A; git commit -qm "${1:-Actualiza el mundo}"; git push -q origin HEAD; git rev-parse HEAD
