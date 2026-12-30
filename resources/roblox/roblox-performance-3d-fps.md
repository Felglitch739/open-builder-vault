---
category: roblox
reviewed_through: 2026-12-26
status: research
---
# Roblox: auditoría de FPS y assets 3D con evidencia

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [MicroProfiler](../../catalog/roblox/analitica.md#ficha-microprofiler)
<!-- catalog:end -->

Fuente: [@momentumcash, TikTok](https://www.tiktok.com/@momentumcash/video/7710962494893722911), video de 13 s sobre Claude, Roblox y Blender. Se observaron frames sobre el coste de modelos y eliminación de sombras innecesarias, y una sugerencia sobre objetos que no se mueven por separado. No se obtuvo su prompt completo ni se comprobó ninguna mejora de FPS. El siguiente prompt es propio, basado en documentación oficial.

## Método
1. Medir una sesión representativa antes de tocar archivos. Separar FPS/frame time de cliente y heartbeat de servidor; distinguir CPU, GPU, física, memoria y red. Medir al menos mapa inicial, inventario, escena con varios jugadores y el momento visual más intenso.
2. Usar [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [mejoras oficiales](https://create.roblox.com/docs/performance-optimization/improve) y [diseño para rendimiento](https://create.roblox.com/docs/performance-optimization/design). Registrar hardware, calidad gráfica, número de jugadores, draw calls, triángulos, memoria y picos; Studio no equivale a teléfono.
3. Revisar meshes reutilizables y texturas compartidas, densidad, LOD, sombras y luces sólo donde no aporten, transparentes, partículas, scripts por frame y colisiones. Combinar conjuntos estáticos sólo si conviene a instancing, culling y streaming; nunca unir objetos con rigs, movimientos propios, interacciones o colisiones que lo requieren. Probar silueta y lectura visual antes/después.
4. Un cambio por pase, misma escena y condiciones. Comparar frame time y memoria sin romper animaciones, colisiones, pivots, UI, lógica, streaming ni sincronización. Verificar en dispositivo de referencia y con dos clientes. 
5. No reducir detalle indiscriminadamente ni declarar éxito por una captura. Usar presupuesto medido en cada juego; si no hay datos, emitir hipótesis y plan de prueba.

## Prompt reusable
> Actúa como performance engineer de Roblox. Inspecciona la rama/place, scripts y assets existentes sin modificar nada primero. Identifica los tres cuellos de botella con evidencia de MicroProfiler o estadísticas de escena, separando render, memoria y servidor. Propón el ajuste mínimo y el posible impacto visual/funcional. Si se autoriza, aplica un ajuste a un grupo aislado de assets y repite la misma captura, comparando tiempos de frame, memoria y draw calls. No fusiones meshes con movimiento/rig/interacciones independientes, no apagues sombras críticas ni modifiques gameplay. Entrega tabla antes/después, capturas, regresiones, límites y próximos pasos. No inventes FPS medidos. 

## Otra promoción examinada
El [reel de @psyko.automates](https://www.instagram.com/reel/DhVy-jJIK0v/) muestra cifras promocionales de visualizaciones y ofrece una skill vía comentario, sin nombre/repositorio visible en la revisión. No verificamos la skill ni la causalidad de las cifras; no se incorpora como herramienta. No comentar ni solicitar acceso por terceros.
