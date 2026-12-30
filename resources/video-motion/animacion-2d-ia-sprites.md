---
category: video-motion
reviewed_through: 2026-12-26
status: research
---

# Animación 2D, IA, sprites e interpolación — 16 repos

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 18 fichas con imágenes</summary>

[Krita](../../catalog/video-motion/dibujo.md#ficha-krita) · [LibreSprite](../../catalog/video-motion/dibujo.md#ficha-libresprite) · [ToonCrafter](../../catalog/video-motion/generacion.md#ficha-tooncrafter) · [AnimateDiff](../../catalog/video-motion/generacion.md#ficha-animatediff) · [Animated Drawings](../../catalog/video-motion/generacion.md#ficha-animated-drawings) · [MagicAnimate](../../catalog/video-motion/generacion.md#ficha-magicanimate) · [AnimateDiff Evolved](../../catalog/video-motion/generacion.md#ficha-animatediff-evolved) · [AnimeGANv2](../../catalog/video-motion/generacion.md#ficha-animeganv2) · [Real-ESRGAN](../../catalog/video-motion/cuadros.md#ficha-real-esrgan) · [waifu2x](../../catalog/video-motion/cuadros.md#ficha-waifu2x) · [waifu2x NCNN Vulkan](../../catalog/video-motion/cuadros.md#ficha-waifu2x-ncnn-vulkan) · [RIFE](../../catalog/video-motion/cuadros.md#ficha-rife) · [RIFE NCNN Vulkan](../../catalog/video-motion/cuadros.md#ficha-rife-ncnn-vulkan) · [Anime.js](../../catalog/video-motion/motores.md#ficha-anime-js) · [PixiJS](../../catalog/video-motion/motores.md#ficha-pixijs) · [Motion](../../catalog/video-motion/motores.md#ficha-motion) · [Lottie Web](../../catalog/video-motion/motores.md#ficha-lottie-web) · [Rhubarb Lip Sync](../../catalog/audio-transcription/sincronia.md#ficha-rhubarb-lip-sync)

</details>
<!-- catalog:end -->

[Fuente: carrusel de @syntaix.ai, 20 dic 2026](https://www.instagram.com/p/DhLDmkVEmTP/). Las 16 fichas identificadas se cotejaron con sus repositorios originales. No son todos modelos de IA ni skills de agente: corresponden a etapas distintas. No se probaron herramientas.

### [ToonCrafter](https://github.com/Doubiiu/ToonCrafter) · [Ficha](../../catalog/video-motion/generacion.md#ficha-tooncrafter)

**Uso** · Interpolación generativa entre imágenes de dibujo animado.

**Licencia del repo / decisión** · Apache-2.0; investigación, exige GPU: la documentación recoge 24–27 GB VRAM en implementación base y optimizaciones comunitarias cerca de 10 GB. Baja prioridad sin GPU adecuada.

### [AnimateDiff](https://github.com/guoyww/AnimateDiff) · [Ficha](../../catalog/video-motion/generacion.md#ficha-animatediff)

**Uso** · Módulos de movimiento para modelos de difusión.

**Licencia del repo / decisión** · Apache-2.0; pesos/base model con licencia aparte. SDXL documenta unos 13 GB VRAM de referencia, depende de resolución/configuración.

### [AnimatedDrawings](https://github.com/facebookresearch/AnimatedDrawings) · [Ficha](../../catalog/video-motion/generacion.md#ficha-animated-drawings)

**Uso** · Rig y movimiento de dibujos humanoides.

**Licencia del repo / decisión** · MIT; repo archivado desde 2025-09-03. Referencia educativa, no instalar como base de producción sin evaluar mantenimiento.

### [MagicAnimate](https://github.com/magic-research/magic-animate) · [Ficha](../../catalog/video-motion/generacion.md#ficha-magicanimate)

**Uso** · Generar animación de apariencia humana condicionada por movimiento.

**Licencia del repo / decisión** · BSD-3-Clause; revisar modelos, derechos sobre imágenes/video de entrada y GPU.

### [ComfyUI-AnimateDiff-Evolved](https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved) · [Ficha](../../catalog/video-motion/generacion.md#ficha-animatediff-evolved)

**Uso** · Nodos de animación para ComfyUI.

**Licencia del repo / decisión** · Apache-2.0; requiere ComfyUI, modelos y dependencias. Alternativa de workflow a ejecutar AnimateDiff directamente, no motor adicional obligatorio.

### [Krita](https://github.com/KDE/krita) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-krita)

**Uso** · Dibujo digital, capas, fondos y animación cuadro a cuadro.

**Licencia del repo / decisión** · GPL y licencias por archivo; software de escritorio, no IA. [Sitio oficial](https://krita.org/). Alta utilidad para sprites y personajes propios.

### [LibreSprite](https://github.com/LibreSprite/LibreSprite) · [Ficha](../../catalog/video-motion/dibujo.md#ficha-libresprite)

**Uso** · Editor de sprites/pixel art.

**Licencia del repo / decisión** · GPL-2.0; útil para iconos, spritesheets y animación por cuadros.

### [Anime.js](https://github.com/juliangarnier/anime) · [Ficha](../../catalog/video-motion/motores.md#ficha-anime-js)

**Uso** · Motor JS de animación.

**Licencia del repo / decisión** · MIT; ya catalogado en [motion web](motion-web-3d-scroll.md). No genera anime.

### [PixiJS](https://github.com/pixijs/pixijs) · [Ficha](../../catalog/video-motion/motores.md#ficha-pixijs)

**Uso** · Render 2D con WebGL/WebGPU para web, juegos y experiencias.

**Licencia del repo / decisión** · MIT; no reemplaza Roblox Studio. Elegir para escenas 2D complejas en navegador; medir bundle/GPU.

### [Motion](https://github.com/motiondivision/motion) · [Ficha](../../catalog/video-motion/motores.md#ficha-motion)

**Uso** · Gestos, transiciones y animación web.

**Licencia del repo / decisión** · MIT para núcleo; ya catalogado en [motion web](motion-web-3d-scroll.md).

### [Lottie-web](https://github.com/airbnb/lottie-web) · [Ficha](../../catalog/video-motion/motores.md#ficha-lottie-web)

**Uso** · Reproducir animaciones Lottie JSON en web.

**Licencia del repo / decisión** · MIT; no confundir con la skill de LottieFiles ni renderizadores nativos de otras plataformas. Excelente para assets vectoriales pequeños.

### [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) · [Ficha](../../catalog/video-motion/cuadros.md#ficha-real-esrgan)

**Uso** · Restaurar/escalar imágenes y fotogramas.

**Licencia del repo / decisión** · BSD-3-Clause; aplicación NCNN Vulkan portable en Windows/Linux/macOS y GPUs AMD/Intel/Nvidia. Comparar artefactos y consistencia temporal.

### [waifu2x](https://github.com/nagadomi/waifu2x) · [Ficha](../../catalog/video-motion/cuadros.md#ficha-waifu2x)

**Uso** · Reducción de ruido y escalado de ilustración.

**Licencia del repo / decisión** · MIT; [alternativa NCNN Vulkan](https://github.com/nihui/waifu2x-ncnn-vulkan) para Windows/AMD/Intel/Nvidia; verificar tamaño, rendimiento y licencia de modelos.

### [RIFE](https://github.com/hzwer/ECCV2022-RIFE) · [Ficha](../../catalog/video-motion/cuadros.md#ficha-rife)

**Uso** · Interpolación de fotogramas de video.

**Licencia del repo / decisión** · MIT; [versión NCNN Vulkan independiente](https://github.com/nihui/rife-ncnn-vulkan) admite AMD/Intel/Nvidia. Puede deformar líneas/oclusiones; no usar automáticamente en sprites o animación con poses mantenidas intencionalmente.

### [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) · [Ficha](../../catalog/audio-transcription/sincronia.md#ficha-rhubarb-lip-sync)

**Uso** · Convierte voz grabada en tiempos de formas de boca; exportación de datos para animar.

**Licencia del repo / decisión** · MIT, [licencia](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/LICENSE.md); binarios Windows/macOS/Linux; modo phonetic para idiomas distintos del inglés (comprobar español). Alta utilidad con voz y personajes propios. No genera ni clona voz.

### [AnimeGANv2](https://github.com/TachibanaYoshino/AnimeGANv2) · [Ficha](../../catalog/video-motion/generacion.md#ficha-animeganv2)

**Uso** · Estilización de fotos/video (no generación de movimiento).

**Licencia del repo / decisión** · **HOLD para proyectos comerciales:** el README limita uso a no comercial salvo permiso. El screenshot del post muestra AnimeGAN original, pero etiqueta v2; se enlaza v2 como candidato, no como repo exacto del screenshot.

## Selección práctica

- Ilustración propia: Krita o LibreSprite. Motion de UI web: Motion o Anime.js; Lottie para iconos/mascotas.
- Clips 2D originales: definir poses y timing, editar con FFmpeg; Rhubarb si hay diálogo. RIFE o Real-ESRGAN sólo para una necesidad concreta y comparar antes/después. En un portátil con GPU integrada, probar primero herramientas ligeras o Vulkan y no instalar un stack de difusión pesado sin medir memoria y compatibilidad.
- Para modelos generativos revisar licencia del código **y** de pesos/checkpoints/datasets, seguridad de los custom nodes y requisitos. No reproducir personajes o imágenes protegidos ni usar voz/rostros ajenos sin autorización.
- Para Roblox: crear assets de UI y promos fuera del motor; animación 3D/gameplay y VFX siguen requiriendo rig, AnimationTrack, partículas y pruebas de runtime dentro de Studio. No asumir que interpolar video crea una animación de Roblox.

[← Índice](README.md) · [Inicio](../../README.md)
