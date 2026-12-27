# Instrucciones para el asistente

Servidor de Minecraft Isekai RPG (NeoForge 1.21.1). El dueño habla español y no es técnico: responde claro y corto.

1. Lee `ESTADO.md` antes de nada, y `TRASPASO.md` si no conoces el proyecto. No vuelvas a explorar el servidor entero; mira en él solo lo que vayas a cambiar.
2. El servidor real manda. Si un archivo de aquí no coincide con el del servidor, avisa y actualiza este repositorio.
3. En cada cambio, en este orden:
   - aplícalo en el servidor y comprueba que arranca sin errores;
   - si afecta a los jugadores (mods, texturas, shader, config, `LEEME.txt`), actualiza `/mods/cliente/ISEKAI-RPG`
     y vuelve a crear `/mods/cliente/ISEKAI-RPG-jugadores.tar.gz`;
   - actualiza aquí los archivos tocados, `ESTADO.md`, `MODS.md` si cambian mods, y `CAMBIOS.md`.
4. **Este repositorio es público.** Nunca subas contraseñas, claves de SFTP, la dirección del servidor, nombres de jugadores, el mundo ni archivos `.jar`.
5. Solo el dueño puede ser OP.
6. No borres el mundo ni lo construido por jugadores sin confirmarlo con el dueño.
7. Las funciones de ciudades y reglas se generan: edita `herramientas/` y ejecuta `bash herramientas/generar.sh`.

Para instalar la actualización de ciudades y servicios, sigue [INSTALAR-CLAUDE.md](INSTALAR-CLAUDE.md) después de leer el estado y el traspaso.
