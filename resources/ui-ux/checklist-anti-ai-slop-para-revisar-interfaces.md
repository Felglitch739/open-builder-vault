---
category: ui-ux
reviewed_through: 2026-12-25
status: research
---

# Checklist anti-AI-slop para revisar interfaces

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

> Contexto de procedencia: [Fuente: reel de @li.on.ai · 24 dic 2026. Revisado 24 dic 2026.](https://www.instagram.com/reel/DhVz2JJBWGq/)

El reel presenta 20 señales de un diseño genérico. Son heurísticas de gusto, no pruebas de que exista IA ni reglas universales. El problema es repetir muchos recursos por defecto sin un motivo, no usar uno de ellos.

Jerarquía y composición (7 señales): exceso de etiquetas introductorias, numeración ornamental, cápsulas sobre titulares, contenido convertido en tarjetas sin necesidad, grillas repetidas de tres tarjetas con iconos, separadores de texto con puntos y flechas en cada CTA. Revisión: construir secciones según el contenido; priorizar una acción y dejar respirar la composición.

Identidad visual (7 señales): fondo crema por inercia, un término en cursiva en el titular, iconos de destellos, brillos difusos, uso automático de Instrument Serif, franjas de color en bordes izquierdos y tramado/dithering decorativo. Revisión: tipografía, color y textura alineados al producto; reservar ornamento para una intención visual.

Copy y credibilidad (4 señales): abusar de palabras como «quiet» y «real», frases telegráficas de dos palabras y métricas inventadas. Revisión: sustituir frases vagas por un beneficio específico y una evidencia verificable. No inventar testimonios, números o resultados.

Motion y estados (2 señales): indicadores verdes que palpitan sin representar un estado real y entradas repetitivas al hacer scroll. Revisión: animar cambios reales de estado, navegación, demostraciones y feedback; respetar reduced motion y no esconder contenido.

Aplicación: un producto de reservas debe mostrar disponibilidad y datos demo etiquetados; un sistema de operaciones prioriza contraste, estados claros y controles táctiles antes de efectos; un portafolio enseña proyectos, decisiones y evidencia mediante narrativa visual propia. No quitar animaciones útiles ni descartar una tipografía solo porque sea popular.

Gate sugerido para Codex/Antigravity: antes de cerrar una implementación, revisar capturas desktop y móvil, identificar los clichés sin propósito, corregir jerarquía y copy, validar estados/foco/contraste y comprobar movimiento reducido. Entregar una breve justificación de las decisiones visuales, no simplemente pasar un detector de IA.


## Diccionario UI UX para dirigir agentes (1 ene 2027)

Referencia: [reel UI/UX 101 de Charles Liu](https://www.instagram.com/reel/DhnxhGsR38s/). Se observaron los diez términos en pantalla y los ejemplos visuales. No es una skill instalable: es vocabulario para describir resultados precisos y evaluarlos. Las siguientes definiciones y ejemplos son una adaptación propia, no una transcripción.

| Término | Qué pedir y cómo validarlo |
| --- | --- |
| Open Graph | Crea portadas y metadatos por página: título, descripción, imagen, tipo y URL canónica. Asegura URLs absolutas públicas y verifica previews reales en aplicaciones de mensajería; no exponer datos de páginas privadas. |
| Gaze cueing | En fotografías/ilustraciones con personas, dirigir su mirada o pose hacia información relevante, sin forzar todas las composiciones ni depender sólo de la mirada para señalar una acción. |
| HiDPI images | Proporciona versiones responsivas apropiadas para la densidad y el tamaño visible, usando srcset/sizes o SVG cuando corresponda. Mantén nitidez a DPR 1/2/3 sin transferir imágenes innecesariamente grandes. |
| Microcopy | Explica exactamente qué pasará al pulsar, si hay coste, qué se guardó y cómo recuperarse de un error. Sólo promesas verificadas; textos cortos y próximos a la acción. |
| Optical centering | Corrige la alineación percibida de símbolos asimétricos (p. ej. triángulo de reproducción) sin cambiar el área táctil ni el grid. El ajuste depende de forma y tamaño, no un offset universal. |
| Affordance | Haz evidente qué es interactivo y cómo se usa mediante jerarquía, forma, etiquetas y estados de hover/pressed/focus/disabled; conservar controles semánticos y navegación por teclado. |
| Front-loading | Comienza etiquetas/notificaciones por el estado o acción decisiva antes del detalle. Ejemplo: «Reserva confirmada · martes 10:00». No perder contexto crítico por truncar. |
| BlurHash | Representación compacta de un placeholder cromático derivado de la imagen. Generar al almacenar/publicar asset y decodificar en baja resolución; considerar color dominante o miniatura si más simple. No cambia el coste ni el detalle de la imagen original y no conviene ejecutarlo a pantalla completa repetidamente. |
| Layout shift | Reserva proporciones de imágenes/medios y altura razonable de contenido asíncrono; evitar mover controles al terminar de cargar. Mide CLS y verifica con red lenta. |
| Semantic tokens | Nombra decisiones por función (surface, text-muted, action-primary, success, danger), con aliases a colores/espaciados/estados base. No repetir hex aleatorio en cada componente. Revisar modos claro/oscuro y contraste. |

Fuentes técnicas: [Open Graph](https://ogp.me/), [imágenes responsivas](https://web.dev/articles/responsive-images), [BlurHash](https://github.com/woltapp/blurhash) (MIT, no es compresión de imagen final), [optimizar CLS](https://web.dev/articles/optimize-cls/), [design tokens](https://www.designtokens.org/glossary/), [WCAG contraste](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). 

**Prompt original para Claude/Codex:**

> No te pido que simplemente hagas la interfaz más bonita. Inspecciona los flujos, capturas y tokens existentes. Audita una pantalla con estos diez términos, selecciona los aplicables y muestra una propuesta antes/después por cada cambio con intención y criterio de éxito. Revisa primero microcopy, jerarquía, affordance y estados; luego centro óptico, imágenes y estabilidad del layout, y finalmente metadata y tokens semánticos cuando corresponda. No añadas librerías ni reconstruyas el sistema sin evidencia. Prueba acciones con teclado y táctil, móvil y desktop, red lenta, offline/error y contenido realista. Conserva contraste, reducción de movimiento y métricas de rendimiento. Si una acción tiene coste o consecuencia, usa microcopy veraz. Entrega capturas comparables y archivos modificados sólo después de aprobar la dirección de diseño.

**Gate:** controles reconocibles sin depender de hover, imágenes de tamaño adecuado y placeholder con espacio reservado, metadatos públicos inspeccionados, consistencia de tokens, contraste y foco, texto inicial que comunique prioridad. Estado: investigación; ninguna dependencia instalada ni interfaz auditada en ejecución.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
