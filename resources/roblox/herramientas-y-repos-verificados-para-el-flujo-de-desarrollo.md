---
category: roblox
reviewed_through: 2026-12-27
status: research
---

# Herramientas y repos verificados para el flujo de desarrollo

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 26 fichas con imágenes</summary>

[Roblox Studio MCP oficial](../../catalog/roblox/studio.md#ficha-roblox-studio-mcp-oficial) · [Roblox Studio Agent Plugin](../../catalog/roblox/studio.md#ficha-roblox-studio-agent-plugin) · [Rojo](../../catalog/roblox/studio.md#ficha-rojo) · [Rokit](../../catalog/roblox/studio.md#ficha-rokit) · [Luau Language Server](../../catalog/roblox/studio.md#ficha-luau-language-server) · [Lune](../../catalog/roblox/studio.md#ficha-lune) · [Roblox Game Boilerplate](../../catalog/roblox/studio.md#ficha-roblox-game-boilerplate) · [Wally](../../catalog/roblox/studio.md#ficha-wally) · [ProfileStore](../../catalog/roblox/luau.md#ficha-profilestore) · [Selene](../../catalog/roblox/luau.md#ficha-selene) · [StyLua](../../catalog/roblox/luau.md#ficha-stylua) · [Blink](../../catalog/roblox/luau.md#ficha-blink) · [ivar-anon · roblox-dev](../../catalog/roblox/agentes.md#ficha-ivar-anon-roblox-dev) · [benhelland · roblox-claude-skills](../../catalog/roblox/agentes.md#ficha-benhelland-roblox-claude-skills) · [ShiroKSH · skills](../../catalog/roblox/agentes.md#ficha-shiroksh-skills) · [Roblox Dev Skill](../../catalog/roblox/agentes.md#ficha-roblox-dev-skill) · [Roblox Agent Skills](../../catalog/roblox/agentes.md#ficha-roblox-agent-skills) · [Roblox Brain (TabooHarmony)](../../catalog/roblox/agentes.md#ficha-roblox-brain-tabooharmony) · [Roblox Brain (AkitoDevs)](../../catalog/roblox/agentes.md#ficha-roblox-brain-akitodevs) · [Graphify](../../catalog/roblox/asistentes.md#ficha-graphify) · [Agent Skills](../../catalog/roblox/asistentes.md#ficha-agent-skills) · [Skill Creator de Anthropic](../../catalog/roblox/asistentes.md#ficha-skill-creator-de-anthropic) · [Blender MCP](../../catalog/roblox/modelar.md#ficha-blender-mcp) · [React Luau](../../catalog/roblox/interfaz.md#ficha-react-luau) · [Fusion](../../catalog/roblox/interfaz.md#ficha-fusion) · [Ripple](../../catalog/roblox/efectos.md#ficha-ripple)

</details>
<!-- catalog:end -->

[Roblox Studio MCP oficial](https://create.roblox.com/docs/studio/mcp) — Prioridad alta si todavía no lo usa. Permite al agente inspeccionar el lugar abierto, leer/editar Luau e instancias y ejecutar playtests sin publicar. Documentación con Codex CLI. Requiere Studio actualizado y MCP local; revisar cambios, usar copia/versionado antes de conectar un juego existente.

[Ripple (littensy/ripple)](https://github.com/littensy/ripple) — Prioridad alta para game feel. Librería MIT de transiciones y springs; soporta UDim2, CFrame, Color3 y más. Disponible vía Wally (Luau) o npm para roblox-ts. Ideal para botones, paneles y feedback de progresión. Si solo se requieren animaciones básicas, TweenService nativo basta.

[TweenService](https://create.roblox.com/docs/ui/animation) — API nativa de Roblox para interpolar propiedades, paneles y tamaños; no necesita dependencias externas. Empezar con ella antes de incorporar Ripple si las necesidades son pequeñas.

[Rojo (rojo-rbx/rojo)](https://github.com/rojo-rbx/rojo) — Prioridad media/alta si trabaja con Codex y Git en archivos. Sincroniza scripts y modelos con Studio. MPL-2.0, CLI Windows + plugin de Studio. En un proyecto existente, copia y mapeo primero; no asumir que convierte todas las instancias automáticamente.

[Rokit (rojo-rbx/rokit)](https://github.com/rojo-rbx/rokit) — Complemento opcional, MIT; administra versiones de herramientas como Rojo. Tiene ejecutable de Windows. No sustituye el MCP ni hace falta migrar si ya hay un toolchain funcional.

[React Luau (Roblox/react-luau)](https://github.com/Roblox/react-luau) — MIT, port de React 17 para interfaces Roblox. Para equipos con experiencia en React, puede servir para HUD, inventarios y menús complejos y reutilizables. No obligar a reescribir el HUD existente; no es React DOM ni React 19.

[ProfileStore (MadStudioRoblox/ProfileStore)](https://github.com/MadStudioRoblox/ProfileStore) — Apache-2.0, módulo de servidor para persistencia de progreso con guardado periódico y bloqueo de sesión. Alternativa actual del mismo autor a ProfileService, que ya no se mantiene. Evaluar si su sistema de guardado no está resuelto; fijar versión, validar recuperación y probar con datos de desarrollo.

Estado: revisión documental y repos originales, no se instalaron ni se ejecutaron herramientas. Prioridad práctica: FTUE + feedback visual primero, persistencia y seguridad antes de publicar, MCP/Rojo según el flujo actual. 

## Toolchain de Claude/Codex para Roblox (27 dic 2026)

[Carrusel @vynnstudiorbx](https://www.tiktok.com/@vynnstudiorbx/photo/7716293755392773398) (parte 2). Cuatro herramientas distintas observadas: Studio MCP, Rojo, Luau LSP y Lune. Las dos primeras ya se documentaron arriba; no reemplazarlas ni reinstalarlas sin motivo.

### [Luau Language Server](https://github.com/JohnnyMorganz/luau-lsp) · [Ficha](../../catalog/roblox/studio.md#ficha-luau-language-server)

**Función real** · Diagnósticos, autocompletado, tipos de Roblox y resolución de require mediante sourcemap Rojo; CLI de análisis en CI, no sólo extensión del editor.

**Verificación y límite** · MIT, bins Windows y extensión VS Code/OpenVSX. Configurar plataforma Roblox y sourcemap; comprobar .luaurc actual y definiciones. Detecta ciertos errores de tipo/lint, no verifica lógica, seguridad ni comportamiento real.

### [Lune](https://github.com/lune-org/lune) · [Ficha](../../catalog/roblox/studio.md#ficha-lune)

**Función real** · Runtime Luau independiente: ejecutar tests de funciones puras, automatizar tareas y manipular copias de place/model files.

**Verificación y límite** · MPL-2.0. [Instalación oficial](https://lune-org.github.io/docs/getting-started/1-installation/), opciones Windows y Rokit. No simula todo Roblox: servicios reales, remotes, UI, física y persistencia necesitan Studio/playtest.

**Prueba incremental:** ejecutar `git status --short`, `rojo --version`, `luau-lsp --version`, `lune --version` (si existen), inspeccionar manifiesto de herramientas y configuración; no instalar automáticamente. Si hay Rojo y falta mapa, verificar ruta del .project.json y generar `rojo sourcemap default.project.json --output sourcemap.json` (si coincide con la estructura). Configurar las definiciones Roblox y probar `luau-lsp analyze --help`; usar la sintaxis de su versión para análisis de archivos, corregir advertencias reales sin migración masiva a strict. Para Lune fijar versión en gestor actual o binario revisado, escribir tests puros de módulos sin dependencia de DataModel o mock explícito, ejecutar `lune run tests/smoke.luau` cuando exista ese archivo. No editar places de producción por script, usar copias. Volver a Studio MCP para verificar integraciones, logs, móvil y dos clientes. Una prueba de Lune verde no valida todo un juego.

[Configuración de sourcemaps y editores](https://github.com/JohnnyMorganz/luau-lsp/blob/main/editors/README.md), [comandos Lune](https://lune-org.github.io/docs/getting-started/2-command-line-usage/), [MCP oficial Roblox](https://create.roblox.com/docs/studio/mcp).

## Optimizar Claude para Roblox Studio (27 dic 2026)

Fuente: [@lihfolk — Optimize Claude for Roblox Studio pt. 1](https://www.tiktok.com/@lihfolk/video/7691853598929603853). El resumen visible enumera Agent Skills, Ponytail, Graphify, Roblox Dev, Roblox Claude Skills, Roblox Studio Skill, Studio MCP, Skill Creator, Superpowers y Blender MCP. Revisión de documentación/repositorios, no instalación ni ejecución. El documento de Discord no se consultó; los repos originales son preferibles.

| Recurso | Función y evaluación |
|---|---|
| [ivar-anon/roblox-dev](https://github.com/ivar-anon/roblox-dev) | **Prioridad alta de evaluación, MIT.** Plugin Claude Code y siete skills de conocimiento compatibles con Codex: diseño de remotes validados, guardado seguro, rendimiento, tipos Luau, arquitectura, UI y testing. Además tiene comandos de generación y revisión propios de Claude. Consultar `roblox-security`, `roblox-datastores`, `roblox-performance`, `roblox-ui`, `roblox-testing` selectivamente; no ejecutar setup/new-system sobre un juego existente sin revisar el diff. No introducir remotes de QA en producción. |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT; Claude Code/Codex y otros agentes. Promueve soluciones pequeñas, reutilización y evitar abstracciones prematuras. Ahorro anunciado por el autor no es garantía. No omitir validación, accesibilidad, seguridad, pruebas ni tratamiento de errores; revisar hooks y usarlo bajo demanda si compite con instrucciones existentes. |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Apache-2.0 y MIT según archivos de licencia del repo. Grafo consultable de símbolos, dependencias y documentación; útil para entender repos grandes. El análisis AST de código puede ejecutarse localmente, mientras que el modo semántico de docs/medios puede usar un modelo; el producto hospedado y su MCP remoto son distintos. Luau no aparece explícitamente en el README revisado: validar .luau, require(script.Parent), mapeo Rojo y conexiones de remotes con una pequeña muestra antes de adoptarlo. No fiarse de inferencias ni prometer ahorro. No enviar código privado o datos a servicio hospedado; excluir .env, datos de usuarios, secretos, binarios y caches; mantener el grafo local/privado y probar sin hooks globales. El CLI admite `GRAPHIFY_BACKEND=none` para desactivar backends LLM. |
| [benhelland/roblox-claude-skills](https://github.com/benhelland/roblox-claude-skills) | Nueve skills para Rojo, lint, API, scaffolding, UI, construcción de escenas y debugging. README usa Aftman, Selene/StyLua y un MCP comunitario distinto de Studio MCP oficial; licencia no verificada. **HOLD** para instalación/redistribución: referencias útiles, pero adaptar las ideas a toolchain existente y comprobar licencia y herramientas. |
| [ShiroKSH/skills](https://github.com/ShiroKSH/skills) | MIT, Claude/Codex; skill de construcción de mapas y puente MCP local (Node 20+, Studio actualizado, plugin .rbxm). Inspección→borrador de escena→construcción→validación→playtest, Undo y zona de borradores. No es obligatorio si Studio MCP oficial ya cubre el trabajo. No activar dos puentes que editen el mismo place; si se necesita SceneSpec, revisar plugin y fijar versión, usar copia de prueba. |
| [Agent Skills](https://code.claude.com/docs/en/skills) y [Skill Creator de Anthropic](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/README.md) | La primera es la capacidad de leer instrucciones reutilizables, la segunda ayuda a diseñar y evaluar nuevas skills; no es un MCP. Crear una skill propia de QA o game feel sólo cuando se repita el flujo; probarla con y sin skill. |
| [Superpowers](https://github.com/obra/superpowers) | Ya en el radar. Metodología de planificación, depuración, TDD y revisión; usar para cambios complejos, no generar procesos costosos para ajustes triviales. |
| [Roblox Studio MCP oficial](https://create.roblox.com/docs/studio/mcp) y [plugin oficial](https://github.com/Roblox/roblox-studio-agent-plugin) | Ya documentado; preferir la integración oficial para editar/inspeccionar y probar Studio. |
| [Blender MCP comunitario](https://github.com/ahujasid/mcp-for-blender) | Ya en el radar; referencia de integración para modelado. Probar con copia .blend, crear geometría original y verificar exportación/importación; no asumir que las integraciones externas sean gratis o locales. |

**Orden recomendado:** inventario de skills/plugins y herramientas existentes → elegir 1 skill de Luau según tarea → inspeccionar el código y relación cliente/servidor actual → implementar cambios pequeños en Git/Rojo → validar por tipos/tests y Studio MCP → considerar Graphify en una muestra sin datos sensibles si repetidamente cuesta entender el repo; Ponytail sólo si el agente sobredimensiona soluciones. Un plugin puede añadir herramientas ejecutables y hooks además de instrucciones: verificar fuente, versión, permisos y alcance antes de autorizar. No instalar los nueve recursos simultáneamente.

## 14 herramientas de Roblox y Claude Code (27 dic 2026)

[Reel de @nick_saraev, 25 dic](https://www.instagram.com/reel/DhZZCbjBw92/). Se identificaron los 14 nombres en el texto y la tarjeta final del video: Studio MCP, Game Boilerplate, Roblox Dev Skill, Rojo, ProfileStore; Agent Skills, Roblox Brain, Selene, StyLua, Luau LSP, Fusion, Wally, Rokit y Blink. No se pidieron los enlaces por comentario/DM; donde no aparece propietario, los repos compatibles son candidatos, no identificación inequívoca del enlace que entregaría el autor. No hay obligación de instalar los 14.

| Recurso | Evaluación y compatibilidad |
|---|---|
| [Studio MCP](https://create.roblox.com/docs/studio/mcp), [Rojo](https://github.com/rojo-rbx/rojo), [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore), [Luau LSP](https://github.com/JohnnyMorganz/luau-lsp) y [Rokit](https://github.com/rojo-rbx/rokit) | Ya documentados arriba. ProfileStore ayuda con sesiones y guardado, no elimina por sí solo duplicación ni explotación: servidor autoritativo, transacciones idempotentes, pruebas de recuperación y cierre de sesión. |
| Game Boilerplate: [frrazer/roblox-game-boilerplate](https://github.com/frrazer/roblox-game-boilerplate) (candidato) | Unlicense para plantilla, dependencias vendored bajo sus licencias. Rojo, Wally, Packet, ProfileStore, Luau strict y documentación para agentes. Útil como referencia de proyecto nuevo, nunca reemplazar un juego funcional. Revisar scripts de instalación y versiones; no ejecutar por defecto. |
| Roblox Dev Skill: [MSayib/roblox-dev-skill](https://github.com/MSayib/roblox-dev-skill) (candidato consistente con las pruebas mencionadas) | MIT, Claude Code/Codex/Antigravity. Referencias de API, Luau strict, arquitectura, servidor, UI, rendimiento, Studio MCP. [Changelog y pruebas del mantenedor](https://github.com/MSayib/roblox-dev-skill/blob/master/CHANGELOG.md) describen contrastes con API dump, análisis de tipos y ejecución de ejemplos en Studio; evidencia del autor, no prueba independiente ni garantía de cada proyecto. Preferir copia/skill previamente revisada frente a ejecutar instaladores remotos sin inspección. |
| Agent Skills: [afrxo/roblox-agent-skills](https://github.com/afrxo/roblox-agent-skills) (candidato) | MIT, instrucciones reutilizables Luau, Rojo, UI y convenciones. No se confirma que sea el repositorio exacto del reel; no es necesario combinarlo con roblox-dev u otros packs que duplican contenido. |
| Roblox Brain: [TabooHarmony/roblox-brain](https://github.com/TabooHarmony/roblox-brain) (candidato) | MIT, guías específicas de Studio, Lua/Luau, remotes, datos y UI; carga selectiva por tema. Existe otro [AkitoDevs/roblox-brain](https://github.com/AkitoDevs/roblox-brain) con nombre idéntico y compartición de tips activada por defecto según README. No autorizar transmisión de aprendizajes/código privado; preferir la versión de guías estáticas y leer las políticas antes de instalar. |
| [Selene](https://github.com/Kampfkarren/selene) | MPL-2.0; lint estático Lua/Luau con configuración Roblox, detectar problemas como globales o variables no usadas. Complementa LSP; conservar configuración actual, correr sobre archivos modificados y revisar falsos positivos. |
| [StyLua](https://github.com/JohnnyMorganz/StyLua) | MPL-2.0; formateador Lua/Luau, soporte Windows. Usar modo de comprobación `stylua --check <rutas>` con versión/configuración existentes. Formato no equivale a calidad lógica; evitar reformatear todo el repo en un PR de feature. |
| [Fusion](https://github.com/dphfox/Fusion) | MIT, librería reactiva Luau para sincronizar estado e interfaces con componentes, computados y animaciones. Útil en HUD/inventario/tienda cuando existe suficiente complejidad. No mezclar dos frameworks de UI sin una frontera clara, ni migrar de React Luau o UI nativa sólo por moda; fijar versión y probar touch/gamepad/cleanup. |
| [Wally](https://github.com/UpliftGames/wally) | MPL-2.0; gestor de dependencias Luau, manifiesto `wally.toml` y lock, no sustituye Rojo/Rokit. Licencias de cada paquete son independientes. Fijar versiones y revisar dependencias, no instalar paquetes no necesarios. |
| [Blink](https://github.com/1Axen/blink) | MIT (algunos iconos CC BY 4.0), genera red binaria tipada desde esquema IDL. Sólo si medición real de tráfico/CPU justifica migración; pruebas de compatibilidad, permisos y validación de reglas de negocio en servidor siguen siendo esenciales. No confundir compresión con seguridad. |

**Adopción incremental:** (1) revisar Git/Rojo/Studio ya operativos y manifiestos; (2) añadir, si faltan y hay autorización, LSP/Selene y StyLua con comprobaciones sin modificar código; (3) elegir una skill Roblox con fuentes actualizadas, usar casos de prueba para verificar; (4) si se necesitan dependencias, Wally/Rokit manteniendo el toolchain actual; (5) sólo considerar Fusion o Blink después de una necesidad medida. Boilerplates para nuevos proyectos o consulta, no para migraciones. Antes de publicar, playtest en móvil y con dos clientes, probar persistencia en datos aislados y comprobar autoridad de servidor. No se descargó/instaló ni ejecutó ningún repo.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
