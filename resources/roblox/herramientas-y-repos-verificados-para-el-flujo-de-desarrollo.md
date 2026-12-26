---
category: roblox
reviewed_through: 2026-12-25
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

[← Índice de categoría](README.md) · [Inicio](../../README.md)
