---
category: agent-skills
reviewed_through: 2026-12-25
status: research
---

# Video Editing (8)

> Contexto de procedencia: [Fuente: @codehype_ y @harisahmad.ai, carrusel del 10 dic 2026. Revisado 25 dic 2026. El título dice 30, pero cinco diapositivas contienen ocho nombres cada una: 40 en total. El post no enlaza repos individuales; abajo se identifican coincidencias verificadas y alternativas cuando el nombre es ambiguo. No todos son skills autónomos ni compatibles de forma idéntica con Antigravity.](https://www.instagram.com/p/DgxErDzEwzA/)

[Remotion.skill, RemotionCaptions y RemotionMaps.skill — mismo ecosistema, remotion-dev/skills incluye buenas prácticas, remotion-captions para subtítulos y remotion-maps para animar rutas, marcadores y mapas. Útil para anunciar eventos con ubicación o explicar cobertura; revisar proveedores de mapas/API/licencias. Comprobar si Remotion ya está instalado.](https://github.com/remotion-dev/skills)

FFmpeg.skill — ya catalogados FFmpeg y skills de recetas (kajisho5 y ychoi-kr); Comprobar si FFmpeg ya está instalado. El nombre del post es genérico; no se atribuye repositorio nuevo ni se duplica.

[HyperFrames.skill — heygen-com/hyperframes, ya catalogado. Reutilizar la instalación existente para crear piezas de motion gráfico; no instalar de nuevo.](https://github.com/heygen-com/hyperframes)

[SlackGIFCreator — slack-gif-creator oficial en anthropics/skills. Genera GIF optimizado para mensajería; prioridad baja, útil para demos rápidas cuando un MP4 o WebM no convenga. No confundir con herramienta de edición completa.](https://github.com/anthropics/skills/tree/main/skills/slack-gif-creator)

[video-use.skill — browser-use/video-use. Prioridad alta si edita vídeos grabados: cortes guiados por transcripción con tiempos de palabra, FFmpeg, captions y revisión de timeline. El original usa ElevenLabs Scribe (requiere API, posible coste y subir audio autorizado); su flujo documentado menciona macOS/Linux y Codex. Adaptar en Windows/WSL y evaluar con Whisper local existente; no autorizar envío de medios a terceros sin consentimiento. Complementa HyperFrames, no lo sustituye.](https://github.com/browser-use/video-use)

[VideoEdit.skill — etiqueta demasiado genérica para atribución exacta. Alternativa funcional: m13v/video-edit usa Whisper y FFmpeg para editar clips mediante transcripción. Duplicativa si video-use/FFmpeg cubren la necesidad. No instalar una segunda skill solo por el nombre.](https://github.com/m13v/video-edit)

[← Índice de categoría](README.md) · [Inicio](../../README.md)
