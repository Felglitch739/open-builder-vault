---
category: video-motion
reviewed_through: 2026-12-26
status: research
---

# Gemini Tasks + HyperFrames, FFmpeg y Whisper

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [FFmpeg](../../catalog/video-motion/edicion.md#ficha-ffmpeg) · [HyperFrames · Gemini Agent](../../catalog/video-motion/componer.md#ficha-hyperframes-gemini-agent) · [Gemini Tasks](../../catalog/video-motion/componer.md#ficha-gemini-tasks)
<!-- catalog:end -->

[Reel de @pedrambuilds (25 dic 2026)](https://www.instagram.com/reel/DhY6GrQNldM/). El creador propone delegar videos animados desde Gemini Task con tres herramientas ya documentadas, usando referencias de ritmo y un tema. **No son tres herramientas nuevas.** La idea diferenciada es probar la orquestación desde una interfaz móvil/cloud, no sustituir el flujo local.

## Qué está confirmado

- [Ayuda oficial de Gemini Tasks para Android](https://support.google.com/gemini/answer/17094507?co=GENIE.Platform%3DAndroid&hl=en): usuarios de 18+, cuenta personal e historial activado; lista de regiones y disponibilidad según la cuenta, con límites de cómputo. La documentación consultada no excluye México, pero no confirma la disponibilidad para una cuenta individual. El despliegue y condiciones varían; verificar que la opción Task aparezca y qué plan requiere antes de depender de ella.
- [Transferir skills de GitHub a Gemini](https://support.google.com/gemini/answer/18977944?hl=en): una skill por archivo/carpeta ZIP, con SKILL.md en raíz, hasta 100 archivos/100 MB según documentación. Existen formatos no admitidos, y las llamadas a Internet/API desde scripts de skill están restringidas. Importar instrucciones no significa que sus binarios, CLI, modelos o runtime estén disponibles.
- [HyperFrames](https://github.com/heygen-com/hyperframes) genera motion programable; [FFmpeg](https://ffmpeg.org/) convierte y edita; [Whisper](https://github.com/openai/whisper) transcribe audio. Se necesitan dependencias compatibles en el entorno de ejecución. No se comprobó que las tres herramientas puedan ejecutarse completas en Gemini Tasks ni que se pueda exportar un MP4 gratuitamente.
- Distinto producto: [HyperFrames Gemini Agent de HeyGen](https://github.com/heygen-com/hyperframes-gemini-agent). Su README describe Google AI Studio y render cloud mediante API con facturación, modo local optativo con entorno pesado. No es prueba de que el procedimiento del reel funcione gratis en Task ni se recomienda activar claves o servicios de pago para probarlo.

## Prueba de concepto (propuesta, no realizada)

1. Usar material propio o autorizado y un tema sencillo (demo de producto de 10–15 segundos). Referencias visuales sólo como análisis abstracto de ritmo, transiciones, jerarquía y cadencia; no copiar escenas, guiones, música, hooks melódicos ni usar archivos de terceros sin autorización.
2. Consultar si Tasks admite las skills necesarias, si cuenta con Node/FFmpeg/Whisper y puede exportar archivos. Si falta algo, no improvisar una descarga ni consumo de API no autorizado.
3. Pedir storyboard, beat sheet, guion y HTML/CSS/JS original. Hacer una composición 1080x1920 y establecer duración, safe areas y tipografía. Si tiene entorno apto, render MP4 y captions de voz propia, revisar audio/visual y subtítulos; preferir silencio o audio con derechos.
4. Si el render cloud está limitado o requiere pago, exportar proyecto y terminar en el entorno donde HyperFrames, FFmpeg y Whisper ya estén disponibles. Verificar archivo real con reproducción y duración; no confundir una vista previa HTML con video final.

## Prompt reutilizable

> Actúa como director de motion y editor. Crea un storyboard original para [tema], duración 15 s, 9:16. Antes de producir, comprueba las herramientas que realmente existen (HyperFrames, FFmpeg y Whisper), límites de archivos y posibilidad de render. Usa únicamente assets propios/autorizados. Si te doy referencias describe el ritmo, densidad visual, curvas de movimiento y transiciones sin recrear imágenes, audio o guion de terceros. Define un beat sheet, implementa la composición editable, revisa legibilidad y cortes, y entrega proyecto + MP4 si el entorno puede exportarlo. Si no, explica la limitación y entrega fuentes y plan de render local. No instales dependencias, uses servicios de pago ni publiques nada sin autorización.

No se instaló/importó ninguna skill ni se probó el flujo en una cuenta de Gemini.

[← Índice](README.md) · [Inicio](../../README.md)
