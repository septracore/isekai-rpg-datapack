# Traspaso: todo lo hecho en Isekai RPG

Para quien continúe el proyecto (Codex u otra persona). Al 27 de diciembre de 2026.
`ESTADO.md` dice cómo está el servidor hoy, `MODS.md` lista las versiones exactas y `CAMBIOS.md` lleva el historial por fecha.
Este archivo explica qué pidió el dueño, qué se decidió y por qué, y qué falta.

## Qué pidió el dueño y cómo quedó

| Pedido | Cómo quedó |
|---|---|
| MMORPG estilo Tensura, Satisfy, Shangri-La Frontier y Log Horizon | Base: Tensura Reincarnated, Iron's Spells, Jobs+, FTB Quests |
| 30 FPS en PC modesta, 60 o más en media | Sodium, Iris, Entity Culling, ModernFix, FerriteCore; shader apagado de fábrica. Reportó unos 100 FPS estables el 26 de diciembre |
| Versión estable, sin errores, con TLauncher | NeoForge 21.1.268 en Minecraft 1.21.1 |
| Economía, misiones, profesiones, rangos y gremios | Magic Coins, libro de 36 misiones, 3 misiones diarias por hora de juego, Jobs+, FTB Ranks y FTB Teams |
| Los monstruos dan dinero y recompensas | `loot_modifiers/monedas_mobs.json` |
| Ciudades por bioma y por raza, con ciudad inicial | 8 ciudades; se empieza en Aurelia |
| Solo las ciudades principales protegidas | Terreno del equipo `Ciudades` y modo aventura dentro del muro |
| Zona segura amplia, anulada durante la horda | 160 bloques en Aurelia, 130 en las demás |
| Guardias que defiendan de verdad | Guard Villagers, 8 por ciudad y refuerzos en el ataque |
| Pilar de transporte con costo | 10 de plata; el primer viaje y la ciudad atacada son gratis |
| Incursiones | Cada 30 minutos de juego en la puerta sur: 4 oleadas y un jefe |
| Banco, hospital, iglesia, forja, inmobiliaria | En las 8 ciudades. Forja hasta +10 |
| Comprar terreno que solo modifique el dueño | El título reclama con FTB Chunks el 16x16 donde está parado el jugador |
| Mazmorras con entrada segura y regreso | When Dungeons Arise y YUNG's Better Dungeons, con campamento |
| Mochila con espacio propio | Ranura Back de Curios, tecla B |
| Ordenar inventario, bodegas y basurero | Nemo's Inventory Sorting, Sophisticated Storage, TrashSlot |
| Texturas más claras y con relieve | Faithful 32x y 3D Remix. Excalibur se retiró |
| Menú de razas parejo | Botones del mismo ancho en el chat. La pantalla propia de Tensura no se ha tocado |
| Solo el dueño es OP; sin avisos de comandos en el chat | `ops.json` y `sendCommandFeedback false` |
| Voz narradora más humana | El narrador usa la voz del sistema operativo; no se cambia desde el servidor |
| Paquete para amigos siempre actualizado | `/mods/cliente/ISEKAI-RPG-jugadores.tar.gz` |
| Entrar desde celular o Bedrock | No es posible con estos mods |

## Decisiones y motivos

- **Contraseña con Simple Login:** TLauncher obliga a `online-mode=false`, y sin contraseña cualquiera podría entrar como el dueño.
- **Ciudades por funciones, no por estructuras guardadas:** el plan gratis borra los chunks sin visitar, así que cada ciudad se vuelve a construir sola.
- **Todo se genera con Python:** cambiar un edificio o un precio en el programa actualiza las 8 ciudades a la vez.
- **Los jefes pierden 10 de vida por segundo cerca de un guardia:** el Orc Lord de Tensura se curaba más rápido de lo que le pegaban.
- **Memoria justa (2816 MB):** antes de añadir un mod, comprobar que arranca, que no hay avisos nuevos y cuánta memoria queda.

## Cómo se instala un cambio

1. **Reglas o ciudades.** Editar `herramientas/ciudades.py` o `reglas.py`, y luego `bash herramientas/generar.sh`.
   Revisar `git diff`: solo debe cambiar lo esperado.
2. **Llevarlo al servidor**, de una de estas dos formas:
   - por SFTP (pestaña SFTP de File manager en el panel): copiar `servidor/datapack/isekai_rpg` a `/isekai2/datapacks/isekai_rpg`;
   - por el panel: `bash herramientas/empaquetar.sh "mensaje"` imprime un SHA. En File manager, Download from URL con
     `https://raw.githubusercontent.com/septracore/isekai-rpg-datapack/<SHA>/mundo.zip` y un nombre nuevo
     (el último fue `mundo9.zip`), y Decompress en la raíz.
3. **Reiniciar** y leer la consola. Arranca en unos 50 segundos.
4. **Probar** desde la consola: `function isekai:admin/probar` y `function isekai:admin/guerra`. Escriben líneas con `PRUEBA`.
   Esta última reinicia los guardias de Aurelia: usarla sin jugadores dentro.
5. **Mods:** el mismo `.jar` y versión en `/mods` y en `/mods/cliente/ISEKAI-RPG/mods`, salvo los de solo servidor o solo cliente.
6. **Paquete de jugadores:** actualizar `LEEME.txt`, renombrar el paquete viejo a `zz-…-NO-USAR.tar.gz`, usar Archive sobre
   la carpeta `ISEKAI-RPG` y renombrar el resultado a `ISEKAI-RPG-jugadores.tar.gz`.

El libro de misiones está en `servidor/config/ftbquests/quests` y va en `/config/ftbquests/quests`. `generar_mercaderes.py`,
`generar_monedas.py` y `misiones_libro.py` son programas de la primera etapa: sirven de referencia, no hace falta ejecutarlos.
`sim.py 0`, `2` o `3` dibuja Aurelia, Karok o Solaris en `/tmp` sin abrir Minecraft.

## Errores ya resueltos, para no repetirlos

- **"Falta Jobs+, Arc, UI Lib o mezz_config":** carpeta `mods` incompleta, mezclada con una vieja o en el lugar equivocado.
- **Monstruos en el respawn:** se resolvió con zona segura, no con dificultad pacífica.
- **Guardias asfixiados y monstruos atascados:** terreno irregular. Por eso hay explanadas y el ataque aparece a `radio + 17`.
- **Jefe que caía sin fin al vacío:** las criaturas de Tensura necesitan `kill`. Usar `isekai:borrar`.
- **Letras de tamaños distintos:** la fuente de Excalibur parecía no traer acentos. Revisar esto al elegir otras texturas.
- **Menús que elegían Aurelia solos:** `/trigger x` sin número vale 1, por eso los botones mandan 11 a 18.
- **`claim_as` con radio menor de 16** reclama un solo chunk.

Más en "Trampas conocidas" de `ESTADO.md`.

## Qué falta

- El dueño y sus amigos ya lo probaron el 27 de diciembre y dijeron que está muy bien, pero faltan cosas y modificaciones
  que **aún no ha detallado. Preguntárselas.**
- **Instructivos para jugadores.** Hoy solo existe `cliente/LEEME.txt`.
- Confirmar con dos jugadores que un terreno comprado no lo puede tocar otro.
- Confirmar que las letras del selector de razas se ven parejas, también en la pantalla de Tensura.
- FPS con las texturas nuevas.
- Archivos viejos en el servidor: `mundo.zip` a `mundo9.zip`, paquetes `zz-…` y el mundo `isekai`. No borrar sin su permiso.
