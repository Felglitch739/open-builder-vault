---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Roblox Analytics: detectar en qué paso se van los jugadores (25 dic 2026)

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [AnalyticsService](../../catalog/roblox/analitica.md#ficha-analyticsservice)
<!-- catalog:end -->

@oksitaine, reel del 15 nov 2026. Explica los embudos de Roblox; en su caso reporta que cuatro de cinco jugadores de consola abandonaban su tutorial. Es su ejemplo; no implica que otras experiencias tengan esa tasa de abandono. [Ver publicación](https://www.instagram.com/reel/DfyuNtjSTe1/)

PRIORIDAD ALTA · No hay que instalar otra skill/MCP ni contratar analítica externa. Roblox AnalyticsService ofrece eventos nativos de onboarding, progresión, tienda, economía y eventos personalizados. El panel de Funnel permite comparar conversiones por plataforma (móvil, PC, consola) y cohorte. Documentación oficial: [Ver fuente](https://create.roblox.com/docs/production/analytics/funnel-events)

Ejemplo de embudo para un simulador: 1. Player Joined; 2. First Action Accepted (servidor valida la acción); 3. First Reward Awarded (inventario actualizado); 4. First Reward Used (uso/equip confirmado); 5. First Progress Earned (beneficio real acreditado). Medir el tiempo y porcentaje que llega a cada etapa; no inventar conversiones.

Hipótesis de UX: si una pantalla muestra la meta siguiente junto a un premio ya obtenido, un jugador podría confundirlos. Probar en teléfono con perfil nuevo y sin instrucciones. Si falla, mostrar el nombre de la recompensa real, separar la siguiente meta y hacer visible la acción que desbloquea el siguiente ciclo. No introducir tutoriales ni cambiar balance sin evidencia.

Implementación propuesta: LogOnboardingFunnelStepEvent(player, step, stepName), al confirmar milestones reales desde servidor, no al mero clic; proteger RemoteEvents y evitar duplicados (sin modificar lógica de juego). Roblox ignora repeticiones para conversión pero consumen cuota; al registrar un paso posterior marca automáticamente los anteriores, así que no mezclar hitos opcionales o fuera de orden en el mismo embudo. Si los jugadores pueden repetir la primera acción antes de completar el equipamiento o uso de la recompensa, medirlo como evento independiente. En Studio usar mock/registro para validar; Analytics sólo recibe eventos en juegos publicados y de servidor. Creator Dashboard → Analytics → Funnel → View Events para validar; gráficas suelen tardar 24 h. No publicar ni instrumentar sin autorización.

Después de confirmar un abandono con suficientes jugadores, usar Observability → Sessions para comparar sesiones cortas, plataforma, versión, FPS/memoria y errores; diferenciar tutorial confuso de crash/performance. Revisar D1/D7 junto a embudo (no confundir conversión con retención). [Ver fuente](https://create.roblox.com/docs/production/analytics/observability)

[API oficial y firmas:](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService)

[Validación de eventos y tiempo de aparición:](https://create.roblox.com/docs/production/analytics/event-types)

[← Índice de categoría](README.md) · [Inicio](../../README.md)
