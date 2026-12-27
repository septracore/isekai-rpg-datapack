# Mods de Isekai RPG

NeoForge 21.1.268 · Minecraft 1.21.1 · Java 21. Servidor: 42 mods actuales, 43 tras esta entrega. Jugadores: 47 (se excluyen Simple Login y PvP Toggle, se suman 6 de cliente).

Los `.jar` no están en este repositorio: pesan mucho y son de sus autores. Se copian del panel del servidor
(`/mods` y `/mods/cliente/ISEKAI-RPG/mods`). Las versiones de cliente y servidor deben ser idénticas.

| Para qué | Archivo |
|---|---|
| Base isekai: razas, poderes, criaturas | `tensura-neoforge-2.0.1.5.jar` |
| Requisitos de Tensura | `manascore-neoforge-4.0.0.2.jar`, `geckolib-neoforge-1.21.1-4.9.6.jar`, `SmartBrainLib-neoforge-1.21.1-1.16.11.jar`, `TerraBlender-neoforge-1.21.1-4.1.0.8.jar`, `architectury-13.0.12-neoforge.jar` |
| Magia | `irons_spellbooks-1.21.1-3.16.5.jar`, `irons_lib-1.21.1-2.5.0.jar`, `player-animation-lib-forge-2.0.4+1.21.1.jar`, `curios-neoforge-9.6.1-1.21.1.jar` |
| Une Tensura con la magia | `tensura_iron_spells-neoforge-2.0.0.0.jar` |
| Profesiones (Jobs+) | `jobsplus-neoforge-9.2.1.jar`, `arc-neoforge-9.2.0.jar`, `uilib-neoforge-9.1.0.jar`, `yamlconfig-neoforge-9.1.0.jar`, `itemrestrictions-neoforge-9.1.0.jar`, `knot-neoforge-core-9.2.1.jar` |
| Misiones, gremios, rangos, terrenos | `ftb-quests-neoforge-2101.1.42.jar`, `ftb-teams-neoforge-2101.1.12.jar`, `ftb-ranks-neoforge-2101.1.5.jar`, `ftb-chunks-neoforge-2101.1.25.jar`, `ftb-library-neoforge-2101.1.41.jar` |
| Economía | `magic_coins-1.2.1.jar`, `sg_economy-1.1.1.jar` |
| Mazmorras | `DungeonsArise-1.21.1-2.1.68-release.jar`, `YungsBetterDungeons-1.21.1-NeoForge-5.1.4.jar`, `YungsApi-1.21.1-NeoForge-5.1.9.jar` |
| Mochilas | `sophisticatedbackpacks-1.21.1-3.26.27.2292.jar`, `sophisticatedcore-1.21.1-1.5.53.2551.jar` |
| Bodegas y cofres mejorables | `sophisticatedstorage-1.21.1-1.6.32.2295.jar` |
| Basurero en el inventario | `trashslot-neoforge-1.21.1-21.1.11.jar`, `balm-neoforge-1.21.1-21.0.66.jar` |
| Guardias que pelean | `guardvillagers-2.4.14-1.21.1.jar` |
| Construcción y decoración | `mcw-furniture-3.4.1-mc1.21.1neoforge.jar`, `mcw-mcwwindows-2.4.2-mc1.21.1neoforge.jar`, `mcw-roofs-2.3.2-mc1.21.1neoforge.jar`, `mcw-lights-1.1.5-mc1.21.1neoforge.jar` |
| Armas y armaduras | `epic-knights-1.21.1-neoforge-10.17.jar` (id `magistuarmory`), `cloth-config-15.0.166-neoforge.jar` |
| **Solo servidor**: contraseña al entrar | `SimpleLogin-NeoForge-1.17.0.jar` |
| Rendimiento | `ferritecore-7.0.3-neoforge.jar`, `modernfix-neoforge-5.28.0-mc1.21.1.jar` |
| **Solo cliente** | `sodium-neoforge-0.6.13+mc1.21.1.jar`, `iris-neoforge-1.8.12+mc1.21.1.jar`, `entityculling-neoforge-1.12.3-mc1.21.1.jar`, `jei-1.21.1-neoforge-19.76.1.484.jar`, `mezz_config-1.21.1-neoforge-0.7.6-standalone.jar` (lo exige JEI), `nemos-inventory-sorting-NeoForge-1.21.1-1.8.2.1.jar` (ordenar inventario y cofres) |

Shader: `MakeUp-UltraFast-9.6a.zip` (viene apagado). Texturas: `Faithful-32x-1.21.1.zip` y encima `3D-Remix-1.6.3.zip` (antes Excalibur, retirado).

## Nuevo mod para el servidor · pendiente de instalar

[PvP Toggle 1.0.2](https://modrinth.com/mod/advanced-pvp-toggle/version/EgHuVW8o) · [JAR oficial](https://cdn.modrinth.com/data/HmdQM9Au/versions/EgHuVW8o/pvptoggle-1.0.2.jar) · 2 629 155 bytes.
Minecraft 1.21.1 y NeoForge 21.1.x. Sin dependencias obligatorias adicionales en servidor. Se usan comandos, sin interfaz opcional. No hace falta instalar nada en los clientes.

SHA-512 oficial verificado durante la preparación:

`6d8b3f30cd6029b0d55b635dc6cab7634bb83342f67ea13d204c0ccfe2ed8768ee90d3480abfaaa5dee19a620f7b0958e9aaaee10246ea7cdd498febe567977a`

El mod por sí solo arranca con PvP permitido. El datapack aplica `pvpadmin forceoff` a cada jugador sin la marca de inicialización y solo lo marca cuando el comando tiene éxito. No elimina la elección posterior. Conservar juntos los datos del mod, las etiquetas de jugadores y el mundo al restaurar. El archivo pvptoggle-server.toml configura protección mutua y salida inmediata.
