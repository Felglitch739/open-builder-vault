---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Investigación adicional: jugabilidad, descubrimiento y retención

[Onboarding oficial (FTUE): objetivo inmediato → acción central → recompensa real → siguiente objetivo. Probar primero con jugadores nuevos sin explicarles nada. Hipótesis inicial: que puedan completar la primera acción y recibir feedback en menos de un minuto; medir, no tomarlo como regla universal.](https://create.roblox.com/docs/production/game-design/onboarding)

[Discovery oficial: una miniatura que muestre de qué va el juego y una experiencia distintiva ayudan a convertir impresiones en partidas. Evitar clones indistinguibles, promesas falsas y clickbait. No hay receta garantizada para volverse viral.](https://create.roblox.com/docs/discovery-faq)

[Analytics: instrumentar un embudo desde el servidor: spawn, primera acción, primera recompensa, primera mejora y segundo ciclo. Revisar caída por etapa, duración de sesión y retención D1/D7; comparar por dispositivo. Usar datos agregados, no identificar ni perfilar menores para presionar compras.](https://create.roblox.com/docs/production/analytics/funnel-events)

[Rendimiento: probar HUD y controles en Device Simulator y en un Android real (el emulador no mide memoria fielmente). Revisar MicroProfiler si hay caídas, reducir partículas/sombras costosas, evitar bucles por frame innecesarios y cargar contenido no esencial después. Medir tiempo hasta que se puede jugar, estabilidad de FPS y errores.](https://create.roblox.com/docs/performance-optimization/test-on-hardware)

[Seguridad y datos: monedas, inventario, mejoras y recompensas se calculan/validan en el servidor; el cliente solo solicita y reproduce feedback. Validar tipos, valores, permisos y frecuencia de RemoteEvents. Probar reconexión y sesiones simultáneas sin tocar datos reales.](https://create.roblox.com/docs/scripting/security/client-server-boundary)

[← Índice de categoría](README.md) · [Inicio](../../README.md)
