---
category: roblox
reviewed_through: 2026-12-26
status: research
---

# Roblox Discovery: explore → expand (sin hacks)

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

**Fuente de inspiración:** [Alosooo, TikTok, parte 1](https://www.tiktok.com/@muellqwix6s/video/7721683340151049494). En las escenas revisadas, el autor sugiere que Roblox prueba el juego con grupos pequeños y lo amplía si hacen clic, se quedan y regresan; muestra cifras de audiencia e ingresos que no verificamos. Su supuesto «trust score» no es una métrica oficial publicada (el propio video lo advierte). No existe un método comprobado para forzar el algoritmo.

## Qué sí confirma Roblox

Según [Discovery oficial](https://create.roblox.com/docs/discovery) y [FAQ de Discovery](https://create.roblox.com/docs/discovery-faq):

- **Retrieval:** selecciona juegos candidatos; tráfico legítimo de amigos, búsqueda, anuncios o redes puede acelerar la consideración inicial.
- **Ranking:** personaliza recomendaciones; el comportamiento de jugadores adquiridos orgánicamente desde Recommended for You es lo que determina las señales de este canal. No mezclar publicidad con la conversión orgánica.
- **Explore → expand:** ante una actualización o un juego nuevo pueden aparecer nuevas cohortes; si su comportamiento es bueno, es más probable que se amplíe la distribución. No hay garantía de alcance ni cantidad fija de jugadores.
- **Señales prioritarias:** play-through rate (impresión → partida), first-play bounce (salidas durante los primeros 60 s y 61–180 s), días jugados por usuario y tiempo jugado por usuario (máximo 60 min/día para esa señal). También cuentan sesiones calificadas, juego voluntario con amigos y gasto por usuario; no maximizar gasto o permanencia artificial.
- Las métricas cambian por cohortes, competencia, estacionalidad y actualizaciones. El ranking no es un número público de confianza.

## Qué hacer esta semana (cuando esté listo para pruebas)

### PTR bajo

**Experimento** · Miniaturas originales que representen el verdadero loop; activar personalización si está disponible

**Evidencia** · Impresiones y PTR por fuente

### Bounce inicial alto

**Experimento** · Observar a 5–10 jugadores nuevos sin coaching; eliminar pasos que no aportan antes de la primera recompensa

**Evidencia** · Salidas <60 s / 61–180 s, embudo y errores

### Play days / playtime bajos

**Experimento** · Hacer entretenido el ciclo principal y dar un objetivo comprensible para la próxima sesión

**Evidencia** · D1, D7, días jugados, duración real

### Retención dispar por dispositivo

**Experimento** · Revisar carga, controles táctiles y rendimiento real

**Evidencia** · Embudo móvil vs PC, FPS y errores

Las 5–10 pruebas son una sugerencia cualitativa, no tamaño estadístico suficiente. Para evaluar cambios de producto comparar cohortes similares, fecha/versión, dispositivo, fuente, impresiones y volumen; no atribuir causalidad a un día de tráfico. Dejar madurar D7 antes de interpretarlo.

**Panel:** Creator Hub → Analytics → Acquisition → Home Recommendations. Consultar [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), [Retention](https://create.roblox.com/docs/production/analytics/retention), [Thumbnail personalization](https://create.roblox.com/docs/production/publishing/thumbnails) y [estrategias de Roblox](https://create.roblox.com/docs/get-started/strategies). Comparar benchmarks de juegos similares del propio panel, no porcentajes universales vendidos en redes.

No bots, AFK artificial, clicks falsos, miniaturas engañosas, compras forzadas, spam ni promesas de viralidad. Sin instalar herramientas externas; la analítica es nativa.

## Prompt de auditoría

> Lee el loop y los eventos actuales. Diseña una auditoría de FTUE y Discovery, con una hipótesis medible por iteración. Separa tráfico orgánico desde Home de otras fuentes; registra versión/cohorte/dispositivo y utiliza eventos confirmados por servidor. Prioriza el primer resultado, el siguiente objetivo y las salidas tempranas. Propón variantes de miniatura honestas y cambios mínimos, sin alterar economía ni publicar sin aprobación. No inventes métricas si el juego aún no tiene usuarios.

Ver también [funnel analytics](roblox-analytics-detectar-en-que-paso-se-van-los-jugadores-25-dic-2026.md).

[← Índice de categoría](README.md) · [Inicio](../../README.md)
