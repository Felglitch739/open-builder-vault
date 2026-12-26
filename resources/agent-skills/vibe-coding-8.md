---
category: agent-skills
reviewed_through: 2026-12-25
status: research
---

# Vibe Coding (8)

> Contexto de procedencia: [Fuente: @codehype_ y @harisahmad.ai, carrusel del 10 dic 2026. Revisado 25 dic 2026. El título dice 30, pero cinco diapositivas contienen ocho nombres cada una: 40 en total. El post no enlaza repos individuales; abajo se identifican coincidencias verificadas y alternativas cuando el nombre es ambiguo. No todos son skills autónomos ni compatibles de forma idéntica con Antigravity.](https://www.instagram.com/p/DgxErDzEwzA/)

[Superpowers.skill — obra/superpowers. Prioridad alta. Define requisitos y diseño antes de codificar, divide implementación en tareas, impulsa pruebas y depuración sistemática. Documenta Antigravity, Codex App/CLI y Gemini CLI. Usar en una rama y en un proyecto piloto; no combinar de entrada con otro orquestador completo.](https://github.com/obra/superpowers)

[GetShitDone.skill — GSD Core. Prioridad media-alta para proyectos de software si Superpowers no encaja. El repositorio anterior gsd-build/get-shit-done está archivado y remite a open-gsd/gsd-core, que documenta Codex y Antigravity CLI. Trabaja por especificaciones/fases con contexto persistente y verificación. Usa instalador específico del runtime; revisar scripts y hooks antes de ejecutarlo.](https://github.com/open-gsd/gsd-core)

[WebappTesting, MCPbuilder.skill y SkillCreator.skill — correspondencias: webapp-testing, mcp-builder y skill-creator del repositorio oficial de Anthropic. Webapp-testing verifica flujos con Playwright; mcp-builder guía la creación de servidores MCP; skill-creator crea y mejora instrucciones reutilizables. Revisar herramientas y rutas asumidas por Claude antes de portarlas; Codex ya cuenta con skill-creator propio, no duplicarlo sin necesidad.](https://github.com/anthropics/skills)

[Playwright.skill — nombre ambiguo sin enlace. Alternativa de referencia oficial: skill/documentación de Playwright CLI para automatizar navegadores y pruebas. Elegir WebappTesting o Playwright como base y guardar tests reproducibles para flujos, navegación y accesibilidad.](https://github.com/microsoft/playwright.dev/blob/main/agent-cli/skills.mdx)

[ExpoSkills.skill — expo/skills (oficial). Prioridad alta para apps Expo. Guías de React Native, builds, upgrades, EAS y depuración; el README contempla Codex y Antigravity. EAS y otros servicios pueden requerir cuenta o costes.](https://github.com/expo/skills)

[iOSsimulator.skill — coincidencia probable: conorluddy/ios-simulator-skill. Automatiza compilación y pruebas en Xcode. Requiere Mac y Xcode para simulador de Apple: prioridad baja en Windows. Preferir pruebas en Android real o una Mac autorizada si llega a necesitarlas.](https://github.com/conorluddy/ios-simulator-skill)

[← Índice de categoría](README.md) · [Inicio](../../README.md)
