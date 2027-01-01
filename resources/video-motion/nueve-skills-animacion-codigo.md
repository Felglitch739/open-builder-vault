---
category: video-motion
reviewed_through: 2026-12-31
status: research
---
# Nueve skills para animación con código y agentes

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 9 fichas con imágenes</summary>

[Motion Design Skills · iArt](../../catalog/video-motion/produccion.md#ficha-motion-design-skills-iart) · [JavaScript Animation Skills](../../catalog/video-motion/produccion.md#ficha-javascript-animation-skills) · [HandDraw Skill](../../catalog/video-motion/dibujo.md#ficha-handdraw-skill) · [Claude Animation Base](../../catalog/video-motion/dibujo.md#ficha-claude-animation-base) · [Claude Drawing Skill](../../catalog/video-motion/dibujo.md#ficha-claude-drawing-skill) · [Anidoodle](../../catalog/video-motion/dibujo.md#ficha-anidoodle) · [Motion Skill · LunaAI519](../../catalog/video-motion/dibujo.md#ficha-motion-skill-lunaai519) · [Manim Skill](../../catalog/video-motion/dibujo.md#ficha-manim-skill) · [Huashu Art Motion](../../catalog/video-motion/dibujo.md#ficha-huashu-art-motion)

</details>
<!-- catalog:end -->

Fuente: [Prompteafacil, reel Facebook](https://www.facebook.com/reel/2130972737805324). El reel muestra nueve recursos numerados; se identificaron ocho directamente y el tercero se asoció provisionalmente a un repo por el fragmento de URL y la muestra. Se contrastaron fuentes documentales, sin instalar ni renderizar.

### [ToBeWin/HandDraw-Skill](https://github.com/ToBeWin/HandDraw-Skill) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-handdraw-skill)

MIT. Pizarras/diagramas desde JSON DSL y SVG, Remotion y FFmpeg; TTS Edge opcional, requiere red. Skill con metadata OpenAI. La escritura es revelado visual, no trazo caligráfico real. Revisar licencia comercial de Remotion por separado.

### [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-claude-animation-base)

MIT. Starter p5.js + p5.brush, 31 expresiones del personaje Clawd y guía de poses, timing y transición. Node, Chromium/Puppeteer; acuarela puede ser lenta sin GPU dedicada. Crear personaje original; no copiar la mascota ni asumir derechos sobre activos de terceros.

### [cloveric/claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) (identificación probable) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-claude-drawing-skill)

MIT. Dibujo procedural en CPU usando Python, NumPy y Pillow; 83 recetas según README, GIF por etapas, export de capas para animación. Enfocado a Claude; adaptar instrucciones a Codex tras revisión. Muy útil sin GPU.

### [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-anidoodle)

Apache 2.0. Codex/Claude explícitos; arte 2D/3D mediante código, render repetible con Node/Chromium y FFmpeg, PNG/MP4/WebM/GIF/HTML offline. Edición de sólo documentación disponible. No hace falta su paquete opcional de audio ni ejecutar descargas; verificar licencias separadas.

### [LunaAI519/motion-skill](https://github.com/LunaAI519/motion-skill) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-motion-skill-lunaai519)

MIT. Recortes de papel animados con Nano Banana + Kling/Higgsfield; requiere claves/créditos, no es gratis por ser repo MIT. README y SKILL difieren en modelos nombrados; verificar flujo antes. Baja prioridad si se busca una solución local.

### [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) · [Ficha](../../catalog/video-motion/produccion.md#ficha-motion-design-skills-iart)

Ya forma parte de [Motion Skills](motion-skills-iart-motion-graphics-skills.md). Dirección, timing, composición y easing; seleccionar sólo lo necesario.

### [adithya-s-k/manim_skill](https://github.com/adithya-s-k/manim_skill) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-manim-skill)

Skill ManimCE y ManimGL; repo MIT, pero [ejemplos adaptados ManimGL CC BY-NC-SA](https://github.com/adithya-s-k/manim_skill/blob/main/skills/manimgl-best-practices/LICENSE.txt). Para vídeo matemático usar ManimCE y escribir escenas propias; no copiar ejemplos no comerciales. Python y dependencia específica a la versión.

### [iart-ai/javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills) · [Ficha](../../catalog/video-motion/produccion.md#ficha-javascript-animation-skills)

Subpaquete del hub ya catalogado. Canvas 2D frame a frame, Node18+, Chrome y FFmpeg. Útil para clips originales ordenados por tiempo; no necesita un generador de imagen.

### [alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-huashu-art-motion)

MIT con excepciones por asset (p. ej. datos de trazos Arphic); escenas Canvas/SVG, recetas de arte y explainers, QA de animación. Código con Python/uv, Chromium/Playwright y FFmpeg; revisar compatibilidad del host y tiempos de render.

## Selección y prueba
- Para animar una mascota original: Anidoodle o Claude Animation Base (no ambos inicialmente); usar hoja de poses, silueta y actuación; sólo 3–5 s de prueba.
- Para ilustraciones reproducibles en máquina sin gráfica dedicada: Claude Drawing Skill; si se desea movimiento, HandDraw o el motor actual en vez de sumar un stack entero.
- Para un explainer conceptual o matemático: HandDraw, ManimCE o el render actual según si hace falta dibujo/pizarra, gráficos exactos o UI. No imitar las obras específicas de divulgadores; componer ejemplos e identidad propios.
- Para dirección de motion: iArt ya está indexado; revisar su pack antes de instalar otra skill.
- Huashu y Anidoodle son alternativas de alto interés para animación artística, no sustitutos automáticos de HyperFrames. Comparar 5 s de material original, segundo por frame, legibilidad, continuidad y distribución en 9:16.
- Ningún repo verificado aquí se ha ejecutado, instalado ni sometido a revisión de seguridad. Usar recursos propios/autorizados; probar en sandbox, revisar scripts, licencias de fuentes/tipografías/assets, acceder a servicios externos o gastar créditos sólo con autorización. Música original o material autorizado.

## Bloodshot — estudio 3D y composición por código (31 dic 2026)

**Candidato / prioridad media-alta para tomas 3D; research, no probado.** Identificado en el [reel de @gittrend.io](https://www.instagram.com/reel/DhcwzjSSbd7/). [Repositorio oficial](https://github.com/anomalyco/bloodshot) · [skill oficial](https://github.com/anomalyco/bloodshot/blob/dev/skills/bloodshot/SKILL.md) · [setup](https://github.com/anomalyco/bloodshot/blob/dev/docs/setup.md) · [release 0.1.0](https://github.com/anomalyco/bloodshot/releases/tag/v0.1.0).

Motor gratuito MIT escrito en Blood (toolchain 0.0.23); fase inicial 0.1.0, API sin estabilidad garantizada antes de 1.0. Permite programar escenas, geometría, materiales, cámaras y simulación, generar motion 2D y editar secuencias de forma reproducible. Incluye import/export GLB, composición, mezcla de audio y herramientas de QA; los ~5 MB anunciados son del ejecutable de película, no el vídeo ni el entorno completo. No depende de créditos de generación para render local; revisar licencias de assets y dependencias aparte.

**Compatibilidad:** macOS Apple Silicon es el camino más maduro; Linux x64 y Windows x64 soportan builds headless (Windows experimental). En Windows exige Git, LLVM 19+, Visual Studio C++ Build Tools, SDK Windows 10/11 y dependencias nativas; setup descarga compilador Blood, wgpu y FFmpeg, entre otros. Vulkan/D3D12 y fallback CPU según escena/driver. El render 3D físicamente iluminado puede ser muy lento en una iGPU. No dar por probada compatibilidad ni velocidad en un equipo concreto. No ejecutar código nativo desconocido ni instaladores sin revisión.

**Flujo para agentes:** leer la skill y guía específica de plataforma; fijar revisión del repo y usar entorno de prueba, ejecutar primero el ejemplo Copper Relay (`scripts/bloodshot.cmd verify copper_relay` en PowerShell, después del setup oficial). Consultar API con `catalog`, bloquear composición y poses, verificar, renderizar fotogramas de control y un tramo breve, revisar con `qa` y finalmente exportar. Mantener HyperFrames/Remotion para vídeos de UI y tipografía; considerar Bloodshot como proveedor de planos 3D intercalables vía FFmpeg. Probar 2–3 s a resolución reducida y medir segundos/fotograma antes de comprometer un video completo. No es un motor para efectos en tiempo real dentro de Roblox.

## Render Anything Engine (raea) — 31 dic 2026

[Post de @felipe.sf.insider](https://www.instagram.com/p/DhkEeoUyLDa/) · [Motor](https://github.com/shinyobjectz/raea) · [Skills oficiales](https://github.com/shinyobjectz/raea-skills). **Candidato alto, research — no probado.** Motor local para vídeo por código TypeScript/TSX, motion, publicidad, escenas 3D y experiencias interactivas. El agente edita y renderiza; permite previsualizar, revisar variantes y reutilizar segmentos en distintos formatos. Windows 10/11, macOS Apple Silicon y Linux según README. Es gratuito sin cuenta para render local; servicios externos opcionales pueden tener coste. Licencia del motor FSL-1.1-ALv2: código disponible, no OSS permisivo actualmente (excluye producto competidor; cada versión pasa a Apache 2.0 tras dos años). Repositorio separado de skills Apache 2.0.

Los README/documentación indexados muestran cambios recientes de arquitectura (React/Rust/Bevy frente a Solid/Three.js); elegir versión concreta, revisar README y comandos de esa versión, no mezclar ejemplos. Consultar `raea --version`, `raea help`, skill y [releases](https://github.com/shinyobjectz/raea/releases). El instalador de Windows se ofrece por PowerShell; revisar script y artefactos antes de ejecutarlos, no hacer pipe a ejecución a ciegas. El plugin Claude tiene hooks de revisión; instalarlos sólo tras verificar su alcance. Los números de benchmark del autor no predicen rendimiento en otro hardware.

Comparar como alternativa a HyperFrames/Remotion: una composición original de 5 s en 9:16, export de baja resolución, medir memoria/tiempo/calidad, revisar resultado antes del render final; no migrar un proyecto activo sólo por el reel. Usar audio propio/autorizado. No es una herramienta para implementar directamente animaciones Luau ni efectos en producción de Roblox.

## ClipMint — clips verticales con subtítulos (31 dic 2026)

**Candidato alto para reutilizar material original; no probado.** [Reel de @gittrend.io](https://www.instagram.com/reel/Dhn2Gvtg3DR/) identifica Clipmint por nombre y función. El proyecto que coincide con la descripción es [kleZ799/clipmint](https://github.com/kleZ799/clipmint) ([sitio](https://clipmint.dev/), [privacidad](https://github.com/kleZ799/clipmint/blob/main/PRIVACY.md), [licencia](https://github.com/kleZ799/clipmint/blob/main/LICENSE)); no confundir con el SaaS homónimo de créditos en clipmint.org. El autor del repo no estaba escrito en el caption.

App de escritorio sin cuota propia ni marca de agua según README. Transcripción y render locales con Whisper y FFmpeg; selección de momentos mediante modelo, reencuadre 9:16 (sigue al hablante o combina webcam y gameplay), subtítulos palabra por palabra, edición de cortes y texto, exportación para Shorts/Reels/TikTok. Admite Gemini/Groq/OpenRouter y Ollama local; proveedores pueden tener cuotas/costes. Gemini de suscripción no garantiza API gratuita. Con proveedor remoto pueden salir transcripciones y fotogramas; no es procesamiento completamente offline salvo configuración local. Publicación YouTube opcional; no conectar canales para una prueba.

**Licencia:** el código actual usa PolyForm Shield 1.0.0 (source-available; excluye producto competidor); v1.40.3 y anteriores conservan MIT según README. No calificar el código actual como open source permisivo. El uso como editor propio es distinto de construir un SaaS competidor con su código. Windows 10/11 reportado como probado por autor, macOS ARM beta y Linux x64; binario de Windows no firmado según README. Revisar release, hashes y procedencia; no desactivar protecciones del equipo. Prueba de CPU con Whisper small/base y un video propio o autorizado de 5–10 min: obtener 3 clips de 20–40 s, comprobar transcripción en español, cortes, zonas seguras de subtítulos, audio original autorizado, encuadre y tiempo/memoria. Revisar manualmente cada gancho y no asumir que el score garantiza viralidad. No instalar ni publicar automáticamente; preservar el original.
