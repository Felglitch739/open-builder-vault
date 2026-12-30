---
category: agent-skills
reviewed_through: 2026-12-28
status: research
---

# Marketing (8)

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 11 fichas con imágenes</summary>

[Marketing Skills](../../catalog/marketing/estrategia.md#ficha-marketing-skills) · [Marketing Council](../../catalog/marketing/estrategia.md#ficha-marketing-council) · [Product Marketing](../../catalog/marketing/estrategia.md#ficha-product-marketing) · [Content Strategy](../../catalog/marketing/estrategia.md#ficha-content-strategy) · [Copywriting](../../catalog/marketing/estrategia.md#ficha-copywriting) · [Marketing Psychology](../../catalog/marketing/estrategia.md#ficha-marketing-psychology) · [SEO Audit](../../catalog/marketing/crecimiento.md#ficha-seo-audit) · [AI SEO](../../catalog/marketing/crecimiento.md#ficha-ai-seo) · [Programmatic SEO](../../catalog/marketing/crecimiento.md#ficha-programmatic-seo) · [Pricing](../../catalog/marketing/crecimiento.md#ficha-pricing) · [A/B Testing](../../catalog/marketing/crecimiento.md#ficha-a-b-testing)

</details>
<!-- catalog:end -->

> [Carrusel original de @codehype_ y @harisahmad.ai](https://www.instagram.com/p/DgxErDzEwzA/) · 10 dic 2026. Las cinco listas suman 40 nombres, aunque el título anuncia 30. El carrusel no enlaza los repos. Indicamos las coincidencias probables y alternativas. La compatibilidad con Antigravity varía.

<img src="../../assets/skills/copywriting.svg" width="32" align="absmiddle" alt=""> **Copywriting** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/estrategia.md#ficha-copywriting)

<img src="../../assets/skills/content-strategy.svg" width="32" align="absmiddle" alt=""> **Content Strategy** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/estrategia.md#ficha-content-strategy)

<img src="../../assets/skills/seo-audit.svg" width="32" align="absmiddle" alt=""> **SEO Audit** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/crecimiento.md#ficha-seo-audit)

<img src="../../assets/skills/marketing-psychology.svg" width="32" align="absmiddle" alt=""> **Marketing Psychology** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/estrategia.md#ficha-marketing-psychology)

<img src="../../assets/skills/ai-seo.svg" width="32" align="absmiddle" alt=""> **AI SEO** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/crecimiento.md#ficha-ai-seo)

<img src="../../assets/skills/pricing.svg" width="32" align="absmiddle" alt=""> **Pricing** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/crecimiento.md#ficha-pricing)

<img src="../../assets/skills/programmatic-seo.svg" width="32" align="absmiddle" alt=""> **Programmatic SEO** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/crecimiento.md#ficha-programmatic-seo)

<img src="../../assets/skills/a-b-testing.svg" width="32" align="absmiddle" alt=""> **A/B Testing** · [Fuente](https://github.com/coreyhaines31/marketingskills) · [Ficha](../../catalog/marketing/crecimiento.md#ficha-a-b-testing)

El paquete coreyhaines31/marketingskills (MIT) contiene las ocho correspondencias: copywriting, content-strategy, seo-audit, marketing-psychology, ai-seo, pricing (antes pricing-strategy), programmatic-seo y ab-testing (antes ab-test-setup). Codex figura entre sus agentes; verificar instalación con Antigravity. No son ocho paquetes independientes. Primero configurar product-marketing con cliente ideal, propuesta real, marca, evidencia y competencia; después copywriting/SEO para productos SaaS y content-strategy/social para comunidades. AI SEO no garantiza menciones; pSEO solo para páginas útiles con contenido distinto y datos reales; A/B requiere volumen y medición; evitar manipulación y claims sin respaldo.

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
