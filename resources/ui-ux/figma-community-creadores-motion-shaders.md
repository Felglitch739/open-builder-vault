---
category: ui-ux
reviewed_through: 2026-12-25
status: research
---

# Figma Community: cinco autores de ilustración, shaders y motion

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [3dicons](../../catalog/ui-ux/recursos.md#ficha-3dicons) · [3dicons para Figma](../../catalog/ui-ux/recursos.md#ficha-3dicons-para-figma)
<!-- catalog:end -->

Fuente: [carrusel de UX-UI Heroes](https://www.instagram.com/p/DhRenhgkVEV/), publicado el 22 de diciembre de 2026. Se leyeron sus ocho diapositivas: cinco personas, más portada, introducción y cierre. Son fuentes para aprender y estudiar recursos, no skills de Codex.

| Autor / handle observado | Qué estudiar | Fuente corroborada |
|---|---|---|
| Piers Cowburn — @pierscowburn | Tipografía experimental, texturas, efectos de impresión y shaders. | [Demostración en el foro oficial de Figma](https://forum.figma.com/showcase-your-work-14/show-your-work-piers-brings-typography-to-life-with-shaders-58060). |
| Vijay Verma — @realvjy | Ilustraciones 3D, iconografía y recursos visuales de producto. | [3dicons](https://3dicons.co/) (ya en [assets](assets-iconos-graficas-tipografia.md)); [plugin Figma](https://3dicons.co/figma) y [código](https://github.com/realvjy/3dicons-figma). V1 de iconos CC0; las versiones actuales/premium tienen sus propios términos. |
| Miguel Cardona (Miggi from Figgi) — @miggi | Animación, 3D transforms, shaders, componentes y enseñanza de Figma. | [Canal de tutoriales](https://www.youtube.com/channel/UC0ErEFAhcDQkMBvsvodrXBQ), [publicación del autor sobre sus shaders](https://www.linkedin.com/posts/miggi-from-figgi_publish-and-download-shader-effects-and-generative-activity-7500704359190708224-TNs6), [sesión oficial de Figma sobre grid](https://www.youtube.com/watch?v=j9-d1HskOxs). |
| Abhishek Sharma — @abhishe | Ilusiones ópticas, ilustración vectorial, barrier-grid animation (máscara de franjas que revela cuadros intercalados). | Identificado en el carrusel; no corroborado de forma independiente el perfil ni archivos concretos. Como referencia técnica sobre este mecanismo: [investigación FabObscura de MIT](https://vis.csail.mit.edu/pubs/fabobscura.pdf). |
| Hardik Gondhiya — @hardikgondhiya | Microinteracciones, motion de UI, gradientes y efectos gráficos. | [Perfil público de recursos](https://linktr.ee/uxui.heroes), [demo de animación de perfiles](https://www.youtube.com/watch?v=JVwmZsC4FnM) y [publicación propia sobre shaders](https://www.linkedin.com/posts/hardikgondhiya_figma-figmashader-shadereffect-activity-7498409735860232192-Us0n). |

Perfiles aparecidos en el carrusel; el buscador no pudo abrir directamente las páginas de Figma Community. Buscar por los handles dentro de Figma y consultar la ficha de cada recurso antes de instalar o descargar. El perfil de Miggi también está enlazado por el propio autor en la publicación citada. No se verificó que todos los ejemplos sean gratuitos ni que sus condiciones permitan reutilización comercial.

## Método de estudio y transferencia a código

1. Guardar 2–3 referencias por tarea: una de identidad, otra de movimiento y otra de interacción, si hace falta. Examinar qué problema resuelven, no copiar el resultado.
2. En una prueba aislada, diseñar el estado inicial, la transición y el estado final con contenido propio. Anotar easing, duración, capas, estados y restricciones responsive.
3. Decidir el medio más sencillo: CSS para cambios básicos; SVG para ilustración vectorial; Motion/GSAP cuando hay gestos o timelines; shader/WebGL sólo cuando el efecto lo necesita. Un efecto de Figma no es automáticamente código web o Roblox exportable.
4. Pasar capturas y especificación al agente con los [prompts de revisión visual](../../prompts/ui-review.md), exigir pruebas móvil/desktop, teclado y reduced motion.
5. No publicar archivos fuente ni reutilizar personajes o ilustraciones de terceros sin la autorización/licencia correspondiente.

Selección: Piers para exploración gráfica; Miggi para aprender cómo construir motion y 3D en Figma; Vijay para assets y dirección visual, Hardik para microinteracciones. No se siguieron cuentas, solicitaron archivos por DM ni instalaron plugins.

[← Índice UI/UX](README.md) · [Inicio](../../README.md)
