---
category: video-motion
reviewed_through: 2026-12-26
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
