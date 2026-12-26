---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Roblox UI con IA: referencias, sistema visual y revisión anti-slop (25 dic 2026)

[Fuente: @cuhfilme, 30 sep 2026. Muestra un HUD de simulador con hotbar, moneda, accesos laterales y una tienda de marco ilustrado con productos y CTA de color. Revisé el video visualmente sin audio; no pude confirmar el nombre de una skill del creador. En los comentarios recomiendan reunir capturas de referencias para el agente y se menciona Bloxma. Las siguientes herramientas se verificaron de manera independiente; no atribuirlas todas al reel.](https://www.instagram.com/reel/Dd7nPHeyPnI/)

[1. Roblox UI Skill (isaiahagi/roblox-ui-skill) — PRIORIDAD ALTA para experimentar. MIT, Codex/Claude, dos skills ($roblox-ui y $roblox-ui-review) que separan construcción y crítica, guías por género incluyendo simuladores, revisión de UI en Studio, catálogo visual/código/proceso, kit Luau y linter Node. Cuidado: README de v0.2.0 advierte que aún no han ejecutado linter, auditoría, kit, ejemplos ni instalador. Revisar archivos antes de ejecutar e instalar sólo en copia/rama con permiso; usar principios y evaluación primero. No confundir con skill de cuhfilme.](https://github.com/isaiahagi/roblox-ui-skill)

[2. Bloxma (Talegates) — editor visual dentro de Studio. Free: lienzo, edición, jerarquía, constraints, auto-layout y vista multidevice; Pro: prototipos, componentes/variantes, estados, motion, linter, iconos y pen. Genera instancias nativas en StarterGui; no obliga a exportar imágenes de toda la interfaz. La página vigente describe Pro de pago único (otras páginas antiguas conservan planes distintos: confirmar antes de pagar). Cuenta individual, una licencia por integrante; el editor consulta plan en su servidor según sus términos. Preview no ejecuta scripts de juego ni reproduce todos los efectos/insets, así que probar en Studio y móvil. No es un MCP ni skill. Puede servir a un diseñador para correcciones visuales, pero con Rojo la fuente de verdad debe quedar en repo, no sólo en un place modificado. No comprar antes de probar Free.](https://talegates.io/bloxma/)

[3. Porter Buddy — alternativa gratuita a Framewisp para diseño en Figma. Dos plugins convierten .porter.json a frames, texto, botones, layout nativo y constraints; no requieren API key o login al usar, aunque el autor solicita correo para enviar archivos y Figma requiere su cuenta. Describe transferencia local sin servidor; imágenes temporales requieren asset IDs propios o subir por separado con permiso. No importa prototipos/animaciones ni hace re-sync sobre la UI anterior. No se verificó licencia de código o binario independiente, ni funcionamiento en este equipo. No instalar ni proporcionar correo sin petición.](https://talegates.io/porter-buddy/)

[Complemento ya catalogado: RoDesignerAI/roblox-skills, especialmente roblox-ui-mobile para pantallas, controles y paneles responsive; no instalar un segundo kit por defecto. Elegir uno para implementación + crítica manual o separada.](https://github.com/RoDesignerAI/roblox-skills)

Workflow para simuladores: (1) recopilar 6–10 capturas públicas autorizadas como inspiración (HUD, colección, tienda, resultado, upgrades) y anotarlas con lo que funciona, sin copiar logotipos/arte/asset IDs/composición exacta; (2) definir una identidad visual propia vinculada al mundo del juego, con una paleta consistente y acento para acciones, con contornos legibles y siluetas originales; (3) preparar tablero de UI a 390×844 y 1280×720 además de móvil horizontal; (4) generar componentes reutilizables de HUD, botón, modal, tarjeta de recompensa, rareza y contador, usando layout/constraints y 9-slice para bordes texturizados sin distorsión; (5) implementar por pantalla, empezando por el primer ciclo y el resultado de la acción principal, no por la tienda; (6) revisar visual y funcionalmente en Studio MCP, teléfono y gamepad, con estados default/press/focus/disabled/empty/loading/error; (7) mantener lógica, economía, odds y servidor autoritativo. No publicar ni subir assets sin permiso.

Prompt reutilizable para Codex: Antes de tocar código, mira las capturas de referencia y el UI actual. Resume patrones y problemas concretos, crea un sistema de tokens propio y una propuesta para la pantalla prioritaria. Conserva funciones y controladores, usa componentes nativos y assets originales/autorizados. Muestra capturas de antes/después en dos dispositivos y prueba inputs, safe area, foco, lectura, scroll y todos los estados reales. Pide una crítica read-only independiente; no marques terminado sin evidencia. Mantén cambios en la rama de trabajo y Rojo como fuente de verdad.

[Documentación Roblox: bordes texturizados escalables con 9-slice.](https://create.roblox.com/docs/ui/9-slice)

[Documentación de posiciones, dimensiones y layout.](https://create.roblox.com/docs/ui/position-and-size)

[Documentación del control con gamepad.](https://create.roblox.com/docs/input/gamepad)

[← Índice de categoría](README.md) · [Inicio](../../README.md)
