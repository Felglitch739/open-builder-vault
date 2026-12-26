---
category: ui-ux
reviewed_through: 2026-12-25
status: research
---

# Componentes React y registros shadcn — biblioteca comparada

Revisión del catálogo histórico (nov–dic 2026), contrastada con sitios/repos oficiales el 25 dic 2026. Son opciones, no dependencias obligatorias. No se instaló ni ejecutó ninguna biblioteca.

| Recurso | Qué resuelve | Uso / condiciones |
|---|---|---|
| [Motion Primitives](https://github.com/ibelick/motion-primitives) | Transiciones, revelados, componentes Motion + Tailwind. | Buena referencia para React; repo en beta; el dominio original no abrió en la búsqueda, se comprobó el README upstream. |
| [Kokonut UI](https://kokonutui.com/) | React, UI y componentes para apps de IA: botones, chat, tarjetas. | Código abierto anunciado, CLI/MCP, Pro aparte; revisar estilo y licencia por componente. |
| [Watermelon UI](https://ui.watermelon.sh/) | Galería, dashboards, secciones y registro shadcn. | [Fuente del catálogo](https://github.com/WatermelonCorp/watermelon-platform); docs y código upstream comprobados via búsqueda; API/MCP. |
| [Arc UI](https://uiarc.dev/) | Microinteracciones cuidadas y bloques complejos, CLI/MCP. | v2: 224 componentes/110 bloques totales en el sitio; [precios](https://uiarc.dev/pricing): 123 componentes y 15 bloques libres, Pro $149/año o $249 una vez. |
| [Bencho](https://bencho.dev/) | Componentes React interactivos, gráficas y pequeñas reacciones. | Explorar antes de implementar; comprobar derechos del recurso y si se requiere plan/pago. |
| [Ingot UI](https://ingotui.com/) | Catálogo enterprise, dashboards, charts, React/Figma y MCP. | Útil para pantallas de operación densas; Free parcial; planes premium. |
| [HorizonX](https://horizonx.so/) | Kits, texturas, shaders y diseños de Figma para páginas. | Producto premium; versión sin suscripción no verificada. |
| [Jiro Build](https://jiro.build/) | Referencias de plantillas y prompts de diseño para agentes. | Catálogo comercial; no asumir que cada plantilla ofrece código libre. |
| [Componentry](https://componentry.dev/) | Componentes React/Tailwind/Motion editables a través de shadcn CLI. | Buen candidato para un efecto preciso. |
| [Spell UI](https://spell.sh/) | Efectos visuales, textos, gradientes y componentes React. | Referencia y código; comprobar licencia/plan por elemento antes de copiar. |
| [BagUI](https://www.bagui.pro/) | Bloques React/shadcn para SaaS: héroes, tablas, pricing, dashboards. | Registro/MCP; comprobar compatibilidad React/Tailwind y acceso por bloque. |
| [TripleD UI](https://ui.tripled.work/) | Componentes, páginas y bloques shadcn con Motion. | Sitio identificado, detalles del catálogo y licencia no revalidados; no asumir que sigue gratis en beta. |
| [Magic UI](https://magicui.design/) | Efectos React/TS/Tailwind/Motion para interfaces y landings. | Núcleo libre, Pro de bloques/plantillas separado; no agregar de forma masiva. |
| [Aceternity UI](https://ui.aceternity.com/) | Componentes, landings, 3D, interacciones y MCP. | Free parcial y All-Access; revisar condiciones, no etiquetar catálogo entero como MIT. |
| [Animate UI](https://animate-ui.com/) | Primitivas animadas para Radix, Base UI y React Aria. | [MIT + Commons Clause](https://github.com/imskyleen/animate-ui/blob/main/LICENSE.md): admite usos de aplicaciones con condiciones; restringe la redistribución de componentes originales. Revisar imports, accesibilidad y compatibilidad. |
| [21st.dev](https://21st.dev/) | Referencias, componentes, Taste, canvas y flujos para agentes. | El producto evolucionó desde el marketplace; revisar autor, licencia, plan y código de cada resultado. |

## Recomendación de selección

- SaaS/dashboards: **Radix/shadcn como base + Arc o Ingot** (un componente a la vez).
- Landing y portafolio: **Motion Primitives o Magic UI**, Aceternity/React Bits sólo para efectos que refuercen la narrativa.
- Mejorar diálogos y controles sin reescribir: Animate UI si coincide con primitives ya usadas.
- Calidad del código: inspeccionar fuente, dependencias, licencia, estados de error, foco, contraste, mobile y reduced motion. Nunca ejecutar un comando de registro desconocido sin revisar lo que instala.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
