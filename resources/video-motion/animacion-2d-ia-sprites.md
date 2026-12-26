---
category: video-motion
reviewed_through: 2026-12-26
status: research
---

# Animación 2D, IA, sprites e interpolación — 16 repos

[Fuente: carrusel de @syntaix.ai, 20 dic 2026](https://www.instagram.com/p/DhLDmkVEmTP/). Las 16 fichas identificadas se cotejaron con sus repositorios originales. No son todos modelos de IA ni skills de agente: corresponden a etapas distintas. No se probaron herramientas.

| Recurso | Uso | Licencia del repo / decisión |
|---|---|---|
| [ToonCrafter](https://github.com/Doubiiu/ToonCrafter) | Interpolación generativa entre imágenes de dibujo animado. | Apache-2.0; investigación, exige GPU: la documentación recoge 24–27 GB VRAM en implementación base y optimizaciones comunitarias cerca de 10 GB. Baja prioridad sin GPU adecuada. |
| [AnimateDiff](https://github.com/guoyww/AnimateDiff) | Módulos de movimiento para modelos de difusión. | Apache-2.0; pesos/base model con licencia aparte. SDXL documenta unos 13 GB VRAM de referencia, depende de resolución/configuración. |
| [AnimatedDrawings](https://github.com/facebookresearch/AnimatedDrawings) | Rig y movimiento de dibujos humanoides. | MIT; repo archivado desde 2025-09-03. Referencia educativa, no instalar como base de producción sin evaluar mantenimiento. |
| [MagicAnimate](https://github.com/magic-research/magic-animate) | Generar animación de apariencia humana condicionada por movimiento. | BSD-3-Clause; revisar modelos, derechos sobre imágenes/video de entrada y GPU. |
| [ComfyUI-AnimateDiff-Evolved](https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved) | Nodos de animación para ComfyUI. | Apache-2.0; requiere ComfyUI, modelos y dependencias. Alternativa de workflow a ejecutar AnimateDiff directamente, no motor adicional obligatorio. |
| [Krita](https://github.com/KDE/krita) | Dibujo digital, capas, fondos y animación cuadro a cuadro. | GPL y licencias por archivo; software de escritorio, no IA. [Sitio oficial](https://krita.org/). Alta utilidad para sprites y personajes propios. |
| [LibreSprite](https://github.com/LibreSprite/LibreSprite) | Editor de sprites/pixel art. | GPL-2.0; útil para iconos, spritesheets y animación por cuadros. |
| [Anime.js](https://github.com/juliangarnier/anime) | Motor JS de animación. | MIT; ya catalogado en [motion web](motion-web-3d-scroll.md). No genera anime. |
| [PixiJS](https://github.com/pixijs/pixijs) | Render 2D con WebGL/WebGPU para web, juegos y experiencias. | MIT; no reemplaza Roblox Studio. Elegir para escenas 2D complejas en navegador; medir bundle/GPU. |
| [Motion](https://github.com/motiondivision/motion) | Gestos, transiciones y animación web. | MIT para núcleo; ya catalogado en [motion web](motion-web-3d-scroll.md). |
| [Lottie-web](https://github.com/airbnb/lottie-web) | Reproducir animaciones Lottie JSON en web. | MIT; no confundir con la skill de LottieFiles ni renderizadores nativos de otras plataformas. Excelente para assets vectoriales pequeños. |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | Restaurar/escalar imágenes y fotogramas. | BSD-3-Clause; aplicación NCNN Vulkan portable en Windows/Linux/macOS y GPUs AMD/Intel/Nvidia. Comparar artefactos y consistencia temporal. |
| [waifu2x](https://github.com/nagadomi/waifu2x) | Reducción de ruido y escalado de ilustración. | MIT; [alternativa NCNN Vulkan](https://github.com/nihui/waifu2x-ncnn-vulkan) para Windows/AMD/Intel/Nvidia; verificar tamaño, rendimiento y licencia de modelos. |
| [RIFE](https://github.com/hzwer/ECCV2022-RIFE) | Interpolación de fotogramas de video. | MIT; [versión NCNN Vulkan independiente](https://github.com/nihui/rife-ncnn-vulkan) admite AMD/Intel/Nvidia. Puede deformar líneas/oclusiones; no usar automáticamente en sprites o animación con poses mantenidas intencionalmente. |
| [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | Convierte voz grabada en tiempos de formas de boca; exportación de datos para animar. | MIT, [licencia](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/LICENSE.md); binarios Windows/macOS/Linux; modo phonetic para idiomas distintos del inglés (comprobar español). Alta utilidad con voz y personajes propios. No genera ni clona voz. |
| [AnimeGANv2](https://github.com/TachibanaYoshino/AnimeGANv2) | Estilización de fotos/video (no generación de movimiento). | **HOLD para proyectos comerciales:** el README limita uso a no comercial salvo permiso. El screenshot del post muestra AnimeGAN original, pero etiqueta v2; se enlaza v2 como candidato, no como repo exacto del screenshot. |

## Selección práctica

- Ilustración propia: Krita o LibreSprite. Motion de UI web: Motion o Anime.js; Lottie para iconos/mascotas.
- Clips 2D originales: definir poses y timing, editar con FFmpeg; Rhubarb si hay diálogo. RIFE o Real-ESRGAN sólo para una necesidad concreta y comparar antes/después. En un portátil con GPU integrada, probar primero herramientas ligeras o Vulkan y no instalar un stack de difusión pesado sin medir memoria y compatibilidad.
- Para modelos generativos revisar licencia del código **y** de pesos/checkpoints/datasets, seguridad de los custom nodes y requisitos. No reproducir personajes o imágenes protegidos ni usar voz/rostros ajenos sin autorización.
- Para Roblox: crear assets de UI y promos fuera del motor; animación 3D/gameplay y VFX siguen requiriendo rig, AnimationTrack, partículas y pruebas de runtime dentro de Studio. No asumir que interpolar video crea una animación de Roblox.

[← Índice](README.md) · [Inicio](../../README.md)
