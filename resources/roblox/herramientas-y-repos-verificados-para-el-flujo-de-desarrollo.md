---
category: roblox
reviewed_through: 2026-12-27
status: research
---

# Herramientas y repos verificados para el flujo de desarrollo

[Roblox Studio MCP oficial — Prioridad alta si todavía no lo usa. Permite al agente inspeccionar el lugar abierto, leer/editar Luau e instancias y ejecutar playtests sin publicar. Documentación con Codex CLI. Requiere Studio actualizado y MCP local; revisar cambios, usar copia/versionado antes de conectar un juego existente.](https://create.roblox.com/docs/studio/mcp)

[Ripple (littensy/ripple) — Prioridad alta para game feel. Librería MIT de transiciones y springs; soporta UDim2, CFrame, Color3 y más. Disponible vía Wally (Luau) o npm para roblox-ts. Ideal para botones, paneles y feedback de progresión. Si solo se requieren animaciones básicas, TweenService nativo basta.](https://github.com/littensy/ripple)

[TweenService — API nativa de Roblox para interpolar propiedades, paneles y tamaños; no necesita dependencias externas. Empezar con ella antes de incorporar Ripple si las necesidades son pequeñas.](https://create.roblox.com/docs/ui/animation)

[Rojo (rojo-rbx/rojo) — Prioridad media/alta si trabaja con Codex y Git en archivos. Sincroniza scripts y modelos con Studio. MPL-2.0, CLI Windows + plugin de Studio. En un proyecto existente, copia y mapeo primero; no asumir que convierte todas las instancias automáticamente.](https://github.com/rojo-rbx/rojo)

[Rokit (rojo-rbx/rokit) — Complemento opcional, MIT; administra versiones de herramientas como Rojo. Tiene ejecutable de Windows. No sustituye el MCP ni hace falta migrar si ya hay un toolchain funcional.](https://github.com/rojo-rbx/rokit)

[React Luau (Roblox/react-luau) — MIT, port de React 17 para interfaces Roblox. Para equipos con experiencia en React, puede servir para HUD, inventarios y menús complejos y reutilizables. No obligar a reescribir el HUD existente; no es React DOM ni React 19.](https://github.com/Roblox/react-luau)

[ProfileStore (MadStudioRoblox/ProfileStore) — Apache-2.0, módulo de servidor para persistencia de progreso con guardado periódico y bloqueo de sesión. Alternativa actual del mismo autor a ProfileService, que ya no se mantiene. Evaluar si su sistema de guardado no está resuelto; fijar versión, validar recuperación y probar con datos de desarrollo.](https://github.com/MadStudioRoblox/ProfileStore)

Estado: revisión documental y repos originales, no se instalaron ni se ejecutaron herramientas. Prioridad práctica: FTUE + feedback visual primero, persistencia y seguridad antes de publicar, MCP/Rojo según el flujo actual. 

## Toolchain de Claude/Codex para Roblox (27 dic 2026)

[Carrusel @vynnstudiorbx](https://www.tiktok.com/@vynnstudiorbx/photo/7716293755392773398) (parte 2). Cuatro herramientas distintas observadas: Studio MCP, Rojo, Luau LSP y Lune. Las dos primeras ya se documentaron arriba; no reemplazarlas ni reinstalarlas sin motivo.

| Recurso | Función real | Verificación y límite |
|---|---|---|
| [Luau Language Server](https://github.com/JohnnyMorganz/luau-lsp) | Diagnósticos, autocompletado, tipos de Roblox y resolución de require mediante sourcemap Rojo; CLI de análisis en CI, no sólo extensión del editor. | MIT, bins Windows y extensión VS Code/OpenVSX. Configurar plataforma Roblox y sourcemap; comprobar .luaurc actual y definiciones. Detecta ciertos errores de tipo/lint, no verifica lógica, seguridad ni comportamiento real. |
| [Lune](https://github.com/lune-org/lune) | Runtime Luau independiente: ejecutar tests de funciones puras, automatizar tareas y manipular copias de place/model files. | MPL-2.0. [Instalación oficial](https://lune-org.github.io/docs/getting-started/1-installation/), opciones Windows y Rokit. No simula todo Roblox: servicios reales, remotes, UI, física y persistencia necesitan Studio/playtest. |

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

[← Índice de categoría](README.md) · [Inicio](../../README.md)
