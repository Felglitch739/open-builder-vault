---
category: roblox
reviewed_through: 2026-12-27
status: research
---

# Investigación adicional: jugabilidad, descubrimiento y retención

[Onboarding oficial (FTUE): objetivo inmediato → acción central → recompensa real → siguiente objetivo. Probar primero con jugadores nuevos sin explicarles nada. Hipótesis inicial: que puedan completar la primera acción y recibir feedback en menos de un minuto; medir, no tomarlo como regla universal.](https://create.roblox.com/docs/production/game-design/onboarding)

[Discovery oficial: una miniatura que muestre de qué va el juego y una experiencia distintiva ayudan a convertir impresiones en partidas. Evitar clones indistinguibles, promesas falsas y clickbait. No hay receta garantizada para volverse viral.](https://create.roblox.com/docs/discovery-faq)

[Analytics: instrumentar un embudo desde el servidor: spawn, primera acción, primera recompensa, primera mejora y segundo ciclo. Revisar caída por etapa, duración de sesión y retención D1/D7; comparar por dispositivo. Usar datos agregados, no identificar ni perfilar menores para presionar compras.](https://create.roblox.com/docs/production/analytics/funnel-events)

[Rendimiento: probar HUD y controles en Device Simulator y en un Android real (el emulador no mide memoria fielmente). Revisar MicroProfiler si hay caídas, reducir partículas/sombras costosas, evitar bucles por frame innecesarios y cargar contenido no esencial después. Medir tiempo hasta que se puede jugar, estabilidad de FPS y errores.](https://create.roblox.com/docs/performance-optimization/test-on-hardware)

[Seguridad y datos: monedas, inventario, mejoras y recompensas se calculan/validan en el servidor; el cliente solo solicita y reproduce feedback. Validar tipos, valores, permisos y frecuencia de RemoteEvents. Probar reconexión y sesiones simultáneas sin tocar datos reales.](https://create.roblox.com/docs/scripting/security/client-server-boundary)

## Mapa legible de simulador (26 dic 2026)

[Reel de PluginForge](https://www.instagram.com/reel/DhbpCrOKGz5/): muestra un lobby, parcelas personales, tiendas y una ruta de biomas sucesivos. Es un patrón común de orientación y progresión, no una receta universal de viralidad. El autor anuncia Game Builder (14 biomas, 280 modelos y efectos); no se corroboraron una ficha oficial inequívoca, licencia, precio o seguridad, así que queda como referencia visual, no instalación recomendada.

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

[← Índice de categoría](README.md) · [Inicio](../../README.md)
