# Entrega para Claude · Isekai RPG

**Ya instalada el 27 de diciembre de 2026.** Ver ESTADO.md. Quedan por hacer las pruebas con jugadores (pasos 4 a 7 de "Pruebas en orden").

Para el uso diario consulta la [guía del administrador](GUIA-ADMIN.md). Distribuye únicamente la [guía del jugador](cliente/LEEME.txt) y Teclas.html con el paquete de cliente.

El dueño quiere actualizar su servidor MCServerHost conservando el mundo y reconstruir las ocho ciudades por separado. Lee primero AGENTS.md, ESTADO.md, TRASPASO.md y MODS.md. Esta entrega se generó en la nube y está pendiente de instalación y de pruebas en Minecraft. Si careces de acceso al panel, informa de ello. Nunca pidas contraseñas en el chat.

## Qué instalar

- **Servidor** · usa solo [servidor-actualizacion.zip](servidor-actualizacion.zip) en la raíz del servidor. Incluye `isekai2/datapacks/isekai_rpg/` y `isekai2/serverconfig/pvptoggle-server.toml`. Alternativa por SFTP: copia `servidor/datapack/isekai_rpg` a `/isekai2/datapacks/` y `servidor/isekai/serverconfig/pvptoggle-server.toml` a `/isekai2/serverconfig/`. Elige un método.
- **Cliente** · [cliente-cambios.zip](cliente-cambios.zip) incluye la guía y la herramienta local de teclas. Es un complemento para la instalación actual. No contiene los mods.
- **Configuraciones** · conserva las del servidor activo. Compara con los archivos de referencia de `servidor/`. El paquete `mundo.zip` también incluye Simple Login, FTB Ranks y FTB Quests y podría sobrescribir ajustes. Evita instalarlo sobre este mundo.
- **Nuevo requisito de servidor** · [PvP Toggle 1.0.2](https://modrinth.com/mod/advanced-pvp-toggle/version/EgHuVW8o). Conserva las versiones de MODS.md. Los gremios usan FTB Teams, los encargos usan estadísticas vanilla y el comercio usa Magic Coins. Las decoraciones usan bloques existentes. No cambies OP, autenticación ni puertos.

## Antes del despliegue

1. Fija la revisión con `git rev-parse HEAD`. Verifica `sha256sum -c SHA256SUMS`. Para **Files → Download from URL**, sustituye REVISION por el hash completo en `https://raw.githubusercontent.com/septracore/isekai-rpg-datapack/REVISION/servidor-actualizacion.zip`. Usa un nombre nuevo en el panel.
2. Comprueba Java 21, NeoForge 21.1.268, Minecraft 1.21.1 y mundo isekai2. Perfil del plan gratuito: memoria máxima 2816 MB, 10 jugadores, vista 6, simulación 4, distancia de entidades 75 %, funciones con nivel 2 y bloques de comandos desactivados. Verifica que 1 oro equivale a 50 platas, 1 cristal a 50 oros y que /coins pay sigue habilitado. Si hay diferencias, conserva los ajustes privados y revisa la compatibilidad.
3. Confirma que no haya jugadores conectados. Avisa antes de interrumpir el servicio. Detén el servidor y crea una copia fechada de isekai2 completo, config, server.properties y el paquete de cliente. Descarga y verifica que se pueda abrir y que incluya level.dat, region, playerdata, data, serverconfig, el datapack anterior y los datos de equipos. Conserva también los datos de autenticación en privado. Nunca publiques la copia.
4. Trabaja primero en una copia aislada. Guarda el datapack anterior fuera de la carpeta activa y extrae el ZIP del servidor en la raíz con **Decompress**. Comprueba que solo haya un isekai_rpg activo y que pack.mcmeta esté directamente en esa carpeta. No borres el mundo ni el trabajo de los jugadores.

5. Con el servidor detenido ejecuta en la copia de trabajo `python3 herramientas/descargar_pvp.py /tmp/isekai-mods`. Sube el JAR verificado a `/mods/` del servidor por SFTP. En el panel también puedes usar la URL oficial que figura en MODS.md, verificando después su SHA-512. Comprueba que no exista otra versión. No añadas el JAR al cliente ni al repositorio. Mantén `pvp=true`, nivel de funciones 2 y los ajustes del TOML incluido. No abras el servidor sin el mod y la inicialización PvE verificados.
6. Si actualizas desde la versión experimental de habitación compartida con alquileres activos, registra saldos y plazos pendientes en privado y compénsalos antes de migrar. Los alquileres individuales no heredan esos pases. Se conservan las claves anteriores del banco. Al restaurar una copia anterior, aparta también el nuevo JAR si no existía antes.

## Pruebas en orden

1. Arranca, revisa el registro completo y busca errores de funciones, tags, registro de objetos o macros. En consola ejecuta `datapack list enabled` y `function isekai:admin/verificar`. Debe informar 8 paletas y 13 catálogos. Esa prueba solo lee los datos y anuncia el resultado. No ejecutes admin/probar ni admin/guerra en el servidor de jugadores.
2. **Ciudades** · prueba primero Aurelia. Con el dueño como único OP y sin incursión, inspecciona murallas, accesos y explanada sur. La reconstrucción reemplaza edificios, contenedores, terreno y entidades de ciudad. Si hay obras privadas o riesgo de cortar una montaña, conserva esa ciudad, registra las coordenadas en privado y consulta al dueño. Desde el pilar, a menos de 7 bloques, usa una vez `/function isekai:admin/reconstruir`. Si faltan chunks espera y comprueba la carga. No fuerces la ejecución de obra1…8. Revisa puertas, guardias, iglesia, posada, bancos y mercaderes antes de pasar a Karok, Solaris, Forjahonda, Verdalia, Pantanal, Sylvaris y Nivaria.
3. Para conservar edificios, desde el pilar a menos de 5 bloques usa `/function isekai:admin/actualizar` tras comprobar el área de la vieja casa de plantilla. Renueva las ofertas y sustituye sus jigsaws por madera. Para camuflar un bloque técnico visible, párate encima y usa `/function isekai:admin/ocultar`. Para retirar únicamente la cubierta usa `/function isekai:admin/mostrar` desde el mismo sitio. No habilites bloques de comandos. El generador limita excavaciones futuras. Las laderas ya destruidas requieren reparación local o una copia anterior.
4. **Banco** · sigue cliente/LEEME.txt con dos cuentas. Comprueba el acceso antes y después de /login, la separación por jugador, saldo insuficiente, espacio ocupado, ampliación, retirada con mano vacía y persistencia tras reiniciar. Prueba primero piedra y luego copias de arma encantada y mochila con contenido. Comprueba componentes y cantidades. Si se duplica o pierde algo, detén la prueba.
5. **Posada e iglesia** · prueba entrar sin pagar, los tres plazos, rechazo de doble cobro, vencimiento al amanecer, dormir, morir y volver a la iglesia correcta. Cada reserva es exclusiva para una habitación concreta. Para una ciudad ya construida basta reformar la planta alta con `/function isekai:admin/posada` desde recepción. Esta orden reemplaza tabiques, muebles y contenido de la planta superior. Úsala una sola vez tras comprobar la copia y que esté vacía, sin pertenencias privadas. Las ciudades nuevas incluyen la reforma. No reconstruyas toda la ciudad solo para actualizar la posada.
   - Con dos cuentas distintas alquila A y B. Comprueba puertas cerradas, salida y rechazo del intruso incluso por teletransporte. Con una tercera comprueba que no se cobre si está llena.
   - Guarda objetos diferentes en el espacio 1 de cada armario y del banco. Comprueba consultas privadas, renovación, vencimiento, expulsión al reconectar y cambio de huésped. El siguiente inquilino nunca debe recibir el contenido anterior. Vuelve a alquilar y comprueba que recuperas tus objetos. No avances el reloj en producción.
   - **PvP** · prueba dos cuentas nuevas fuera de zonas seguras y en equipos distintos. Ambas deben iniciar en PvE. En PvE/PvE y PvP/PvE bloquea ataques en ambos sentidos. En PvP/PvP permite daño. Repite con espada, arco y magia, después de morir y tras reiniciar. Verifica /pvp off y /pvp status. Si falla, no abras el servidor al público. Los daños indirectos de otros mods requieren prueba propia.
6. **Economía y gremios** · compra y vende en los 13 catálogos, incluido el rey de Aurelia. Comprueba altas, cuatro encargos, cobro único, logros, méritos, misiones y emergencia. Prueba crear, invitar, entrar, expulsar, salir y gestionar aliados entre dos cuentas. Los botones preparan comandos de FTB Teams. Los permisos siguen en FTB Teams y también se pueden usar comandos fuera del gremio. Los méritos no modifican los límites de terrenos de FTB Ranks.
7. **Cliente** · en una instalación limpia con los 47 mods abre Controles, guarda y cierra. Abre Teclas.html, selecciona el options.txt recién generado y revisa los cambios antes de aplicarlos. Verifica en juego mochila B, mapa, trabajos, poderes, hechizos, movimiento y los atajos marcados en rojo. El options.txt del repositorio solo trae gráficos. No publiques opciones que incluyan direcciones o datos privados. Prueba F3 con shaders apagados, distancia 5 o 6, en plaza, viaje y asedio. Objetivo de 30 FPS estables en equipo modesto y 60 en equipo medio. Registra mínimos, equipo y ajustes. Si cae el rendimiento, prueba sin 3D Remix antes de añadir mods.
8. Si las pruebas pasan, repite la instalación y la verificación por ciudad en el servidor, con copia vigente y sin otros jugadores. Integra LEEME.txt manteniendo la dirección privada real y Teclas.html en `/mods/cliente/ISEKAI-RPG/`. Conserva los mods actuales y los perfiles de usuario. Archiva el paquete anterior y vuelve a crear `/mods/cliente/ISEKAI-RPG-jugadores.tar.gz`. Verifica que incluya 47 JAR. Los jugadores actuales pueden conservar sus mods.
9. **Recuperación** · si falla, detén el servidor y conserva el estado fallido por separado. Restaura la copia completa coherente, incluidos datos del mundo, marcadores, almacenamiento del banco y jugadores. Cambiar solo el ZIP no revierte las construcciones ni los saldos. Verifica arranque y acceso antes de reabrir.

Actualiza ESTADO.md y CAMBIOS.md con revisión instalada, ciudades reconstruidas, resultados y pendientes. Distingue pruebas simuladas de pruebas reales. No incluyas datos privados.

## Reproducir la entrega desde la raíz del repositorio

Con Python 3, Pillow y Node.js disponibles:

```sh
bash herramientas/generar.sh
python3 herramientas/verificar_comercio.py
python3 herramientas/verificar_privacidad.py
node herramientas/probar_teclas.js
bash herramientas/empaquetar.sh --solo-zip
python3 herramientas/paquetes.py --verificar
sha256sum -c SHA256SUMS
git diff --check
```
