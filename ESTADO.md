# Isekai RPG: estado del servidor

**Lee este archivo primero.** Resume todo lo necesario para seguir sin revisar el servidor entero.
Última actualización: 27 de diciembre de 2026.

## Datos básicos

- Dirección: no se publica aquí (ver "Datos privados") · Proveedor: MCServerHost, plan gratis · Mundo: `isekai2` (el anterior, `isekai`, sigue en el servidor)
- Minecraft 1.21.1, NeoForge 21.1.268, Java 21, `-Xmx2816M`, 10 jugadores, vista 6, simulación 4
- Lanzador de los jugadores: TLauncher (`online-mode=false`: los nombres no se verifican, por eso hay contraseña)
- Único administrador (OP): el dueño. Pidió que nadie más lo sea. Su nombre está en `ops.json` del servidor.
- Se apaga solo unos 5 minutos después de quedar vacío y despierta al entrar alguien. A veces hay cola para encender.
- Copia del mundo anterior (`isekai`): `/archive-2026-12-27T023616Z.tar.gz`. Copia de `isekai2`: ver "Actualización".

## Datos privados

**Este repositorio es público.** La dirección del servidor y el nombre del administrador están en `DATOS-PRIVADOS.md` del
repositorio privado `septracore/Minecraft`. En `cliente/LEEME.txt` hay un hueco, `<direccion del servidor>`: el archivo del
servidor lleva la dirección real. **Al actualizarlo allí, no copiar el hueco.**

## Objetivo del dueño

Un MMORPG que se sienta como los animes Tensura, Satisfy, Shangri-La Frontier y Log Horizon. 30 FPS en una PC modesta
y 60 o más en una media, sin errores al iniciar.

## Probado y sin probar

Probado en el servidor real, sin jugadores: arranque sin errores de funciones, las 8 ciudades (40 de 40 bloques de muestra,
12 o 13 mercaderes con sus ventas), encantamientos de forja, las 4 clases de incursión, reparto de misiones diarias,
libro con 36 misiones, terreno reclamado (424 chunks, más las explanadas de las puertas sur).
Guardias: `function isekai:admin/guerra` lanza las 4 clases de incursión contra Aurelia; las ganaron todas en 15, 35, 35 y 20 segundos.

El 27 de diciembre el dueño y sus amigos jugaron con esta versión y dijeron que va muy bien, sin detallar qué probaron.

**Sin confirmación expresa:** contraseña, viajes y su cobro, elección de raza, forja desde el comando, cobro de misiones,
premio de incursión, modo aventura al entrar y salir de una ciudad, casas, títulos de terreno, aspecto del menú de razas
y texturas nuevas. El dueño reportó unos 100 FPS estables antes de cambiar las texturas.

## Ciudades

| N.º | Ciudad | Bioma | Raza | Centro (x y z) |
|---|---|---|---|---|
| 1 | Aurelia (capital, respawn) | llanura | humanos, slimes, otros | 75 68 -195 |
| 2 | Karok | sabana | orcos | 1141 74 650 |
| 3 | Solaris | desierto | demonios | 52 66 640 |
| 4 | Forjahonda | taiga | enanos | 1660 66 -1200 |
| 5 | Verdalia | bosque | goblins, ogros, lobos | 1072 69 -130 |
| 6 | Pantanal | pantano | hombres lagarto | 1893 63 -1762 |
| 7 | Sylvaris | bosque de flores | elfos | -1394 66 298 |
| 8 | Nivaria | nieve | ángeles, vampiros | -3115 63 -2042 |

- El plan gratis borra los chunks sin visitar mientras el servidor duerme. Por eso cada ciudad se construye sola cuando alguien
  viaja (`viaje_tp`) o se acerca (`c/revisar`). Señal de ciudad hecha: una magnetita (`lodestone`) en el centro.
- **`c/ciudad` borra lo que haya dentro de la muralla.** No cambiar las coordenadas con jugadores dentro sin pensarlo.
- Protección: equipo de servidor FTB `Ciudades#796c8b0e` (uso de bloques y entidades público, sin explosiones) y modo aventura
  en la zona segura. Si se rehace el mundo hay que crear el equipo y reclamar otra vez, desde la consola:
  `execute positioned X Y Z run ftbchunks admin claim_as EQUIPO 53` (73 en Aurelia).

## Zona segura, guardias e incursiones

- Zona segura: 160 bloques desde el centro en Aurelia y 130 en las demás (`zona_c`, `zona_efecto`). Etiquetas de jugador:
  `isekai_ahora` (a salvo), `isekai_ciu` (dentro del muro: modo aventura), `isekai_asedio` (ciudad atacada: no está a salvo).
- 8 guardias por ciudad (mod Guard Villagers) en 4 puertas con explanada llana. `c/guardias_ver` repone los que caen y
  actualiza ciudades viejas (marca `isekai_v4`).
- Incursión en la puerta sur, a `radio + 17`. `evento_guardias` trae hasta 8 refuerzos y anima a los guardias, `evento_golpe` quita
  10 de vida por segundo al jefe si hay un guardia cerca, `evento_rezagados` devuelve a la puerta al que se pierde.
- Explanadas reclamadas: `execute positioned X Y (Z+radio+14) run ftbchunks admin claim_as EQUIPO 24` (radio 62 en Aurelia, 42 en las demás).
- Título de terreno: papel en la mano y agacharse reclama el chunk donde está el jugador (`reclamar`).

## Reglas propias (datapack `isekai_rpg`)

En el servidor: `/isekai2/datapacks/isekai_rpg`. Aquí: `servidor/datapack/isekai_rpg`. **Casi todo se genera**: cambia los
programas de `herramientas/`, no las funciones a mano.

- `ciudades.py`: construcción. `reglas.py`: viajes, raza, forja, misiones, incursiones, precios. `lugares.json`: coordenadas.
- `generar.sh`: ejecuta los tres programas en orden. Usarlo después de cada cambio.
- `sim.py`: vista previa sin Minecraft. `pruebas.py`: crea `admin/`, solo para probar (`function isekai:admin/probar`).
- `empaquetar.sh "mensaje"`: crea `mundo.zip`, guarda los cambios y los sube a este repositorio. Con `--solo-zip` no sube nada.
- Instalar: panel, Files, Download from URL con el enlace de ese commit, Decompress en la raíz, y `reload` o reinicio.

Comandos de jugador: `/trigger raza`, `viaje`, `hogar`, `forjar`, `misiones`. En raza y viaje los botones mandan 11 a 18.
Datos: `isekai:c` (ciudades), `isekai:n` (mercaderes), `isekai:m` (misiones).

## Economía

- 50 plata = 1 oro. 50 oro = 1 cristal. Pagar a otro jugador: `/coins pay`.
- Viaje: 10 de plata. Terreno 3 de oro, casa pequeña 5, casa grande 12.
- Terrenos por rango: Novato 30, Bronce 50, Plata 80, Oro 120, Héroe 180.
- Misiones diarias cada 72000 ticks de juego. Incursión cada 30 minutos con gente dentro.

## Contraseña

Simple Login: `/register` la primera vez y `/login` después, mínimo 8. La sesión dura 7 días.
Mensajes en `/config/SimpleLogin/config.yml`. Las contraseñas están cifradas en `passwords.db`: nunca copiarlo aquí.
Si alguien la olvida, el OP usa `/changepass`. **El dueño debe registrarse antes de compartir la dirección.**

## Trampas conocidas

- `locate structure #isekai:mazmorras` congela el servidor unos 22 segundos. No usarlo con gente dentro.
- Cargar de golpe el terreno de una ciudad congela el servidor hasta 50 segundos. Los viajes esperan flotando para evitarlo.
- `sendCommandFeedback` está en `false`: los comandos no muestran su resultado a los jugadores.
- Los comandos de FTB fallan dentro de una función con macro. Usarlos desde la consola.
- Las entidades creadas en un chunk sin cargar no se ven con `@e`.
- `text_display` necesita `alignment:"center"`, si no da el error "Not a string".
- TLauncher lee los mods de `.minecraft\versions\<nombre>\mods`, no de `.minecraft\mods`.
- Las criaturas de Tensura no mueren al caer al vacío: usar `isekai:borrar` (teletransporte y `kill`).
- En el panel, "Move" siempre es relativo a la carpeta actual y no acepta `..`: solo mueve hacia adentro.
- JEI no abre sin `mezz_config`.
- Con estos mods no pueden entrar jugadores de Bedrock (Minecraft de celular o consola).
- El panel guarda con Ctrl+S. No cerrar la página mientras descarga algo.

## Qué no está en este repositorio

Los `.jar`, el mundo, el paquete comprimido, ninguna contraseña y los archivos de configuración que siguen como los crea cada mod.

## Actualización de ciudades y servicios: instalada

Instalada el 27 de diciembre de 2026 en el mundo real, revisión `b7d21de`, con PvP Toggle 1.0.2 en `/mods/` (43 mods de servidor).
Se probó antes en una copia del mundo (`/prueba/isekai2`, se puede borrar cuando el dueño quiera).

- Copia previa a la instalación: `/archive-2026-12-27T225954Z.tar.gz` (`isekai2`, `config` y `server.properties`). No se ha descargado fuera del servidor.
- Para volver atrás: detener, apartar `isekai2` y el JAR de PvP Toggle, descomprimir esa copia en la raíz y arrancar.
- **Comprobado en el servidor real por consola, sin jugadores:** arranque sin errores de funciones, 8 paletas y 13 catálogos, y las 8 ciudades
  reconstruidas con `function isekai:admin/obras`: 13 mercaderes en Aurelia y 12 en las demás, todos con compra y venta, 8 guardias, pilar y puertas de posada.
- **Sin probar, hace falta jugar con dos cuentas:** banco, alquiler y armario de posada, encargos y méritos, `/pvp`, reaparición en la iglesia,
  que Simple Login bloquee `/trigger` antes de `/login`, FPS y aspecto de las ciudades.
- `admin/obras` cancela si hay alguien conectado. Borra lo que haya dentro de las murallas: el dueño confirmó que nadie guardaba nada allí.
  Desde ahora puede haber cosas: preguntar antes de repetirla. Para tocar una sola ciudad: `admin/reconstruir`, `admin/posada` o `admin/actualizar`.
- La consola no muestra el aviso de `admin/obraN` cuando falta terreno por cargar: comprobar siempre el resultado.

## Privacidad y combate

16 habitaciones con puertas y control por UUID, dos por posada. La reserva de 1, 7 o 30 días del mundo caduca al amanecer. El armario personal de 54 espacios
acompaña al huésped entre ciudades y queda bloqueado sin alojamiento. La bóveda del banco tiene de 540 a 5400 espacios. Nada de esto protege objetos en el suelo
ni contenedores normales. El operador puede acceder a todo. No cambiar nombres de jugador: con `online-mode=false` el nombre decide la clave.

PvE inicial, PvP por elección de ambos. Los méritos de aventura son independientes de FTB Ranks. FTB Teams conserva los permisos de grupos y aliados.

Guías separadas para [jugadores](cliente/LEEME.txt) y [administración](GUIA-ADMIN.md). Precios, controles y comandos están en la de jugadores.
