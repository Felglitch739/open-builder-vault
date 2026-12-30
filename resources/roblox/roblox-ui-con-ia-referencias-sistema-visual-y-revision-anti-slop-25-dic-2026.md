---
category: roblox
reviewed_through: 2026-12-28
status: research
---

# Roblox UI con IA: referencias, sistema visual y revisión anti-slop (25 dic 2026)

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 8 fichas con imágenes</summary>

[CollectionService](../../catalog/roblox/luau.md#ficha-collectionservice) · [Roblox UI Skill](../../catalog/roblox/interfaz.md#ficha-roblox-ui-skill) · [Bloxma](../../catalog/roblox/interfaz.md#ficha-bloxma) · [Porter Buddy](../../catalog/roblox/interfaz.md#ficha-porter-buddy) · [UIScale](../../catalog/roblox/interfaz.md#ficha-uiscale) · [GuiButton.Activated](../../catalog/roblox/interfaz.md#ficha-guibutton-activated) · [9-Slice](../../catalog/roblox/interfaz.md#ficha-9-slice) · [TweenService](../../catalog/roblox/efectos.md#ficha-tweenservice)

</details>
<!-- catalog:end -->

@cuhfilme, 30 sep 2026. Muestra un HUD de simulador con hotbar, moneda, accesos laterales y una tienda de marco ilustrado con productos y CTA de color. Revisé el video visualmente sin audio; no pude confirmar el nombre de una skill del creador. En los comentarios recomiendan reunir capturas de referencias para el agente y se menciona Bloxma. Las siguientes herramientas se verificaron de manera independiente; no atribuirlas todas al reel. [Ver publicación](https://www.instagram.com/reel/Dd7nPHeyPnI/)

[1. Roblox UI Skill (isaiahagi/roblox-ui-skill)](https://github.com/isaiahagi/roblox-ui-skill) — PRIORIDAD ALTA para experimentar. MIT, Codex/Claude, dos skills ($roblox-ui y $roblox-ui-review) que separan construcción y crítica, guías por género incluyendo simuladores, revisión de UI en Studio, catálogo visual/código/proceso, kit Luau y linter Node. Cuidado: README de v0.2.0 advierte que aún no han ejecutado linter, auditoría, kit, ejemplos ni instalador. Revisar archivos antes de ejecutar e instalar sólo en copia/rama con permiso; usar principios y evaluación primero. No confundir con skill de cuhfilme.

[2. Bloxma (Talegates)](https://talegates.io/bloxma/) — editor visual dentro de Studio. Free: lienzo, edición, jerarquía, constraints, auto-layout y vista multidevice; Pro: prototipos, componentes/variantes, estados, motion, linter, iconos y pen. Genera instancias nativas en StarterGui; no obliga a exportar imágenes de toda la interfaz. La página vigente describe Pro de pago único (otras páginas antiguas conservan planes distintos: confirmar antes de pagar). Cuenta individual, una licencia por integrante; el editor consulta plan en su servidor según sus términos. Preview no ejecuta scripts de juego ni reproduce todos los efectos/insets, así que probar en Studio y móvil. No es un MCP ni skill. Puede servir a un diseñador para correcciones visuales, pero con Rojo la fuente de verdad debe quedar en repo, no sólo en un place modificado. No comprar antes de probar Free.

[3. Porter Buddy](https://talegates.io/porter-buddy/) — alternativa gratuita a Framewisp para diseño en Figma. Dos plugins convierten .porter.json a frames, texto, botones, layout nativo y constraints; no requieren API key o login al usar, aunque el autor solicita correo para enviar archivos y Figma requiere su cuenta. Describe transferencia local sin servidor; imágenes temporales requieren asset IDs propios o subir por separado con permiso. No importa prototipos/animaciones ni hace re-sync sobre la UI anterior. No se verificó licencia de código o binario independiente, ni funcionamiento en este equipo. No instalar ni proporcionar correo sin petición.

Complemento ya catalogado: RoDesignerAI/roblox-skills, especialmente roblox-ui-mobile para pantallas, controles y paneles responsive; no instalar un segundo kit por defecto. Elegir uno para implementación + crítica manual o separada. [Ver fuente](https://github.com/RoDesignerAI/roblox-skills)

Workflow para simuladores: (1) recopilar 6–10 capturas públicas autorizadas como inspiración (HUD, colección, tienda, resultado, upgrades) y anotarlas con lo que funciona, sin copiar logotipos/arte/asset IDs/composición exacta; (2) definir una identidad visual propia vinculada al mundo del juego, con una paleta consistente y acento para acciones, con contornos legibles y siluetas originales; (3) preparar tablero de UI a 390×844 y 1280×720 además de móvil horizontal; (4) generar componentes reutilizables de HUD, botón, modal, tarjeta de recompensa, rareza y contador, usando layout/constraints y 9-slice para bordes texturizados sin distorsión; (5) implementar por pantalla, empezando por el primer ciclo y el resultado de la acción principal, no por la tienda; (6) revisar visual y funcionalmente en Studio MCP, teléfono y gamepad, con estados default/press/focus/disabled/empty/loading/error; (7) mantener lógica, economía, odds y servidor autoritativo. No publicar ni subir assets sin permiso.

Prompt reutilizable para Codex: Antes de tocar código, mira las capturas de referencia y el UI actual. Resume patrones y problemas concretos, crea un sistema de tokens propio y una propuesta para la pantalla prioritaria. Conserva funciones y controladores, usa componentes nativos y assets originales/autorizados. Muestra capturas de antes/después en dos dispositivos y prueba inputs, safe area, foco, lectura, scroll y todos los estados reales. Pide una crítica read-only independiente; no marques terminado sin evidencia. Mantén cambios en la rama de trabajo y Rojo como fuente de verdad.

[Documentación Roblox: bordes texturizados escalables con 9-slice.](https://create.roblox.com/docs/ui/9-slice)

[Documentación de posiciones, dimensiones y layout.](https://create.roblox.com/docs/ui/position-and-size)

[Documentación del control con gamepad.](https://create.roblox.com/docs/input/gamepad)

## Framewisp: animar desde el diseño con tags — 28 dic 2026

[Fuente: @phox_dev, reel 21 sep 2026](https://www.instagram.com/reel/DdkCWaDpjIc/). Demuestra una tienda de gamepasses donde sufijos de capa definen efectos sin escribirlos manualmente. [Framewisp](https://framewisp.com/) ya está en el radar; actualizar la evaluación, no duplicar. La documentación confirma que genera LocalScripts: no es literalmente UI sin scripts ni sustituye código de juego.

| Tag ([referencia oficial](https://framewisp.com/docs)) | Comportamiento |
|---|---|
| `_smooth` | Respuesta elástica al hover/presión y sonidos configurables. |
| `_lean` | Inclina un icono al entrar en su botón padre sin capturar clicks. |
| `_jelly` | Oscilación suave, con fases independientes por capa. |
| `_gleam` | Reflejo que atraviesa texto o su silueta. |
| `_fall` | Copias animadas dentro de un escenario recortado. |
| `_close` | Oculta el panel correspondiente. |

- El [sitio oficial](https://framewisp.com/) confirma 15 conversiones/día en Free (hasta 1,000 imágenes por diseño), layout estático/scroll/grid. **Motion y botones son Pro**, USD 5/mes anunciado, con prueba Pro de 7 días sin tarjeta. No comprar, instalar ni iniciar prueba automáticamente. El reel de septiembre anuncia el plugin gratis, no acceso gratuito a todos los efectos.
- [Términos](https://framewisp.com/terms): conversión con servicio externo y autorización de Roblox para subir imágenes; opción de uso de diseños para entrenar IA debe quedar desactivada. No pasar llaves de grupo/Open Cloud o proyectos confidenciales; revisar exportación y permisos. Autolayout/constraints de Figma y algunos efectos no se traducen nativamente; verificar escalado y Play real. No se probó el plugin.
- **Recomendación: técnica reutilizable sin dependencia.** Crear un registro de efectos nativos por tag (p.ej. `MotionPress`, `MotionSelect`, `MotionReveal`) o atributos definidos sobre componentes existentes, no depender de nombres de capas que artistas renombren. [CollectionService](https://create.roblox.com/docs/reference/engine/classes/CollectionService), [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService), [UIScale](https://create.roblox.com/docs/reference/engine/classes/UIScale), [GuiButton.Activated](https://create.roblox.com/docs/reference/engine/classes/GuiButton) para mouse/touch/gamepad. Centralizar cleanup, cancelar el tween anterior, restablecer escala/rotación, pausar fuera de vista y reducir movimiento. No conectar compras/recompensas a hover ni duplicar handlers; estados de éxito sólo después de confirmación del servidor.
- Piloto: 1 botón y 1 tarjeta (presión y retorno, foco para gamepad, feedback de éxito real, clic fallido y navegación). Probar mouse, táctil y gamepad, pantalla pequeña, apertura/cierre repetidos y rendimiento antes de aplicar al resto de la UI; evitar efectos continuos agresivos en tiendas.


[← Índice de categoría](README.md) · [Inicio](../../README.md)
