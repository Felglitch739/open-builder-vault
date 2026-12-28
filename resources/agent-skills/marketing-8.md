---
category: agent-skills
reviewed_through: 2026-12-28
status: research
---

# Marketing (8)

> Contexto de procedencia: [Fuente: @codehype_ y @harisahmad.ai, carrusel del 10 dic 2026. Revisado 25 dic 2026. El título dice 30, pero cinco diapositivas contienen ocho nombres cada una: 40 en total. El post no enlaza repos individuales; abajo se identifican coincidencias verificadas y alternativas cuando el nombre es ambiguo. No todos son skills autónomos ni compatibles de forma idéntica con Antigravity.](https://www.instagram.com/p/DgxErDzEwzA/)

[Copywriting.skill, ContentStrategy, SEOAudit.skill, MarketingPsychology, AISEO.skill, PricingStrategy, ProgrammaticSEO y A/BTesting.skill — el paquete coreyhaines31/marketingskills (MIT) contiene las ocho correspondencias: copywriting, content-strategy, seo-audit, marketing-psychology, ai-seo, pricing (antes pricing-strategy), programmatic-seo y ab-testing (antes ab-test-setup). Codex figura entre sus agentes; verificar instalación con Antigravity. No son ocho paquetes independientes. Primero configurar product-marketing con cliente ideal, propuesta real, marca, evidencia y competencia; después copywriting/SEO para productos SaaS y content-strategy/social para comunidades. AI SEO no garantiza menciones; pSEO solo para páginas útiles con contenido distinto y datos reales; A/B requiere volumen y medición; evitar manipulación y claims sin respaldo.](https://github.com/coreyhaines31/marketingskills)

## Revisión ampliada: Marketing Council — 28 dic 2026

[Fuente: Aprende Inteligencia Artificial, reel en Facebook](https://www.facebook.com/reel/1419839606694918). Las pistas (53 skills, consejo de 12 referentes) coinciden con el [repositorio coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), ya registrado. MIT, Claude Code y Codex documentados. El catálogo oficial se amplió a 53 skills al consultar; no son 53 servicios ni todos tienen datos externos. Algunas tareas generan planes; consultar acceso real antes de ejecutar.

[marketing-council](https://github.com/coreyhaines31/marketingskills/blob/main/skills/marketing-council/SKILL.md) simula perspectivas basadas en las obras de doce expertos. Para una decisión ordinaria, elegir 3–5 enfoques y un disidente: April Dunford (posicionamiento), Alex Hormozi (oferta), Seth Godin (valor y audiencia), Ogilvy/Ann Handley (copy y contenido), Hopkins (medición). Los doce sólo para decisiones grandes. No son las personas reales ni un aval; fundamentar en fuentes y no inventar citas ni métricas.

### Cómo usarlo
1. Configurar `product-marketing`: archivo `.agents/product-marketing.md` separado por proyecto; oferta, audiencia, voz, competencia, pruebas, restricciones.
2. Seleccionar una pregunta estratégica específica para el consejo, pedir diferencias y supuestos. Convertir la recomendación en un experimento barato con indicador y criterio de descarte.
3. Pasar a una skill de ejecución: `copywriting`, `offers`, `pricing`, `social`, `content-strategy`, `community-marketing`, `onboarding`, `analytics` según la tarea.
4. Para revisar el catálogo, el README señala `npx skills add coreyhaines31/marketingskills --list`. Una vez revisada la skill y autorizada su instalación local, ejemplo selectivo para Claude Code: `npx skills add coreyhaines31/marketingskills --skill product-marketing marketing-council -a claude-code`. Para Codex seleccionar su agente compatible. No instalar todas ni usar modo global sin necesidad; evitar duplicados por plugin y CLI. Verificar versión/archivos y permisos antes de ejecutar.

**Prompt original:** «Lee el contexto real del proyecto y convoca 3–5 marcos de marketing adecuados a esta decisión. Incluye un punto de vista disidente. Separa evidencia, hipótesis y datos que faltan. Propón una sola decisión, un experimento barato y su métrica de éxito. No suplantar a expertos ni generar cifras, claims, reseñas, escasez ni ofertas ficticias; no publicar o contactar personas ni comprar anuncios sin autorización.»



No se ejecutó ni instaló el paquete. No se comentó el reel para obtener enlaces.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
