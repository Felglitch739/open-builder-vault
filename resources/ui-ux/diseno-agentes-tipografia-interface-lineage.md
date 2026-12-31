---
category: ui-ux
reviewed_through: 2026-12-30
status: research
---

# Diseño para agentes, tipografía y patrones de interacción

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 8 fichas con imágenes</summary>

[Designeer](../../catalog/ui-ux/inspiracion.md#ficha-designeer) · [Interface Lineage](../../catalog/ui-ux/inspiracion.md#ficha-interface-lineage) · [Font Editors](../../catalog/ui-ux/tipo.md#ficha-font-editors) · [Open Foundry](../../catalog/ui-ux/tipo.md#ficha-open-foundry) · [LS Graphics](../../catalog/ui-ux/prototipo.md#ficha-ls-graphics) · [LS Graphics MCP](../../catalog/ui-ux/prototipo.md#ficha-ls-graphics-mcp) · [design.how](../../catalog/ui-ux/prototipo.md#ficha-design-how) · [libraries.dev](../../catalog/ui-ux/interaccion.md#ficha-libraries-dev)

</details>
<!-- catalog:end -->

Fuente inicial: [carrusel de @dailywebdesign / @uixwithcoffee, 25 dic 2026](https://www.instagram.com/p/DhZjrRpDXC8/); siete recursos identificados al leer sus diapositivas. Revisión documental, no ejecución ni instalación.

### [design.how](https://design.how/)

**Aplicación** · Sistemas, tokens, auditoría visual, migración y documentación de componentes para agentes.

**Evaluación** · **Alta prioridad.** [Repo MIT](https://github.com/arla6ka/design.how) declara Codex y Claude Code; scripts Node 18+, capturas Playwright/Chromium; generación de logos y tipografías tiene requisitos Python adicionales.

### [LS Graphics](https://www.ls.graphics/free-mockups)

**Aplicación** · Escenas realistas para presentar aplicaciones, dispositivos, branding y casos de estudio.

**Evaluación** · Free y Pro. [Términos](https://www.ls.graphics/terms-of-service): uso personal/comercial, no redistribuir archivos fuente. [MCP beta](https://www.ls.graphics/mcp) documenta Codex y ChatGPT; render requiere cuenta. Gratis: imagen limitada y marca de agua en MCP, sin video. No subir datos privados ni ejecutar su instalador sin revisar y autorizar.

### [libraries.dev](https://libraries.dev/) · [Ficha](../../catalog/ui-ux/interaccion.md#ficha-libraries-dev)

**Aplicación** · Microinteracciones, efectos visuales y modelos de interfaz.

**Evaluación** · Ya catalogado en [motion web](../video-motion/motion-web-3d-scroll.md). La página actual distingue paquetes React MIT de modelos locales con uso comercial condicionado a plan.

### [Font Editors](https://fonteditors.com/) · [Ficha](../../catalog/ui-ux/tipo.md#ficha-font-editors)

**Aplicación** · Comparador de software tipográfico, filtrable por plataforma, presupuesto, formato y funciones.

**Evaluación** · Referencia gratuita; no es editor ni generador de fuentes. [Metodología](https://fonteditors.com/methodology/) y fuentes por característica; confirmar licencia y versión antes de elegir.

### [Open Foundry](https://open-foundry.com/) · [Ficha](../../catalog/ui-ux/tipo.md#ficha-open-foundry)

**Aplicación** · Descubrir tipografías de código abierto para identidad y UI.

**Evaluación** · Gratis para explorar; [metodología](https://open-foundry.com/about) enlaza a autores/orígenes, no ofrece descargas directas. Consultar licencia individual, caracteres ES/EN, pesos, legibilidad y WOFF2.

### [Designeer](https://designeer.xyz/) · [Ficha](../../catalog/ui-ux/inspiracion.md#ficha-designeer)

**Aplicación** · Directorio de diseño, componentes, herramientas y creadores.

**Evaluación** · [Ficha del lanzamiento](https://www.producthunt.com/products/designeer) corrobora el tipo de recurso; el sitio directo no abrió en la consulta web. Referencia condicional, funciones actuales no confirmadas.

### [Interface Lineage](https://interfacelineage.com/) · [Ficha](../../catalog/ui-ux/inspiracion.md#ficha-interface-lineage)

**Aplicación** · Patrones con antecedentes, principios, ejemplos y demos; aporta razonamiento de interacción, no sólo inspiración estética.

**Evaluación** · **Alta prioridad como lectura gratuita.** [Patrones](https://interfacelineage.com/patterns) y [principios](https://interfacelineage.com/principles); MCP [documentado para Codex](https://interfacelineage.com/connect-mcp) con membresía de €199 según sitio, no imprescindible.

## Cómo aplicar sin sumar AI slop

- Design.how: comparar las skills `build-design-system`, `ui-review` y `token-mapping` con las existentes; revisar primero su contenido. Crear el sistema propio, no importar indiscriminadamente un estilo ajeno. Hacer una migración piloto en una rama aislada antes de tocar todas las pantallas.
- Interface Lineage: ante un flujo difícil, buscar el problema de interacción, elegir un patrón por sus propiedades (visibilidad del estado, memoria, recuperación, navegación), probar con teclado y táctil; no replicar assets ni confiar sin revisar en demos o afirmaciones históricas.
- Open Foundry: usar máximo las familias que resuelvan jerarquía y tono; verificar ñ, acentos, números y fallback. Font Editors sólo si hace falta editar/diseñar la fuente.
- LS Graphics: preparar capturas de ejemplo propias y sin información sensible para presentaciones; el mockup complementa la evidencia del producto, no sustituye capturas reales ni pruebas.

No se descargaron fuentes/paquetes ni se conectaron MCPs. Los precios y permisos se deben reconfirmar antes de actuar.

## Ghost Studio — workflow de estudio de diseño con agentes (30 dic 2026)

- [Repo oficial](https://github.com/effe-exe/ghost-studio), anteriormente app-studio, de Federico Vietti. Fuente de descubrimiento: [reel](https://www.instagram.com/reel/DhaVQpNhD-b/) identificado por una reseña que cita su ID; Instagram no abrió directamente. El [SKILL.md](https://github.com/effe-exe/ghost-studio/blob/main/skills/ghost/SKILL.md) corrobora el flujo. Revisión documental, no instalación ni ejecución.
- **Alta prioridad como metodología**, no como otra librería obligatoria. Su flujo divide el brief, investigación y dirección, Figma, implementación, pulido/QA y entrega en etapas con una aprobación del usuario antes de avanzar. Define roles con archivos separados, usa diseño por componentes, incluye 16 componentes web sin dependencias y guías especializadas (motion, 3D, productos existentes y launch films). La calificación final por otro agente es una revisión interna, no evidencia de éxito comercial.
- [Licencia CC BY 4.0](https://github.com/effe-exe/ghost-studio/blob/main/LICENSE): atribuir a Federico Vietti, enlazar licencia e indicar modificaciones si se adapta/redistribuye. No extiende derechos sobre referencias de terceros. **Precaución:** el ui-catalogue enlazado por el autor se describe a sí mismo como espejo de un catálogo comercial, incluyendo imágenes y videos de terceros. No clonar ni redistribuir ese catálogo ni sus medios; usar referencias públicas originales y autorizadas, estudiar patrones sin replicar sus assets.
- Claude Code: el repo documenta copiar `skills/ghost` a la carpeta de skills y activar `/ghost`. Node 22+ para el flujo completo; Figma MCP opcional, unslop separado y herramientas de despliegue opcionales. Ghost Scroll usa créditos de Higgsfield para generar secuencias de video; no es gratis por ser la skill gratis. Sin Figma se puede aplicar investigación, dirección, código y QA. Para Codex/Antigravity, adoptar la metodología leyendo los archivos pertinentes; compatibilidad de ejecución automática no comprobada. No ejecutar scripts, instalar ni publicar automáticamente al seguir una skill externa.
- **Piloto recomendado:** conservar stack, rutas y contratos existentes; investigar 3–5 referencias originales, aprobar una dirección con tokens, producir una sola pantalla/flujo, implementar en rama aislada y comparar antes/después en móvil, desktop, teclado, reduced motion, rendimiento y estados de error. No usar Figma o video generado si no aportan valor. No requerir que todo termine en repo público o Netlify: respetar destino y privacidad del proyecto. No confundir prototipo React con producto operativo.

[← Índice UI/UX](README.md) · [Inicio](../../README.md)
