---
category: ui-ux
reviewed_through: 2026-12-25
status: research
---

# Recetas de grid, navegación y vocabulario de efectos

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [Ariakit Recipes – Navigation](../../catalog/ui-ux/prototipo.md#ficha-ariakit-recipes-navigation)
<!-- catalog:end -->

## Grid responsive

Referencia histórica [@ux_dose](https://vt.tiktok.com/ZSpTDVrG5/), no reobservada en esta revisión. Punto de partida, no regla universal: móvil 4 columnas (margen/gutter 16), tablet 8 (32/24), escritorio 12 (contenedor con máximo y gutter 24). Validar flujo, contenido, accesibilidad y anchuras reales. Una tabla densa o una pantalla de juego pueden requerir otro grid.

## Navegación accesible con motion

[Ariakit Recipes – Navigation](https://preview.ariakit.com/react/recipes/navigation/) verifica recetas con indicadores smooth, rail y diagonal, marcadores, jerarquías y TOC. Fuente histórica: [reel @ariakitjs](https://www.instagram.com/reel/DgGo9CTiYUJ/).
- Edge bar: marca del elemento activo.
- Rail/smooth guide: relación visual entre secciones.
- Marcador punteado/numerado, checklist o anillo: sólo cuando comunica progresión.
- Disclosure: expandir grupos semánticos y poder cerrarlos por teclado.
- Table of contents: indicador sincronizado con sección visible; conservar links nativos y foco.

Escoger uno según la arquitectura de información; no imponer los nueve.

## Vocabulario de motion web (referencia histórica, no paquetes)

[Reel @saint_tre](https://www.instagram.com/reel/DgtjYi6hA8w/) del catálogo original, no reinspeccionado ahora. Los términos funcionan como brief creativo, no nombres de librerías: glass shatter (fragmentos), silk page (pliegue suave), flashlight mode (luz focal), pour scroll (fluido), pond ripple (onda), photo trail (rastros visuales), sunset scroll (cambio cromático), follow text (orientación), book flip (página) y liquid glass (refracción).

Usar sólo si aporta narrativa o feedback; prototipar una versión estática primero. Respetar rendimiento, lectura, accesibilidad, scroll y reduced motion; no aplicar a un dashboard de operación por estética.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
