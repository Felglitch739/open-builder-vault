---
category: agent-skills
reviewed_through: 2026-12-30
status: research
---

# Arquitectura frontend y fuentes para aprender del código

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 13 fichas con imágenes</summary>

[Screen Relay](../../catalog/agent-skills/plan.md#ficha-screen-relay) · [Bulletproof React](../../catalog/agent-skills/arquitectura.md#ficha-bulletproof-react) · [Patterns.dev](../../catalog/agent-skills/arquitectura.md#ficha-patterns-dev) · [Patterns.dev Skills](../../catalog/agent-skills/arquitectura.md#ficha-patterns-dev-skills) · [Laws of UX](../../catalog/agent-skills/arquitectura.md#ficha-laws-of-ux) · [Radix Primitives](../../catalog/agent-skills/arquitectura.md#ficha-radix-primitives) · [Refactoring UI](../../catalog/agent-skills/arquitectura.md#ficha-refactoring-ui) · [Pele](../../catalog/agent-skills/arquitectura.md#ficha-pele) · [Refero Styles](../../catalog/agent-skills/arquitectura.md#ficha-refero-styles) · [Flow](../../catalog/agent-skills/movil.md#ficha-flow) · [GoCycling](../../catalog/agent-skills/movil.md#ficha-gocycling) · [Swift Pieces](../../catalog/agent-skills/movil.md#ficha-swift-pieces) · [Quadrim](../../catalog/agent-skills/movil.md#ficha-quadrim)

</details>
<!-- catalog:end -->

### [Bulletproof React](https://github.com/alan2207/bulletproof-react) · [Ficha](../../catalog/agent-skills/arquitectura.md#ficha-bulletproof-react)

**Qué aporta** · Ejemplo de organización React por features, capas y pruebas.

**Recomendación** · Referencia, no migración obligatoria de un proyecto existente.

### [Patterns.dev](https://www.patterns.dev/) · [Ficha](../../catalog/agent-skills/arquitectura.md#ficha-patterns-dev)

**Qué aporta** · Patrones JS, rendering, rendimiento y frameworks.

**Recomendación** · Fuente técnica; también [skills del proyecto](https://github.com/PatternsDev/skills).

### [Laws of UX](https://lawsofux.com/) · [Ficha](../../catalog/agent-skills/arquitectura.md#ficha-laws-of-ux)

**Qué aporta** · Heurísticas de interacción y carga cognitiva.

**Recomendación** · Aplicar por problema, validar con usuarios; no tratar como ley matemática.

### [Radix Primitives](https://www.radix-ui.com/primitives) · [Ficha](../../catalog/agent-skills/arquitectura.md#ficha-radix-primitives)

**Qué aporta** · Primitivas React headless, foco, teclado y WAI-ARIA.

**Recomendación** · Base de sistema de diseño, separar semántica de estilo.

### [Refactoring UI](https://refactoringui.com/) · [Ficha](../../catalog/agent-skills/arquitectura.md#ficha-refactoring-ui)

**Qué aporta** · Libro/referencia para jerarquía, color y espaciado.

**Recomendación** · Recurso de pago con extractos; probar material disponible antes de adquirir.

### [Pele](https://pele.run/) · [Ficha](../../catalog/agent-skills/arquitectura.md#ficha-pele)

**Qué aporta** · Render de diagramas Mermaid como SVG con temas CSS.

**Recomendación** · Adecuado para arquitectura, docs y componentes de diagrama; validar output y licencia.

### [screen-relay](https://github.com/vercel-labs/screen-relay) · [Ficha](../../catalog/agent-skills/plan.md#ficha-screen-relay)

**Qué aporta** · Streaming y control de escritorio de baja latencia para agentes.

**Recomendación** · Experimental según origen; permisos de alto impacto, limitar superficie, localhost y sesión de prueba. Nunca exponer escritorios o credenciales a terceros.

### [Refero Styles](https://styles.refero.design/) · [Ficha](../../catalog/agent-skills/arquitectura.md#ficha-refero-styles)

**Qué aporta** · Referencias de productos convertidas a DESIGN.md legible por agentes.

**Recomendación** · Inspiración de tokens/estructura; adaptar a una identidad original, no clonar marca.

## Código de productos móviles como referencia (no kits React)

- [Flow](https://github.com/Flow-Tube/Flow): Jetpack Compose, Material 3, navegación y estados; GPL-3.0. Estudiar arquitectura, no copiar código a un producto cerrado ni usarlo para obtener contenido sin autorización.
- [GoCycling](https://github.com/AnthonyH93/GoCycling): SwiftUI, Core Location, MapKit, Core Data; entender flujos de tracking y persistencia; comprobar permiso/licencia de reutilización.
- [Swift Pieces](https://github.com/Saivion/SwiftPieces): componentes SwiftUI con motion/haptics y estados, documentación de integración. Es nativo iOS, no React web; comprobar licencia.
- [Quadrim](https://github.com/evermeer/Quadrim): juego 3D con cubo 4×4×4 y documentación de decisiones asistidas por agente; estudiar la trazabilidad, no reutilizar assets/código sin revisar licencia.

Fuente histórica: [carrusel de apps](https://www.instagram.com/p/DfmjzoGiG_9/). Se comprobaron las fuentes upstream por separado. No instalar ni ejecutar estos proyectos para una tarea que sólo necesita referencias.

## Wrappli — sitios web como APKs Android (30 dic 2026)

- [Fuente: reel de @gittrend.io](https://www.instagram.com/reel/DhFCOC1Ove9/), caption observado. [Repo oficial arikw/wrappli](https://github.com/arikw/wrappli), Android 10+; aplicación gratuita de código abierto, no skill ni framework para generar código nativo desde una web. Disponible desde [releases](https://github.com/arikw/wrappli/releases) y vía Obtainium; F-Droid planeado según README.
- Crea en el teléfono una APK individual por sitio, con package ID propio, icono/nombre y sesión WebView aislada, sin compilación desde cero por cada sitio. Permite cuentas separadas, permisos y rutas de VPN/firewall por app. [Arquitectura](https://github.com/arikw/wrappli/blob/master/docs/DEVELOPMENT.md): manager en Kotlin/Compose; shell WebView; motor JVM que modifica y firma un template; lector de Web App Manifest.
- [Licencia y condiciones](https://github.com/arikw/wrappli/blob/master/LICENSING.md): GPL-3.0-or-later, uso comercial permitido respetando GPL; distribuir derivados requiere código correspondiente bajo GPL, o acuerdo comercial separado. No asumir que basta con cambiar el icono para redistribuir un producto cerrado.
- Limitaciones: no convierte el frontend en UI nativa, faltan APIs PWA como background sync y badging, no garantiza OAuth ni capacidades de cámara/notificaciones de cada sitio. Push depende del sitio y permisos; el autor describe un servicio mediante Mozilla. El respaldo guarda clave de firma y configuración, no sesiones. Perder la clave impide actualizar APKs existentes.
- **Prioridad media: prototipos y pruebas personales**, no POS de producción ni canal de distribución para clientes sin revisar. Verificar firmas/attestation de APK oficial, permisos, System WebView actualizado; no instalar APKs de agregadores ni usar cuentas/datos reales hasta validar. Probar en web demo con cuenta ficticia: login, navegación, back, pantalla móvil, offline, permisos, enlaces externos y sesión aislada. Para producción, comparar una PWA, TWA/Capacitor o frontend nativo según requisitos de dispositivo, soporte y licencias. No confundir aislamiento de sesiones con auditoría de seguridad.
- No instalado ni ejecutado; evaluación documental.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
