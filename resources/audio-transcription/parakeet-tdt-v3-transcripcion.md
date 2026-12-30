---
category: audio-transcription
reviewed_through: 2026-12-25
status: research
---

# Parakeet TDT v3 / Transcripción

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [Parakeet TDT v3](../../catalog/audio-transcription/voz.md#ficha-parakeet-tdt-v3) · [NeMo-Speech.cpp](../../catalog/audio-transcription/voz.md#ficha-nemo-speech-cpp)
<!-- catalog:end -->

> Contexto de procedencia: [Fuente: reel de @editorvlad · 23 dic 2026. Revisado 23 dic 2026.](https://www.instagram.com/reel/DhTJja4tzQY/) El texto del reel enumera Earshot, Parakeet y Remotion. Identifiqué sus proyectos oficiales por nombre y función; el autor no publicó URLs directas en la descripción. Revisión documental, no pruebas locales.

Prioridad media: alternativa a Whisper. El modelo de NVIDIA de 600M parámetros (CC BY 4.0) reconoce 25 idiomas, incluido español, y entrega marcas de tiempo de palabras y segmentos; v2 es solo inglés. Sirve para subtítulos y localizar pausas, pero cortar silencios requiere lógica de edición (FFmpeg/VAD). Comparar velocidad y precisión con clips propios; NeMo-Speech.cpp tiene ruta CPU para Windows, útil sin NVIDIA dedicada.

[Modelo oficial: nvidia/parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)

[Runtime oficial: NVIDIA/NeMo-Speech.cpp](https://github.com/NVIDIA/NeMo-Speech.cpp)

[← Índice de categoría](README.md) · [Inicio](../../README.md)
