---
category: video-motion
reviewed_through: 2026-12-25
status: research
---

# Motion web, 3D y scroll — motores y complementos

| Recurso | Uso práctico | Decisión / condiciones |
|---|---|---|
| [Anime.js](https://animejs.com/) | Timelines, composición SVG, animación DOM y scroll. | Motor JS; elegir frente a GSAP por necesidad, no los dos por defecto. |
| [Loading UI](https://www.loading-ui.com/) | Spinners y estados de carga SVG/código. | Página oficial confirma opciones gratuitas y open-source; respetar accesibilidad y no ocultar errores. |
| [libraries.dev](https://libraries.dev/) | Efectos UI (border beam, metal, gooey, loaders) y modelos. | Biblioteca para agentes, Free/Pro; revisar dependencias y bundle real de la librería específica. No asumir que los números históricos siguen vigentes. |
| [Motion](https://motion.dev/) | Motor React/Vue/JS (antes Framer Motion): gestures, layout, springs, scroll. | Excelente base común, núcleo abierto/gratis; Motion+ aparte. No confundir con Remotion ni Motion Skills. |
| [React Bits](https://reactbits.dev/) | Efectos de texto, fondos y microinteracciones React/TS/JS. | [MIT + Commons Clause](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md): uso comercial en productos con restricciones de venta/redistribución de componentes. Pro aparte. |
| [AutoAnimate](https://auto-animate.formkit.com/) | Animar inserciones, eliminaciones y reordenamiento de listas. | Ligero para transiciones simples; evitar combinar con otro motor en los mismos nodos. |
| [Three.js](https://threejs.org/) | 3D WebGL/WebGPU, cámaras, geometrías, materiales, instancing. | API/engine base; elegir escenas con propósito y fallback, no 3D porque sí. |
| [GSAP](https://gsap.com/) + ScrollTrigger | Timelines complejas, scroll scrub y secuencias orquestadas. | [Licencia no-charge propia](https://gsap.com/community/standard-license/), no MIT; limita herramientas visuales de animación competidoras. |
| [Lenis](https://lenis.dev/) | Scroll suave e integración con WebGL/GSAP. | El dominio histórico redirige a éste; conservar teclado, scroll nativo y anclas, respetar reduced motion. |
| [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/installation) | Renderizador React para Three.js; composiciones JSX y hooks. | R3F v9 para React 19, v8 para React 18 según docs. Evaluar Drei y lazy load sólo si hace falta. |
| [Polyfork](https://polyfork.dev/) | Modelos low-poly parametrizables y exportación de malla; [skills/plugins](https://github.com/lucas-martinic/polyfork-agents). | [Licencia del catálogo](https://github.com/lucas-martinic/polyfork-catalog): usos personales/comerciales sujetos a términos; mallas CC BY 4.0 al redistribuir con crédito; código .mjs y HD no son CC BY. Validar geometría, plataforma y crédito. |

**Selección:** Motion para UI habitual, AutoAnimate para listas, GSAP o Anime.js para secuencias precisas, Three.js/R3F para 3D sólo con razón. Medir LCP, coste JS/WebGL, FPS, accesibilidad y móvil en cada decisión. Las fuentes se consultaron documentalmente; no hay prueba de runtime.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
