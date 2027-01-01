---
category: roblox
reviewed_through: 2026-12-31
status: research
---

# Investigación adicional: jugabilidad, descubrimiento y retención

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [Funnel Events](../../catalog/roblox/analitica.md#ficha-funnel-events) · [Developer Products](../../catalog/roblox/publicar.md#ficha-developer-products)
<!-- catalog:end -->

Onboarding oficial (FTUE): objetivo inmediato → acción central → recompensa real → siguiente objetivo. Probar primero con jugadores nuevos sin explicarles nada. Hipótesis inicial: que puedan completar la primera acción y recibir feedback en menos de un minuto; medir, no tomarlo como regla universal. [Ver fuente](https://create.roblox.com/docs/production/game-design/onboarding)

Discovery oficial: una miniatura que muestre de qué va el juego y una experiencia distintiva ayudan a convertir impresiones en partidas. Evitar clones indistinguibles, promesas falsas y clickbait. No hay receta garantizada para volverse viral. [Ver fuente](https://create.roblox.com/docs/discovery-faq)

Analytics: instrumentar un embudo desde el servidor: spawn, primera acción, primera recompensa, primera mejora y segundo ciclo. Revisar caída por etapa, duración de sesión y retención D1/D7; comparar por dispositivo. Usar datos agregados, no identificar ni perfilar menores para presionar compras. [Ver fuente](https://create.roblox.com/docs/production/analytics/funnel-events)

Rendimiento: probar HUD y controles en Device Simulator y en un Android real (el emulador no mide memoria fielmente). Revisar MicroProfiler si hay caídas, reducir partículas/sombras costosas, evitar bucles por frame innecesarios y cargar contenido no esencial después. Medir tiempo hasta que se puede jugar, estabilidad de FPS y errores. [Ver fuente](https://create.roblox.com/docs/performance-optimization/test-on-hardware)

Seguridad y datos: monedas, inventario, mejoras y recompensas se calculan/validan en el servidor; el cliente solo solicita y reproduce feedback. Validar tipos, valores, permisos y frecuencia de RemoteEvents. Probar reconexión y sesiones simultáneas sin tocar datos reales. [Ver fuente](https://create.roblox.com/docs/scripting/security/client-server-boundary)

## Mapa legible de simulador (26 dic 2026)

[Reel de PluginForge](https://www.instagram.com/reel/DhbpCrOKGz5/): muestra un lobby, parcelas personales, tiendas y una ruta de biomas sucesivos. Es un patrón común de orientación y progresión, no una receta universal de viralidad. El autor anuncia Game Builder (14 biomas, 280 modelos y efectos); la ficha y el precio se corroboraron el 30 de diciembre (ver sección PluginForge); licencia y seguridad de ejecución siguen sin verificar.

Hipótesis de diseño: los espacios conocidos reducen el aprendizaje, una parcela visible materializa el progreso, y una región próxima ofrece un objetivo comprensible. El bucle debería ser satisfactorio aun sin tiendas ni montones de contenido. Usar un mapa original, compacto, con referencias y siluetas diferenciadas; probar móvil y evitar desplazamientos vacíos.

- Definir la acción central y su feedback en segundos.
- Mostrar una transformación tangible que dependa de las decisiones del jugador, no solo de acumular un número.
- Construir una zona y una mejora funcionales; probar qué entiende el jugador sin explicaciones y si repite voluntariamente.
- Expandir biomas y variedad solo después de validar el loop; evitar mecánicas coercitivas, clones indistinguibles, esperas arbitrarias y contenido sin función.

Fuentes: [Core loops](https://create.roblox.com/docs/production/game-design/core-loops), [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Prototyping](https://create.roblox.com/docs/production/game-design/prototyping).

## Diseño de tienda: efecto señuelo y precios claros (27 dic 2026)

Fuente: [@yelik.dev, Decoy pack (1 nov)](https://www.instagram.com/reel/DfMZ9Wkuupd/). El reel compara dos tiendas de gemas con distinta presentación de paquetes y sugiere agregar uno deliberadamente menos conveniente para orientar la preferencia hacia otro. No aporta datos de conversión, muestra representativa ni prueba causal en Roblox.

**Qué sí está respaldado:** el [estudio de Huber, Payne y Puto (1982)](https://people.duke.edu/~jch8/bio/Papers/Huber%20Payne%20Puto%201982%20JoCR.pdf) describe un efecto de atracción: el contexto de comparación puede cambiar las preferencias. El experimento no valida las cifras o reglas de precio del reel ni predice ingresos de un juego. La relación cantidad/Robux es una medida de valor por unidad, no equivale automáticamente a la mejor opción para cada necesidad; un paquete individual con más cantidad y mayor precio no necesariamente está estrictamente dominado.

**Recomendación de producto:** no introducir ofertas artificialmente malas para presionar compras, especialmente con audiencia joven. Sí aprovechar la comparación clara y útil:
- Mostrar todos los paquetes reales lado a lado (adaptados a móvil), cantidad, precio completo y rendimiento por unidad; no esconder el paquete pequeño.
- Usar una etiqueta de mayor valor por Robux únicamente cuando la relación sea comprobable para el precio que ve el jugador, incluyendo precios regionales. Si un paquete es menor en coste total y suficiente para el jugador, debe seguir siendo fácil de elegir. No afirmar ahorro respecto de precios ficticios.
- Consultar [precios regionales de Roblox](https://create.roblox.com/docs/production/monetization/regional-pricing); obtener precios a tiempo de ejecución y comprobar coherencia con el prompt oficial de compra, no fijar cifras en el UI.
- Mostrar compras sólo por intención explícita del jugador, posibilidad real de cancelar y ninguna urgencia falsa. Gameplay satisfactorio para quien no compra; preferir cosméticos/expansiones deterministas que expliquen claramente qué otorgan. Si hay artículos aleatorios pagados, aplicar reglas/eligibilidad y odds oficiales.
- [Developer Products](https://create.roblox.com/docs/production/monetization/developer-products): confirmar por ProcessReceipt en servidor, registrar recibo idempotente y entregar exactamente una vez; no conceder producto por el evento de cierre del diálogo.
- Probar comprensión de cantidad, precio y beneficio con maquetas sin compras reales; además de ingresos, medir satisfacción, devoluciones/quejas, cancelaciones y errores, sin perfiles de menores ni experimentos de presión.

**Fuente normativa primaria:** [Monetización Roblox Creator Hub](https://create.roblox.com/docs/production/monetization). Roblox requiere que el gasto sea una elección deliberada e informada. No se solicitó el checklist del autor por comentario, no se modificaron precios ni se compró nada.

## Lanzar y aprender en vez de acumular prototipos (28 dic 2026)

Fuente: [@oksitaine, 26 dic](https://www.instagram.com/reel/DhaHqjKyrr1/). El reel plantea que la facilidad de empezar con IA no elimina la dificultad de terminar; muestra tendencias del mercado, ejemplos de prototipos, promoción inicial y perseverancia tras un lanzamiento fallido. Revisión visual por muestras de un video de 2:42, sin transcripción completa: los siguientes son **criterios prácticos derivados**, no cita literal de sus cuatro puntos. Las cifras y ejemplos individuales del reel no se verificaron y no son pronósticos de éxito.

1. Cerrar un MVP jugable: una acción central, recompensa comprensible, un siguiente objetivo, guardado y controles de teléfono. No agregar mundos o sistemas que impidan terminar el primero.
2. Usar IA como herramienta de ejecución y revisión, no como sustituto del criterio de diseño: revisar diffs, verificar en Studio y pedir feedback a jugadores nuevos. Estudiar juegos de la categoría para hallar una diferencia real, no copiar sus assets, títulos ni UI.
3. Hacer pruebas con jugadores antes de pagar tráfico: cinco jugadores nuevos sin instrucciones del creador como primera muestra cualitativa; registrar dónde se pierden, tiempo a primera recompensa, segundo ciclo voluntario, errores y FPS. Si luego se autoriza una campaña pequeña, fijar presupuesto, hipótesis y condición de pausa antes de gastar.
4. Tras un resultado flojo, distinguir exposición (impresiones), conversión (play-through), onboarding (embudo), satisfacción (sesión y retorno D1/D7) y fallos técnicos. Corregir el cuello de botella, repetir el test y comparar cohortes similares; no interpretar un único flop como prueba de inviabilidad ni sostener un proyecto indefinidamente sin evidencia.

**Verificado con documentación primaria:** [Discovery](https://create.roblox.com/docs/discovery) señala que anuncios y fuentes externas pueden facilitar la consideración inicial, pero el ranking orgánico de Recommended for You depende de los usuarios adquiridos por ese propio canal. [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition) aconseja mejorar retención y engagement antes de adquirir más usuarios; [Retention](https://create.roblox.com/docs/production/analytics/retention) permite comparar cohortes y analizar FTUE. Los anuncios no garantizan distribución, y los juegos pequeños no quedan excluidos por su tamaño: las señales se calculan por usuario. No se recomienda pagar anuncios sin pruebas ni prometer viralidad.

## PluginForge: catálogo oficial y prototipos de mapas (30 dic 2026)

Fuente social: [reel @pluginforge_](https://www.instagram.com/reel/DhitMB_nE6-/). El autor propone un lobby de 205 × 134 studs, seis parcelas de 24 studs, tiendas cerca de la salida y un valle de 52 studs de ancho, 12 studs por debajo del lobby. Son dimensiones de su ejemplo, no recomendaciones universales ni evidencia de retención. [Catálogo del autor en Creator Store](https://create.roblox.com/store/category/plugins?creatorName=mebeczekmnb) consultado en vivo el 30 de diciembre (6 plugins).

| Plugin | Precio mostrado (USD) | Alcance según ficha |
|---|---:|---|
| [Game Builder – Simulator Map Maker](https://create.roblox.com/store/asset/80950506606476) | $7.99 | Generación y edición del mapa; 14 temas de zona/cielo, 3 variantes de lobby, 280 modelos, paredes hasta 4 niveles, ambientación y guardado de mapas. |
| [Scatter Brush](https://create.roblox.com/store/asset/111874621994215) | Gratis | Pincel para distribuir árboles, rocas, hierba, flores y modelos propios; control de espaciado, tamaño y rotación, deshacer. |
| [Icon Library PF](https://create.roblox.com/store/asset/102782395498773) | Gratis | 200 imágenes de 512 px transparentes; inserción en GUI, reemplazo de imagen y copia de ID. |
| [UI Generator 2.0](https://create.roblox.com/store/asset/84799742621321) | $5.99 | 13 plantillas y 8 temas, HUD/vistas de tienda, inventario, misiones, recompensas, animaciones opcionales; el desarrollador implementa la lógica. |
| [Ambient Creator](https://create.roblox.com/store/asset/82683232598810) | $4.99 | Iluminación, ambiente y clima (nombre de ficha; detalle no inspeccionado). |
| [Icon Library PRO](https://create.roblox.com/store/asset/126372365067397) | $4.99 | Variante PRO de biblioteca de iconos (nombre de ficha; detalle no inspeccionado). |

**Estado:** ficha oficial, precios y alcance anunciado verificados; los cuatro primeros detalles se leyeron en Creator Store. No se ejecutaron ni inspeccionaron código/permisos, no se confirmó licencia independiente de reutilización de sus assets, ni se realizaron compras, instalaciones o pruebas. La versión comercial no implica código abierto. Game Builder es un constructor de mapas, no un juego funcional; sus sistemas no sustituyen lógica propia, persistencia, economía ni validación servidor. UI Generator anuncia edición con IA y conexión de botones al servidor; no se verificaron flujos de red y no se debe confiar en eventos generados para otorgar recompensas.

**Evaluación recomendada:** comenzar por Scatter Brush/Icon Library PF en un place vacío y aislado, revisar permisos, scripts, remotos y assets/licencia; comparar resultados y rendimiento móvil con Studio nativo. Si ya se dispone de MCP de Studio y Rojo, probar primero un blockout paramétrico propio con piezas/modelos originales: spawn, parcelas, recorrido visual, una zona y una interacción, luego medir claridad y tiempo de construcción. No sobreescribir escenas existentes. Para distinguir un simulator de otros, cambiar el verbo principal o la consecuencia física de cada mejora, no sólo el tema, color o cantidad de zonas. Conservar accesos y mejoras fácilmente reconocibles y probar la primera experiencia con usuarios nuevos antes de pagar publicidad o expandir contenido.

## LOD, instancing y vegetación económica — 31 dic 2026

[Reel de @himdibgames](https://www.instagram.com/reel/DhlLCCnBp-i/). El creador muestra un bosque de 22.284 árboles en su juego de motos y ~160 millones de triángulos si todos tienen detalle completo; cifras del reel, no medición propia. La técnica es bajar el nivel de detalle con distancia (LOD), simplificar o sustituir elementos distantes por siluetas/impostores, reutilizar geometría y descartar lo que no necesita dibujarse. Los comentarios sugieren instancing e impostores; no inferir motor ni mejoras de FPS exactas.

En Roblox, [guía de rendimiento](https://create.roblox.com/docs/performance-optimization/improve) · [Streaming](https://create.roblox.com/docs/workspace/streaming) · [LOD](https://create.roblox.com/docs/videos/manage-level-of-detail-settings-on-roblox):
- Diseñar módulos low-poly con pocos MeshParts y texturas; duplicar IDs de malla/material/textura compatibles mediante instancing, no reimportar cada árbol.
- Usar `MeshPart.RenderFidelity` Automatic/Performance en decoración, evitar Precise salvo necesidad. Probar `Model.LevelOfDetail = SLIM` e instance streaming para grupos estáticos de vegetación grandes; evitar scripts manuales de LOD antes de medir.
- Deshabilitar sombras de piezas decorativas pequeñas cuando no aporten, simplificar colisiones o desactivarlas donde no afectan gameplay. Evitar transparencias superpuestas y demasiadas luces/partículas.
- Preservar silueta, estilo y continuidad visual. Comparar misma cámara antes/después: triángulos, draw calls (Render Stats Shift+F2), tiempo por frame y memoria; jugar en un Android real. Objetivo inicial 30 FPS estables en dispositivo modesto; 60 cuando sea viable, no promesa. Probar streaming y cámara lejana para no revelar un valle vacío ni perder interacción. No asumir que menos triángulos equivale a menos draw calls o memoria.

## Siete recursos para Claude y Roblox — prioridad en game feel (31 dic 2026)

[Carrusel de @sansser.ai](https://www.instagram.com/p/DhmlUmLDd0U/). Se observaron los siete slides completos. Son tipos distintos de herramientas, no siete plugins Claude. El consejo del post: validar la acción central con un prototipo simple y un playtest de 10 minutos, luego mejorar feedback, onboarding y observar a alguien sin guiarlo. Las afirmaciones históricas del post no se verificaron.

| Recurso | Tipo y decisión |
| --- | --- |
| [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp) | Oficial; inspección y pruebas en Studio. Conservar conexión existente y una sola fuente de verdad; permisos mínimos. |
| [Game Dev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Apache-2.0; 82 skills/12 motores, router y Game Loop. Alta prioridad, revisar e instalar sólo un subconjunto si se autoriza. |
| [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) | Apache-2.0; perfiles DataStore con bloqueo de sesión. No migrar persistencia funcional sin prueba de compatibilidad. |
| [Rojo](https://github.com/rojo-rbx/rojo) | MPL-2.0; sincroniza proyecto de archivos con Studio. Conservar si ya funciona. |
| [Selene](https://github.com/Kampfkarren/selene) | MPL-2.0; linter Lua/Luau, config Roblox. Complementa tipado y tests, no sustituye Play. |
| [Fusion](https://github.com/dphfox/Fusion) | MIT; UI declarativa y reactiva Luau. Útil en UI nueva, no reescribir HUD estable sin beneficio medible. |
| [EasyVFX](https://github.com/VuxSussy/EasyVFX) | MIT; plugin local de Studio con 45 presets según README (el título aún dice 42), editor por bloques, runtime cliente, [plugin/skills Claude](https://github.com/VuxSussy/EasyVFX/tree/main/claude/easyvfx). Alta prioridad para una prueba de impacto/reveal. |

**Game Dev Agent Skills:** ocho específicas: roblox-luau, roblox-datastores, roblox-ui, roblox-networking, roblox-characters, roblox-physics, roblox-studio-workflow y roblox-simulator-economy. Complementar selectivamente con game-loop, game-feel, game-visuals, audio-design, camera-systems y level-design. La [guía de instalación](https://gamedevskills.org/install/) ofrece bundles; revisar router y hooks antes de autorizar cambios. No instalar las 82 por inercia; no usar reglas de paid odds para diseñar presión de gasto o simuladores de azar. Probar economía con recompensas del servidor, datos ficticios, progresión clara, balance y sin paid RNG.

**EasyVFX:** README describe recursos HD de Blender, control de color/tamaño/vida, API por script y eventos de Eclipse Animator. VFX local no significa que el jugador decida recompensas. Revisar fuente, scripts y licencia/accesibilidad de texturas externas; no autorizar publicación ni importar en lugar de producción. En una baseplate de prueba, limar primero un burst de 0.3–0.6 s, luego partículas secundarias, señal sonora propia/autorizada, UI y cámara opcional. Probar repetición, cleanup, ausencia de leaks, dos clientes, móvil y reducción de cámara/flash; no añadir todo el runtime si basta un efecto nativo. Los renders del README generados con Lune/Blender son aproximaciones, no evidencia de captura Studio. No se instaló.
 
## Frustum culling y occlusion culling — rendimiento de mapas (1 ene 2027)

[Reel de @anima_proxima](https://www.instagram.com/reel/DgFdvvmh2QE/) sobre Unity · [Roblox: rendering](https://create.roblox.com/docs/performance-optimization/improve) · [documentación para desarrolladores](https://create.roblox.com/docs/onboarding/developers) · [Frustum Streaming](https://create.roblox.com/docs/workspace/streaming/frustum) · [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler).

- **Frustum culling:** omite geometría fuera del campo de la cámara; **occlusion culling:** omite geometría totalmente oculta por otra; **distance/LOD:** simplifica u omite por distancia. El video enseña una demo de 1,370 objetos de Unity que, según su autora, reduce a 200–650 con frustum y ~60 ante una pared con oclusión. No extrapolar ese resultado ni confundir cantidad de objetos con draw calls o FPS.
- [Unity](https://docs.unity3d.com/es/current/Manual/occlusion-culling-window.html) requiere datos de oclusión horneados para el método mostrado en el reel; **Roblox gestiona frustum y occlusion culling automáticamente**, no hay que trasladar ese bake o implementar raycasts por objeto cada fotograma.
- Instance Streaming carga/descarga datos del cliente; es distinto de culling de render, no elimina persistencia o autoridad del servidor. Frustum Streaming es una extensión opt-in para vistas largas, sin oclusión por paredes en su volumen de streaming; puede aumentar memoria/tráfico, y depender de calidad gráfica. Activarlo sólo tras medir y verificar las propiedades y límites documentados.
- **Plan de mapa:** reutilizar mallas/materiales iguales, organizar módulos, mantener geometría eficiente y siluetas legibles y moderar luces/sombras/transparencias. Elementos sólidos que separen zonas pueden reducir geometría oculta si encajan en el diseño. No construir barreras artificiales sólo para culling ni destruir/teletransportar objetos del servidor para ahorrar render. VFX cosméticos de distancia opcionales, con límites y cleanup, no modificar colisiones, rewards ni visibilidad de objetos necesarios.
- **Prueba A/B:** mismo mapa, cámara, calidad gráfica y secuencia de 30–60 s; medir draw calls, triángulos, CPU/GPU frame time, picos, memoria y tiempo de entrada con MicroProfiler/estadísticas en hardware móvil real. A 60 FPS el presupuesto aproximado es 16.7 ms/frame. Comparar recepción de cámara larga, objetos que aparecen tarde, sombras y partículas, dos clientes y repetición; mantener sólo cambios medibles. No instalar plugins: capacidad nativa. No se probó en Studio.


## Diez técnicas de rendimiento de juegos — adaptación Roblox (1 ene 2027)

Fuente: [reel de @withunclehoss](https://www.instagram.com/reel/DhlglGXPn6P/), orientado a Godot/juegos con multitudes. El autor afirma haber consumido 58 mil millones de tokens a partir de sus propios logs; no es un benchmark comprobado ni objetivo recomendable. La idea útil es experimentar por separado y medir tiempo de cuadro antes y después; no copiar literalmente los prompts de otro motor.

| Técnica | Adaptación a Roblox y prioridad |
| --- | --- |
| Colisiones continuas | Para una bola/objeto veloz propio del juego, si una prueba revela atravesamientos, evaluar una consulta nativa de volumen como Spherecast con filtros, conservando autoridad/validaciones del servidor. No cambiar física sana. |
| Presupuesto de audio | Atenuación de SFX 3D y límite de voces cosméticas simultáneas por cliente si el perfil detecta exceso. Proteger sonidos importantes y no cortar indiscriminadamente el feedback de la acción propia. |
| Precalentamiento | En Roblox no se controla la compilación de shaders como en Godot. Precargar con ContentProvider:PreloadAsync sólo assets críticos de primera interacción y pantalla de presentación, sin bloquear con todo el mapa. |
| Object pooling | Reutilizar efectos breves y frecuentes si hay picos de creación/destrucción. Resetear emisión, conexiones, estado y referencias; fijar máximo; no retener objetos sin beneficio medido. |
| LOD | MeshPart.RenderFidelity Automatic/Performance, mallas reutilizadas, streaming/SLIM cuando corresponda; verificar silueta y puesta en escena. |
| Flow fields | Sólo para juegos con muchos NPC móviles que persiguen destinos compartidos; no introducir navegación si las mascotas permanecen en un corral. |
| Spatial grid | Si hay búsquedas de proximidad costosas, evaluar consultas espaciales nativas WorldRoot:GetPartBoundsInRadius con OverlapParams antes de construir un índice propio. Filtrar resultados (bounding boxes no son geometría exacta) y frecuencia. |
| Frustum culling | El renderizador ya lo implementa. Revisar contenido de map/streaming y VFX cosmético por distancia; no script por objeto cada frame. |
| Occlusion culling | También corresponde al motor; no agregar raycasts masivos de visibilidad. |
| VAT/animación masiva | Vertex animation textures de Godot no son una solución directa de Roblox. Preferir AnimationController para NPC estático, reutilizar tracks, animator throttling nativo y reducir actividad cosmética distante sólo si se mide un cuello de botella. |

**Fuentes oficiales:** [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) · [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) · [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) · [Sound](https://create.roblox.com/docs/sound/objects) · [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator) · [RenderFidelity](https://create.roblox.com/docs/reference/engine/enums/RenderFidelity) · [Studio MCP](https://create.roblox.com/docs/studio/mcp).

**Prompt reutilizable para Claude/Codex (original):**

> Actúa como ingeniero de rendimiento Roblox. Inspecciona el checkout vigente y el juego abierto en Studio, sin modificar todavía. Elige un recorrido reproducible de 30–60 segundos, incluidas la primera interacción, una secuencia de acción animada y la pantalla de recompensa. Captura MicroProfiler, estadísticas de render/CPU/GPU y memoria, tiempo de entrada y picos de frame time; usa Studio MCP si la versión conectada expone la captura, en caso contrario recaba el dump manual. Distingue cliente, servidor, red y assets; identifica los tres cuellos de botella con evidencia, ubicaciones de código y costo visual. Para cada uno propone la modificación mínima nativa, mide antes/después bajo las mismas condiciones y conserva sólo mejoras sin regresiones. Itera un cambio por vez y registra cómo revertirlo. No refactorices ni rehagas mapa, no alteres probabilidades/persistencia/autoridad ni desactives feedback esencial; respeta fuente de verdad Rojo/Git y valida en móvil real y dos clientes. Informa mediana y percentil 95/99 de frame time (si disponibles), memoria, draw calls y tiempo de entrada; sin métricas inventadas. Si no tienes acceso a las capturas, entrega instrucciones y pendientes, no afirmes mejora.

**Orden inicial recomendado:** medir → geometría/partículas/audio/precarga selectiva → otras optimizaciones sólo si el perfil justifica. Presupuesto 16.7 ms a 60 FPS, 33.3 ms a 30 FPS. No confundir FPS medio con ausencia de stutter. La investigación no incluyó instalación o prueba en Studio.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
