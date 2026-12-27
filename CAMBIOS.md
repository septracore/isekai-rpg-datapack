# Cambios

## 27 de diciembre de 2026 (instalación de ciudades y servicios)

- Instalada la entrega de ciudades y servicios (detalle al final de este archivo) y PvP Toggle 1.0.2. Las 8 ciudades se reconstruyeron.
- Nueva función `admin/obras`: reconstruye las ocho ciudades desde la consola, una por una, y dice el resultado de cada una.
- Corregido el cartel de las mazmorras: ya no promete reaparecer allí, porque ahora se reaparece en la iglesia.
- Guía de jugadores y `Teclas.html` añadidas al paquete. Los mods de los jugadores no cambian.

## 27 de diciembre de 2026 (repositorio único)

- Todo el proyecto pasa a `isekai-rpg-datapack`. `Minecraft` queda solo con los datos privados.
- `mundo.zip` se crea desde `servidor/`. El servidor no cambió.

## 27 de diciembre de 2026 (traspaso)

- Añadidos `TRASPASO.md`, `PROMPT-CODEX.md` y `herramientas/generar.sh`.
- Los programas de `herramientas/` ya funcionan desde cualquier carpeta. El servidor no cambió.

## 27 de diciembre de 2026 (segunda tanda)

- 5 mods nuevos: bodegas, basurero (con Balm), guardias y ordenar inventario (solo cliente).
- Zona segura amplia en cada ciudad, que se anula solo en la ciudad atacada.
- Guardias reales con refuerzos. Puertas con explanada llana y protegida. Los jefes ya no se curan sin fin.
- Menús de raza y viaje con botones centrados del mismo ancho.
- El título de terreno protege el lugar donde está parado el jugador.
- Texturas: Faithful 32x y 3D-Remix en lugar de Excalibur.
- Paquete de jugadores con 47 mods y `LEEME.txt` nuevo.

## 27 de diciembre de 2026

- Mundo nuevo `isekai2` con 8 ciudades, una por bioma y raza. El mundo `isekai` queda guardado sin cambios.
- Cada ciudad: muralla, guardias, banco, hospital, iglesia, forja, gremio, posada, inmobiliaria y pilar de viaje. Aurelia tiene castillo.
- Viaje entre ciudades (10 de plata, el primero gratis), ciudad natal según la raza, forja hasta +10, misiones diarias, incursiones.
- Libro de misiones: de 20 a 36 misiones, en 6 capítulos.
- 7 mods nuevos: muebles, ventanas, techos, lámparas, armas y armaduras, y contraseña al entrar.
- Ciudades protegidas dos veces: modo aventura y terreno reclamado por el equipo `Ciudades`.
- Corregido antes de abrir: `/trigger raza` y `/trigger viaje` sin número elegían Aurelia en vez de abrir el menú.
- Paquete de jugadores con 42 mods y `LEEME.txt` nuevo.

## 26 de diciembre de 2026

- Servidor pasado a NeoForge 1.21.1 con Tensura, magia, misiones, mazmorras, profesiones, gremios, rangos y economía.
- Mundo nuevo `isekai`, plaza con mercaderes, ciudad inicial y zonas seguras.
- Campamentos en mazmorras, `/trigger hogar`, compra de terrenos y casas.
- Mochila en la ranura Back de Curios.
- Paquete de jugadores regenerado: añadido MezzConfig (36 mods) y corregida la carpeta de instalación en `LEEME.txt`.
- Creado este repositorio.

## Ciudades y servicios · instalado

- Se limita la excavación exterior. Paseos, fuente, plantas por bioma y casa propia sin plantilla.
- Reconstrucción individual con comprobación de carga y alternativa para renovar solo comercios y jigsaws.
- Iglesia, alquiler prepago, bóveda, saldo, compraventa, méritos y registro de oficios.
- Guía de grupos y herramienta local para reasignar conflictos a partir del cliente instalado.
- Sin mods nuevos. Validación local, pendiente de consola y juego real.

### Preparación para MCServerHost

- Cuatro encargos por estadísticas de fabricación o encantamiento, logros, panel de emergencia y reaparición tras dormir.
- Cobertura reversible de bloques técnicos y comprobación de catálogos por consola.
- Paquetes reproducibles separados para servidor y cliente, con sumas SHA-256 y guía de instalación para Claude.
- No se han añadido mods ni se ha desplegado en el servidor activo.

### Privacidad y combate · instalada

- Dos habitaciones por ciudad con renovación explícita, cierre al vencer y armario privado por UUID independiente del banco.
- Reforma de posadas existentes sin regenerar ciudades. Reemplaza la planta superior.
- PvP Toggle 1.0.2 para el servidor, configuración bilateral y primera entrada en PvE. Sin cambios de mods en cliente.
- Pruebas de geometría, referencias, contratos de privacidad y verificación SHA-512 del mod. Pendiente de probar en Minecraft.

### Guías de uso

Se simplifica cliente/LEEME.txt con ejemplos y botones del gremio. GUIA-ADMIN.md reúne comprobaciones de consola, mantenimiento y ayuda. Sin cambios en los mods ni en el mundo.
