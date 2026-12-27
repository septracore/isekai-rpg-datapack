# Isekai RPG · Guía del administrador

**Para el dueño del servidor.** Mantén el acceso de operador (OP) solo en tu cuenta. Comparte con tus amigos la [guía del jugador](cliente/LEEME.txt).

## Antes de abrir el servidor

Si vas a instalar la actualización por primera vez, sigue la [guía de instalación y recuperación](INSTALAR-CLAUDE.md). Incluye el nuevo mod de PvP y las pruebas con dos cuentas.

1. Abre **MCServerHost → Console**. Espera el mensaje de arranque `Done`. Si aparecen errores de funciones o mods, conserva el registro y revisa la instalación.
2. Escribe `datapack list enabled`. Busca `isekai_rpg` en la lista.
3. Escribe `function isekai:admin/verificar`. Debe anunciar **8 paletas y 13 catálogos**. Esto comprueba los datos cargados. Las compras y los alquileres se prueban jugando.

En la consola del panel escribe las órdenes **sin** la barra inicial. En el chat de Minecraft se escriben **con** la barra.

## Antes de cambiar archivos

1. Escribe `list` en la consola. Si hay jugadores, avisa y espera a que salgan.
2. Pulsa **Stop** y espera a que el servidor se detenga.
3. En **File Manager**, crea una copia fechada de `isekai2`, `config`, `server.properties` y el paquete de jugadores. Descárgala y comprueba que se abre. Guárdala en privado.
4. Haz la prueba en una copia del mundo. Si fallan los saldos, las protecciones o el inventario, mantén cerrado el servidor. Sigue el apartado de recuperación de la guía de instalación.

## Qué controla cada mod

| Si necesitas revisar… | Qué hacer |
|---|---|
| Acceso y contraseñas | **Simple Login** protege los nombres de jugador. Comprueba que antes de iniciar sesión nadie pueda abrir la bóveda ni usar comandos de juego. Nunca pidas la contraseña de un jugador. |
| Banco y posadas | **Magic Coins** aporta las monedas. El datapack guarda los objetos por identidad del jugador. Prueba con dos cuentas y objetos baratos. El segundo huésped debe encontrar su propio armario aunque alquile el mismo cuarto. |
| Grupos y terrenos | **FTB Teams** gestiona miembros y aliados. **FTB Chunks** controla las parcelas. Si alguien puede construir donde no debe, revisa primero su equipo, sus alianzas y los permisos del terreno. |
| Misiones y rangos | **FTB Quests** ofrece el libro de misiones. **FTB Ranks** regula permisos y límites de terrenos. El rango de aventura del gremio cuenta méritos por separado. **Jobs+** gestiona profesiones. |
| Combate | **PvP Toggle** requiere `pvp=true` en el servidor. Prueba fuera de la ciudad con dos jugadores de equipos distintos. Solo deben poder dañarse cuando ambos activen PvP. Comprueba también arcos y hechizos. |
| Poderes y equipo | **Tensura**, **Iron’s Spells** y **Epic Knights** aportan poderes, magia y equipo. Si faltan objetos o habilidades, compara las versiones del servidor y del cliente con [MODS.md](MODS.md). |
| Mazmorras y guardias | **Dungeons Arise** y **YUNG’s Better Dungeons** generan estructuras. **Guard Villagers** aporta los defensores. Durante una incursión comprueba que la puerta sur esté despejada. |

## Mantenimiento dentro del juego

**Guarda una copia antes de modificar una ciudad.** Usa estas órdenes desde la cuenta del dueño, con la zona vacía y sin incursiones.

| Tarea | Dónde y cómo |
|---|---|
| Renovar las ofertas de los comerciantes | Cerca del pilar usa `/function isekai:admin/actualizar`. También sustituye bloques de ensamblaje en la antigua casa de plantilla. |
| Instalar los cuartos privados en una posada antigua | Vacía la planta alta y comprueba que nadie tenga pertenencias allí. Desde recepción usa `/function isekai:admin/posada` una vez. **Reemplaza el interior superior.** |
| Ocultar un bloque técnico | Ponte encima y usa `/function isekai:admin/ocultar`. Para retirar la cubierta usa `/function isekai:admin/mostrar` desde el mismo punto. |

La reconstrucción completa de ciudades puede borrar construcciones. Su procedimiento está en la guía de instalación.

## Si un jugador pide ayuda

- **No puede entrar.** Comprueba el nombre habitual, NeoForge 21.1.268 y los 47 mods del paquete de jugadores. Simple Login y PvP Toggle se instalan solo en el servidor en esta configuración.
- **No ve sus objetos.** Confirma que usa el mismo nombre. Distingue la bóveda del banco del armario de posada. Para abrir el armario necesita un alquiler activo. Si sigue vacío, detén las pruebas y conserva los datos antes de intentar recuperar objetos.
- **Va lento.** Si le ocurre a una sola persona, pídele que apague los shaders y baje la distancia a 5. Si afecta a todos, revisa la consola y el uso de memoria. El perfil previsto usa 2816 MB, vista 6 y simulación 4.
- **Necesita el paquete.** Entrega `ISEKAI-RPG-jugadores.tar.gz` por el canal privado del grupo. El ZIP de cambios solo contiene la guía y la herramienta de teclas. Conserva la dirección real únicamente en la copia privada.
