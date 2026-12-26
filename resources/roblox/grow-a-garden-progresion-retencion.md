---
category: roblox
reviewed_through: 2026-12-26
status: research
---

# Qué aprender de Grow a Garden: progresión, eventos y retorno voluntario

[Reel de @yelik.dev (13 dic 2026)](https://www.instagram.com/reel/Dg5zPokoB2b/) según su descripción: crecimiento al estar desconectado, rotación de tienda cada cinco minutos, eventos climáticos con multiplicadores altos y actualizaciones sociales. Es una interpretación del creador, no una auditoría del juego. Las cifras de tiempo/multiplicador no se comprobaron en gameplay; tampoco atribuir causalidad a estas mecánicas. [Roblox confirmó el récord histórico de concurrencia del juego en junio de 2025](https://about.roblox.com/newsroom/2025/06/roblox-infrastructure-supporting-record-breaking-games), no qué causó su éxito.

| Idea general | Diseño responsable y medible |
|---|---|
| Progresión persistente | Si existe generación de recursos pasiva, permitir reanudar con un resumen claro. Evitar castigos por salir o perder una racha. Cálculo servidor, límites visibles, sin duplicación al reconectar. |
| Variedad de tienda | Rotaciones previsibles o catálogo de opciones desbloqueables, con información clara y vía alternativa de obtener objetos. Evitar escasez ficticia, obligación de entrar repetidamente y temporizadores agresivos. |
| Eventos de mundo | Cambiar ambiente, presentar retos gratuitos y bonificaciones claras durante ventanas razonables; asegurar experiencia normal fuera del evento. No copiar una lotería ni basar el avance en azar pagado. |
| Actualizaciones | Pequeños contenidos de calidad, retos cooperativos o mejoras del loop, calendario comunicable y posibilidad de disfrutar sin conectarse a una hora concreta. |

## Orden recomendado

1. Comprobar que el primer loop es divertido, entendible y funciona en móvil. Primero medir primera recompensa, segundo loop y salida.
2. Sólo después, probar una mejora de progresión voluntaria; comparar baseline con retorno D1/D7, tiempo mediano, éxito del primer loop y feedback cualitativo. No optimizar horas por sí mismas.
3. Una experiencia debe servir si alguien juega pocos minutos y se desconecta. Medir impacto económico y errores de persistencia; mantener precios y balances estables durante pruebas de UX.
4. Si hay elementos aleatorios que se adquieren con Robux o moneda comprable, atender [reglas de Roblox para artículos aleatorios de pago](https://create.roblox.com/docs/production/monetization/paid-random-items), restricciones por PolicyService y probabilidades explícitas. Preferir recompensas deterministas o gratuitas.

Fuentes técnicas: [Retención](https://create.roblox.com/docs/production/analytics/retention), [Onboarding](https://create.roblox.com/docs/production/game-design/onboarding), [Experimentos](https://create.roblox.com/docs/production/experiments). El playbook de 100 trucos ofrecido por el autor no se obtuvo; no se interactuó con su cuenta.

[← Índice](README.md) · [Inicio](../../README.md)
