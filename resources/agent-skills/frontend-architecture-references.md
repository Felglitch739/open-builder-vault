---
category: agent-skills
reviewed_through: 2026-12-25
status: research
---

# Arquitectura frontend y fuentes para aprender del código

| Recurso | Qué aporta | Recomendación |
|---|---|---|
| [Bulletproof React](https://github.com/alan2207/bulletproof-react) | Ejemplo de organización React por features, capas y pruebas. | Referencia, no migración obligatoria de un proyecto existente. |
| [Patterns.dev](https://www.patterns.dev/) | Patrones JS, rendering, rendimiento y frameworks. | Fuente técnica; también [skills del proyecto](https://github.com/PatternsDev/skills). |
| [Laws of UX](https://lawsofux.com/) | Heurísticas de interacción y carga cognitiva. | Aplicar por problema, validar con usuarios; no tratar como ley matemática. |
| [Radix Primitives](https://www.radix-ui.com/primitives) | Primitivas React headless, foco, teclado y WAI-ARIA. | Base de sistema de diseño, separar semántica de estilo. |
| [Refactoring UI](https://refactoringui.com/) | Libro/referencia para jerarquía, color y espaciado. | Recurso de pago con extractos; probar material disponible antes de adquirir. |
| [Pele](https://pele.run/) | Render de diagramas Mermaid como SVG con temas CSS. | Adecuado para arquitectura, docs y componentes de diagrama; validar output y licencia. |
| [screen-relay](https://github.com/vercel-labs/screen-relay) | Streaming y control de escritorio de baja latencia para agentes. | Experimental según origen; permisos de alto impacto, limitar superficie, localhost y sesión de prueba. Nunca exponer escritorios o credenciales a terceros. |
| [Refero Styles](https://styles.refero.design/) | Referencias de productos convertidas a DESIGN.md legible por agentes. | Inspiración de tokens/estructura; adaptar a una identidad original, no clonar marca. |

## Código de productos móviles como referencia (no kits React)

- [Flow](https://github.com/Flow-Tube/Flow): Jetpack Compose, Material 3, navegación y estados; GPL-3.0. Estudiar arquitectura, no copiar código a un producto cerrado ni usarlo para obtener contenido sin autorización.
- [GoCycling](https://github.com/AnthonyH93/GoCycling): SwiftUI, Core Location, MapKit, Core Data; entender flujos de tracking y persistencia; comprobar permiso/licencia de reutilización.
- [Swift Pieces](https://github.com/Saivion/SwiftPieces): componentes SwiftUI con motion/haptics y estados, documentación de integración. Es nativo iOS, no React web; comprobar licencia.
- [Quadrim](https://github.com/evermeer/Quadrim): juego 3D con cubo 4×4×4 y documentación de decisiones asistidas por agente; estudiar la trazabilidad, no reutilizar assets/código sin revisar licencia.

Fuente histórica: [carrusel de apps](https://www.instagram.com/p/DfmjzoGiG_9/). Se comprobaron las fuentes upstream por separado. No instalar ni ejecutar estos proyectos para una tarea que sólo necesita referencias.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
