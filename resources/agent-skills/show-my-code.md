---
category: agent-skills
reviewed_through: 2026-12-26
status: research
---

# Show My Code — mapa interactivo y explicación de codebases

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [Show My Code](../../catalog/agent-skills/plan.md#ficha-show-my-code)
<!-- catalog:end -->

**Prioridad alta para documentación y aprendizaje.** [Publicación de Felipe Salinas (19 dic 2026)](https://www.instagram.com/p/DhKADquBE03/) y [repositorio original MIT](https://github.com/felipesalinasr/show-my-code). Es una skill de agente, no un IDE ni un analizador de seguridad.

## Qué hace según la documentación

- Inspecciona una base de código y sintetiza arquitectura, conexiones entre módulos y recorridos del usuario; permite explorar un mapa HTML, con búsqueda y detalles por nodo.
- Genera un PDF de una página, imágenes PNG/SVG y un video breve de 30–60 segundos. **Diferencia importante:** aunque el post habla de narración, el [SKILL.md](https://github.com/felipesalinasr/show-my-code/blob/main/skills/show-my-code/SKILL.md) actual especifica texto en pantalla y no locución. Puede exportarse sin música.
- Resultados en la carpeta local `.show-my-code/`. El análisis lo hace el agente; las conexiones y conclusiones deben contrastarse con los archivos reales. No es un grafo exhaustivo ni sustituye pruebas de negocio, análisis estático o auditoría.

## Compatibilidad y requisitos

[Instalación oficial](https://github.com/felipesalinasr/show-my-code/blob/main/docs/installation.md): Codex, Claude Code, Cursor, Gemini CLI y otros hosts de Agent Skills; Antigravity requiere comprobación en su entorno. Linux/macOS y Windows mediante WSL; Windows nativo no probado. Node 20+, Bash, Playwright/Chromium y GSAP; FFmpeg con libx264 para video. La instalación descarga dependencias y navegador (alrededor de 225 MB según docs), con aprobación previa. El paquete npm no se pudo verificar directamente en esta revisión; preferir repositorio original y revisar scripts, versión/commit y dependencias antes de ejecutar un instalador.

## Privacidad y QA

[Política técnica del repositorio](https://github.com/felipesalinasr/show-my-code/blob/main/docs/privacy.md): el autor documenta render local, sin telemetría propia ni subida de código por sus scripts. No equivale a que el agente que analiza el código sea local: éste puede enviar contexto a su proveedor. Evitar archivos sensibles, llaves, datos de clientes y rutas internas. Revisar el JSON y todos los resultados antes de compartir. No desactivar el sandbox del navegador, ni publicar el directorio de salida automáticamente.

Prueba propuesta: repo pequeño de ejemplo, identificar tres flujos existentes, verificar la ruta y archivos de cada conexión y contrastar el mapa con el código. Generar PDF/HTML primero; revisar legibilidad y datos privados. Si el resultado explica el sistema correctamente, considerar video. Para diagramas simples, Mermaid o Stack Diagram pueden ser suficientes; Show My Code destaca por el recorrido interactivo de arquitectura y generación de varias salidas.

No instalado ni ejecutado. Verificación documental, no auditoría del código de la herramienta.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
