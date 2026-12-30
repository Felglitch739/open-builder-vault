---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Pipeline para Codex: un efecto a la vez

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

0. Inventario y baseline: abrir una copia del lugar, listar acciones frecuentes (movimiento, interacción, recompensa, compra, upgrade, UI; adaptar a la mecánica real), registrar video corto o capturas iniciales y FPS. Priorizar la acción del core loop que más repite el jugador. No modificar economía/lógica.

1. Mecánica y lectura: pose/estado inicial, acción, resultado y recuperación. 2. Anticipación: 1–2 poses expresivas o un cambio de escala/color; no introducir latencia en inputs. 3. Timing y movimiento: corregir curvas, peso, overshoot y settle; probar sin partículas. 4. VFX principal: flash corto, trayectoria/forma o burst que explique qué ocurrió. 5. VFX secundario: estelas, fragmentos, impacto y persistencia breve sólo cuando aporte. 6. SFX sincronizado: sonido previo, contacto, cierre; ajustar volúmenes y variaciones sutiles. 7. Feedback: HUD y cámara/rumble opcional, reducir shake y destellos; éxito/error inequívocos. 8. Limpieza y QA: volver a idle; eliminar instancias y conexiones, comprobar repetición, capturas antes/después y playtest móvil y multijugador. El servidor sigue siendo autoridad de puntuación, compras y recompensas.

Ejemplo hipotético de recoger una moneda: (a) acercamiento o toque aceptado, (b) moneda hace pop y viaja hacia indicador, (c) destello y pocas partículas, (d) campanilla corta coincidente con confirmación, (e) contador anima al total real, (f) desaparece sin restos. No añadir demora artificial, pantallas de compra engañosas ni flashes excesivos. Priorizar feedback funcional y no intensidad.

Prompt reutilizable: «Audita el juego de Roblox abierto con el Studio MCP en un lugar de prueba. Identifica las 5 interacciones más repetidas y haz una matriz Base → Anticipación → Movimiento → VFX principal → VFX secundario → SFX → feedback → QA. Usa las skills Roblox VFX Animation y/o las especializadas de Scenario/RoDesigner sólo si están disponibles, inspeccionadas y son compatibles. Empieza por la acción principal. Captura antes, implementa y prueba cada capa por separado; si no mejora claridad o sensación, quítala. Crea módulos y plantillas reutilizables y configurables, sincroniza el audio por marcadores/eventos, respeta la autoridad del servidor y el presupuesto móvil. Prueba repetición, rendimiento, input y reducción de motion. Entrega capturas o clips comparables y lista cambios; no publiques, gastes, subas recursos ni cambies la mecánica o economía sin autorización.»

Estado de comprobación: reels vistos y repositorios/documentación oficiales repasados; no instalados ni probados en el proyecto. Antes de instalar, revisar SKILL.md, scripts, hooks, licencias y permisos MCP. Empezaría por KanzeroG para la parte visual y RoDesigner Feel/Audio/Fun Effects para el bucle; recurrir a Scenario cuando se necesite diagnóstico/QA técnico.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
