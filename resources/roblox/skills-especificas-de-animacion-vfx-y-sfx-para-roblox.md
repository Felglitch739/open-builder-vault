---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Skills específicas de animación, VFX y SFX para Roblox

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 8 fichas con imágenes</summary>

[Scenario Roblox](../../catalog/roblox/asistentes.md#ficha-scenario-roblox) · [RoDesigner](../../catalog/roblox/asistentes.md#ficha-rodesigner) · [Animation Events](../../catalog/roblox/modelar.md#ficha-animation-events) · [Scenario Animation](../../catalog/roblox/modelar.md#ficha-scenario-animation) · [Roblox VFX Animation](../../catalog/roblox/efectos.md#ficha-roblox-vfx-animation) · [Cinematic UI VFX](../../catalog/roblox/efectos.md#ficha-cinematic-ui-vfx) · [Scenario VFX Audio](../../catalog/roblox/efectos.md#ficha-scenario-vfx-audio) · [Audio Assets](../../catalog/roblox/sonido.md#ficha-audio-assets)

</details>
<!-- catalog:end -->

[1. Roblox VFX Animation (KanzeroG)](https://github.com/KanzeroG/roblox-vfx-animation) — PRIORIDAD ALTA. MIT; README documenta Codex CLI/Windows, Node 18+, Studio MCP y revisión con capturas. Incluye animaciones de rigs y efectos; PhotoCraft opcional para flipbooks en capas, Blender opcional. El crítico externo usa cuota y puede enviar clips; omitirlo por defecto. Probar en copia local. No se ejecutó.

[2. Scenario Roblox Expert + Animation + VFX Audio](https://github.com/scenario-labs/skills/tree/main/skills/game-engines/roblox) — ALTA. MIT; skills especializadas con guías, snippets, revisión visual por tiempo y chequeos de grafos de audio. El autor reporta 23 pruebas de animación y 17 de VFX/audio en Studio 0.743 (macOS, no Windows); confirmar localmente. La skill base es requisito; no requiere comprar audio para implementar sonido existente.

[3. RoDesigner Roblox Skills](https://github.com/RoDesignerAI/roblox-skills) — ALTA para un juego sencillo de bucle repetitivo; 27 skills MIT. Seleccionar roblox-feel-audio-vfx, roblox-audio, roblox-fun-effects y roblox-character-motion, más roblox-ui-mobile si aplica. El repo documenta Codex, aunque sus pruebas principales son con Claude Code; el MCP comercial adicional no es indispensable para usar las guías. No instalar todo ni mezclar orquestadores.

[4. Cinematic UI VFX (nipanop)](https://github.com/nipanop/Cinematic-UI-skill) — OPCIONAL. Skill para paneles, reveals y transiciones de recompensa, seis presets de coreografía con tiempos y referencias; no es runtime listo. Repositorio pequeño sin licencia explícita visible: estudiar conceptos, no copiar archivos ni instalar para uso comercial hasta aclarar permiso.

5. SFX sin comprar herramientas: Creator Store de Roblox (audio de uso autorizado para Roblox), o SFX propios importados con permisos adecuados; FFmpeg sirve para recortar/suavizar/normalizar audio; Earshot para revisar niveles. Empezar con el audio existente, evitar copiar sonidos reconocibles de otros juegos, verificar disponibilidad y derechos. No inventar IDs. [Ver fuente](https://create.roblox.com/docs/audio/assets)

6. Herramientas nativas: Animation Editor para poses R6/R15 y markers; TweenService o Ripple (ya catalogado) para UI y objetos; ParticleEmitter:Emit, Beam, Trail, Highlight y meshes para efectos; elegir escala, textura y lifetime; reutilizar plantillas. GetMarkerReachedSignal sincroniza SFX/VFX con el contacto sin sleeps arbitrarios. AudioPlayer/Wire o Sound según stack actual. [Ver fuente](https://create.roblox.com/docs/animation/events)

[← Índice de categoría](README.md) · [Inicio](../../README.md)
