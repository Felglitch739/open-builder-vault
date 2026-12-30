---
category: video-motion
reviewed_through: 2026-12-26
status: research
---

# Motion web, 3D y scroll — motores y complementos

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 20 fichas con imágenes</summary>

[GSAP](../../catalog/video-motion/motores.md#ficha-gsap) · [Theatre.js](../../catalog/video-motion/motores.md#ficha-theatre-js) · [mo.js](../../catalog/video-motion/motores.md#ficha-mo-js) · [Barba.js](../../catalog/video-motion/motores.md#ficha-barba-js) · [Loading UI](../../catalog/video-motion/efectos.md#ficha-loading-ui) · [React Bits](../../catalog/video-motion/efectos.md#ficha-react-bits) · [React Bits · código](../../catalog/video-motion/efectos.md#ficha-react-bits-codigo) · [AutoAnimate](../../catalog/video-motion/efectos.md#ficha-autoanimate) · [Animate.css](../../catalog/video-motion/efectos.md#ficha-animate-css) · [Hover.css](../../catalog/video-motion/efectos.md#ficha-hover-css) · [AnimXYZ](../../catalog/video-motion/efectos.md#ficha-animxyz) · [Lenis](../../catalog/video-motion/scroll.md#ficha-lenis) · [Locomotive Scroll](../../catalog/video-motion/scroll.md#ficha-locomotive-scroll) · [Splitting.js](../../catalog/video-motion/scroll.md#ficha-splitting-js) · [SplitText](../../catalog/video-motion/scroll.md#ficha-splittext) · [Three.js](../../catalog/video-motion/escenas.md#ficha-three-js) · [React Three Fiber](../../catalog/video-motion/escenas.md#ficha-react-three-fiber) · [Polyfork](../../catalog/video-motion/escenas.md#ficha-polyfork) · [Polyfork Agents](../../catalog/video-motion/escenas.md#ficha-polyfork-agents) · [Polyfork Catalog](../../catalog/video-motion/escenas.md#ficha-polyfork-catalog)

</details>
<!-- catalog:end -->

### [Anime.js](https://animejs.com/)

**Uso práctico** · Timelines, composición SVG, animación DOM y scroll.

**Decisión / condiciones** · Motor JS; elegir frente a GSAP por necesidad, no los dos por defecto.

### [Loading UI](https://www.loading-ui.com/) · [Ficha](../../catalog/video-motion/efectos.md#ficha-loading-ui)

**Uso práctico** · Spinners y estados de carga SVG/código.

**Decisión / condiciones** · Página oficial confirma opciones gratuitas y open-source; respetar accesibilidad y no ocultar errores.

### [libraries.dev](https://libraries.dev/) · [Ficha](../../catalog/ui-ux/interaccion.md#ficha-libraries-dev)

**Uso práctico** · Efectos UI (border beam, metal, gooey, loaders) y modelos.

**Decisión / condiciones** · Biblioteca para agentes, Free/Pro; revisar dependencias y bundle real de la librería específica. No asumir que los números históricos siguen vigentes.

### [Motion](https://motion.dev/)

**Uso práctico** · Motor React/Vue/JS (antes Framer Motion): gestures, layout, springs, scroll.

**Decisión / condiciones** · Excelente base común, núcleo abierto/gratis; Motion+ aparte. No confundir con Remotion ni Motion Skills.

### [React Bits](https://reactbits.dev/) · [Ficha](../../catalog/video-motion/efectos.md#ficha-react-bits)

**Uso práctico** · Efectos de texto, fondos y microinteracciones React/TS/JS.

**Decisión / condiciones** · [MIT + Commons Clause](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md): uso comercial en productos con restricciones de venta/redistribución de componentes. Pro aparte.

### [AutoAnimate](https://auto-animate.formkit.com/) · [Ficha](../../catalog/video-motion/efectos.md#ficha-autoanimate)

**Uso práctico** · Animar inserciones, eliminaciones y reordenamiento de listas.

**Decisión / condiciones** · Ligero para transiciones simples; evitar combinar con otro motor en los mismos nodos.

### [Three.js](https://threejs.org/) · [Ficha](../../catalog/video-motion/escenas.md#ficha-three-js)

**Uso práctico** · 3D WebGL/WebGPU, cámaras, geometrías, materiales, instancing.

**Decisión / condiciones** · API/engine base; elegir escenas con propósito y fallback, no 3D porque sí.

### [GSAP](https://gsap.com/) + ScrollTrigger · [Ficha](../../catalog/video-motion/motores.md#ficha-gsap)

**Uso práctico** · Timelines complejas, scroll scrub y secuencias orquestadas.

**Decisión / condiciones** · [Licencia no-charge propia](https://gsap.com/community/standard-license/), no MIT; limita herramientas visuales de animación competidoras.

### [Lenis](https://lenis.dev/) · [Ficha](../../catalog/video-motion/scroll.md#ficha-lenis)

**Uso práctico** · Scroll suave e integración con WebGL/GSAP.

**Decisión / condiciones** · El dominio histórico redirige a éste; conservar teclado, scroll nativo y anclas, respetar reduced motion.

### [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/installation) · [Ficha](../../catalog/video-motion/escenas.md#ficha-react-three-fiber)

**Uso práctico** · Renderizador React para Three.js; composiciones JSX y hooks.

**Decisión / condiciones** · R3F v9 para React 19, v8 para React 18 según docs. Evaluar Drei y lazy load sólo si hace falta.

### [Polyfork](https://polyfork.dev/) · [Ficha](../../catalog/video-motion/escenas.md#ficha-polyfork)

**Uso práctico** · Modelos low-poly parametrizables y exportación de malla; [skills/plugins](https://github.com/lucas-martinic/polyfork-agents).

**Decisión / condiciones** · [Licencia del catálogo](https://github.com/lucas-martinic/polyfork-catalog): usos personales/comerciales sujetos a términos; mallas CC BY 4.0 al redistribuir con crédito; código .mjs y HD no son CC BY. Validar geometría, plataforma y crédito.

**Selección:** Motion para UI habitual, AutoAnimate para listas, GSAP o Anime.js para secuencias precisas, Three.js/R3F para 3D sólo con razón. Medir LCP, coste JS/WebGL, FPS, accesibilidad y móvil en cada decisión. Las fuentes se consultaron documentalmente; no hay prueba de runtime.

## 12 librerías del carrusel @codergallery (24 dic 2026)

[Post original](https://www.instagram.com/p/DhVd8-ClONl/). Los motores GSAP, Anime.js y Lenis ya están arriba; Lottie-web se cruza también con animación 2D. Resto de alternativas:

### [Theatre.js](https://github.com/theatre-js/theatre) · [Ficha](../../catalog/video-motion/motores.md#ficha-theatre-js)

**Uso** · Editor visual de keyframes para variables JS, cámara/materiales 3D o DOM. [Exporta estado JSON](https://www.theatrejs.com/docs/latest/manual/projects).

**Licencia / criterio** · Core Apache 2.0; Studio AGPL-3.0, sólo durante edición; comprobar bundle final sin Studio, peer dependencies y compatibilidad con versión React/R3F. Alta prioridad para secuencia cinemática compleja.

### [mo.js](https://github.com/mojs/mojs) · [Ficha](../../catalog/video-motion/motores.md#ficha-mo-js)

**Uso** · Partículas, bursts, shapes y efectos vectoriales.

**Licencia / criterio** · MIT. Útil si hace falta una animación gráfica específica; CSS/GSAP/Motion pueden bastar.

### [Barba.js](https://github.com/barbajs/barba) · [Ficha](../../catalog/video-motion/motores.md#ficha-barba-js)

**Uso** · Navegación estilo SPA con transiciones entre documentos.

**Licencia / criterio** · MIT. Buena opción para sitios multipágina sin router cliente; no sobreponer al router React/Next; validar historial, foco y SEO.

### [Locomotive Scroll v5](https://github.com/locomotivemtl/locomotive-scroll) · [Ficha](../../catalog/video-motion/scroll.md#ficha-locomotive-scroll)

**Uso** · Parallax, detección de viewport, progreso; integra Lenis.

**Licencia / criterio** · MIT. [v5](https://github.com/locomotivemtl/locomotive-scroll/releases) reescrita, incompatibilidades con v4. Elegir Locomotive o Lenis directo, no dos instancias distintas.

### [Splitting.js](https://github.com/shshaw/Splitting) · [Ficha](../../catalog/video-motion/scroll.md#ficha-splitting-js)

**Uso** · Divide texto y elementos en spans con variables CSS para stagger.

**Licencia / criterio** · MIT. Asegurar nombre accesible, layout y reflow. Si ya se usa GSAP, [SplitText](https://gsap.com/docs/v3/Plugins/SplitText/) incluye opciones de accesibilidad y resegmentación responsiva.

### [Animate.css](https://github.com/animate-css/animate.css) · [Ficha](../../catalog/video-motion/efectos.md#ficha-animate-css)

**Uso** · Keyframes CSS de uso directo, incluye reduced motion.

**Licencia / criterio** · **Hippocratic 2.1** según package.json y LICENSE actual; no asumir MIT ni licencia de versiones antiguas. Para pocos efectos usar CSS original.

### [Hover.css](https://github.com/IanLunn/Hover) · [Ficha](../../catalog/video-motion/efectos.md#ficha-hover-css)

**Uso** · Efectos en hover para botones y links.

**Licencia / criterio** · README: gratis personal/open-source, licencia comercial de pago; no incorporar directamente en sitios de clientes sin comprobar términos. CSS original para hover y focus-visible es una buena alternativa.

### [lottie-web](https://github.com/airbnb/lottie-web) · [Ficha](../../catalog/video-motion/motores.md#ficha-lottie-web)

**Uso** · Render de keyframes JSON exportados (SVG/canvas/html).

**Licencia / criterio** · MIT para reproductor; licencia de la animación/recursos separada. Cargar bajo demanda, pausar cuando no visible y ofrecer fallback estático.

### [AnimXYZ](https://github.com/ingram-projects/animxyz) · [Ficha](../../catalog/video-motion/efectos.md#ficha-animxyz)

**Uso** · Animación CSS componible con variables; paquetes vanilla, Vue y React.

**Licencia / criterio** · MIT. Verificar mantenimiento y React actual antes de añadir; para casos simples CSS nativo.

**Regla de decisión:** comenzar con CSS para feedback/layout sencillo, Motion o GSAP/Anime para coreografía y un motor de scroll como máximo. Theatre.js puede aportar control artístico sobre escenas con muchas variables sin sustituir el motor principal de UI; Lottie es un formato/reproductor, no necesario para cada microinteracción. Para texto preservar selección/lectura semántica y evitar animaciones que esconden información. Probar teclado, touch, navegación atrás, reduced motion y carga; medir tamaño de bundle/FPS y no añadir los doce. Revisión documental, sin instalación ni prueba de ejecución.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
