#!/bin/bash
# Regenera todas las funciones del datapack a partir de los programas. Necesita python3 y Pillow (pip install pillow)
set -e
H="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; R="$H/../servidor/datapack/isekai_rpg/data/isekai"
python3 "$H/ciudades.py" "$R/function"
python3 "$H/reglas.py" "$R"
python3 "$H/pruebas.py"
