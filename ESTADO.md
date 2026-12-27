# Isekai RPG: estado del servidor

**Lee este archivo primero.** Resume todo lo necesario para seguir sin revisar el servidor entero.
Última actualización: 27 de diciembre de 2026.

## Datos básicos

- Dirección: no se publica aquí (ver "Datos privados") · Proveedor: MCServerHost, plan gratis · Mundo: `isekai2` (el anterior, `isekai`, sigue en el servidor)
- Minecraft 1.21.1, NeoForge 21.1.268, Java 21, `-Xmx2816M`, 10 jugadores, vista 6, simulación 4
- Lanzador de los jugadores: TLauncher (`online-mode=false`: los nombres no se verifican, por eso hay contraseña)
- Único administrador (OP): el dueño. Pidió que nadie más lo sea. Su nombre está en `ops.json` del servidor.
- Se apaga solo unos 5 minutos después de quedar vacío y despierta al entrar alguien. A veces hay cola para encender.
- Copia del mundo anterior: `/archive-2026-12-27T023616Z.tar.gz`.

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

## Actualización en pruebas, pendiente de instalar en MCServerHost

Se mantienen el mundo y las coordenadas. La nueva entrega requiere PvP Toggle 1.0.2 en el servidor. Las 8 ciudades se simularon localmente.
La prueba anterior en el servidor corresponde a la versión previa. Falta validar el arranque,
las transacciones con componentes de mods, los permisos de FTB y el rendimiento en clientes.
Consulta cliente/LEEME.txt para precios, controles y comandos. Los méritos de aventura son
independientes de FTB Ranks. FTB Teams conserva la autoridad de grupos y aliados.
Artesanía, herrería, cocina y magia ofrecen encargos en los puestos y talleres actuales. Cada oficio paga 12 de plata una vez por turno y concede un logro. El registro central muestra avances y emergencias. Consulta INSTALAR-CLAUDE.md para el despliegue.

### Instalación y reconstrucción por ciudad

1. Sin jugadores, detener el servidor. En File manager archivar y descargar isekai2 y config.
   Verificar la copia, incluido level.dat, region, data y playerdata. No compartirla.
2. Probar en una copia aislada con los mismos mods. Sustituir solo isekai2/datapacks/isekai_rpg
   por servidor/datapack/isekai_rpg, instalar PvP Toggle y su TOML como indica INSTALAR-CLAUDE.md.
3. Arrancar y revisar Console por errores de funciones. Entrar solo el dueño y viajar al pilar.
4. Para conservar edificios usar /function isekai:admin/actualizar a menos de 5 bloques.
   Renueva recetas y sustituye jigsaws de la casa de plantilla por madera. No borra bloques de comandos.
5. Para reconstruir, comprobar primero que no haya obras personales. Cerca del pilar ejecutar
   /function isekai:admin/reconstruir una sola vez. Reemplaza el interior y las entradas, incluidos
   contenedores. Si faltan chunks, se cancela. No usar admin/probar en producción.
   Comprobar el acceso sur, el altar, cada comercio y el relieve antes de repetir en otra ciudad.
   Las montañas recortadas en la versión anterior no recuperan su forma original.
6. Probar con dos cuentas los grupos y el aislamiento de la bóveda. Guardar un objeto barato,
   reiniciar y retirarlo. Probar estancia al amanecer, muerte y defensa. Medir FPS con F3.
   Si falla, detener y restaurar desde la copia verificada antes de abrir a jugadores.
7. Distribuir LEEME.txt y Teclas.html sin reemplazar la dirección privada del paquete real.

## Privacidad y combate · pendiente de probar en MCServerHost

Usar INSTALAR-CLAUDE.md como guía vigente. Hay 16 habitaciones con puertas y control por UUID, dos por posada. La reserva de 1, 7 o 30 días del mundo caduca al amanecer. El huésped puede ampliar el plazo sin perder lo pagado. Un armario personal de 54 espacios lo acompaña al cambiar de ciudad y queda bloqueado sin alojamiento. La bóveda del banco conserva su clave anterior y sus 540 a 5400 espacios. El almacenamiento privado no protege objetos soltados en el suelo ni contenedores normales. El operador y quien acceda a los archivos del mundo tienen acceso administrativo. Con online-mode=false es esencial verificar que Simple Login bloquea comandos y acciones antes de autenticarse. No cambiar nombres de jugador.

PvE inicial, PvP por elección de ambos. El ZIP servidor-actualizacion.zip contiene la configuración del nuevo mod y el datapack. El JAR se descarga aparte. Faltan pruebas de dos jugadores, rendimiento y compatibilidad con ataques de mods.

Guías separadas para [jugadores](cliente/LEEME.txt) y [administración](GUIA-ADMIN.md). La guía de jugadores está incluida en cliente-cambios.zip, pendiente de integrar en el paquete privado.
