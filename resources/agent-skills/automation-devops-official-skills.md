---
category: agent-skills
reviewed_through: 2026-12-26
status: research
---

# Automatización y DevOps: skills oficiales para agentes

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 4 fichas con imágenes</summary>

[n8n Skills](../../catalog/agent-skills/infra.md#ficha-n8n-skills) · [Supabase Agent Skills](../../catalog/agent-skills/infra.md#ficha-supabase-agent-skills) · [Docker Skills](../../catalog/agent-skills/infra.md#ficha-docker-skills) · [Cloudflare Skills](../../catalog/agent-skills/infra.md#ficha-cloudflare-skills)

</details>
<!-- catalog:end -->

Fuente inicial: [48 Antigravity skills — @madetoscale2026, 24 dic 2026](https://www.instagram.com/reel/DhVkjwQxBia/). El video anuncia 6 categorías de ocho. Se observaron Superpowers, repos de seguridad/marketing, Remotion y un bloque de automatización con n8n, Supabase, Docker y Cloudflare. No se obtuvo una lista completa legible de las 48 etiquetas ni el documento ofrecido por DM. Cinco categorías ya tienen [notas de 40 skills](README.md); las cuatro siguientes son **referencias oficiales investigadas a partir del bloque adicional**, no atribución de ocho nombres exactos al reel.

### [n8n-io/skills](https://github.com/n8n-io/skills) · [Ficha](../../catalog/agent-skills/infra.md#ficha-n8n-skills)

**Para qué sirve** · Crear y mantener workflows, expresiones, manejo de errores, credenciales, lifecycle, debugging y agentes.

**Licencia / compatibilidad** · Apache-2.0; repo documenta Codex y MCP. 14 skills de capacidad y una meta-skill; el MCP requiere instancia compatible, acceso y permisos de cuenta.

### [Supabase Agent Skills](https://github.com/supabase/agent-skills) · [Ficha](../../catalog/agent-skills/infra.md#ficha-supabase-agent-skills)

**Para qué sirve** · RLS, Auth, database y buenas prácticas PostgreSQL; actualizar decisiones contra docs.

**Licencia / compatibilidad** · MIT, [página oficial](https://supabase.com/features/agent-skills) documenta Codex. No sustituye auditoría de políticas ni pruebas de migración.

### [Docker skills](https://github.com/docker/skills) · [Ficha](../../catalog/agent-skills/infra.md#ficha-docker-skills)

**Para qué sirve** · Dockerfile, Compose, builds, optimización, troubleshooting y sandboxing.

**Licencia / compatibilidad** · Apache-2.0; Codex y Antigravity figuran como objetivos en repo. La plataforma Docker y servicios de terceros tienen sus propias condiciones.

### [Cloudflare skills](https://github.com/cloudflare/skills) · [Ficha](../../catalog/agent-skills/infra.md#ficha-cloudflare-skills)

**Para qué sirve** · Workers, Agents SDK, plataformas y configuración de Cloudflare.

**Licencia / compatibilidad** · Apache-2.0; plugin Codex existe, MCP separado o nativo según host, posibles cuentas/costes. No habilitar permisos ni desplegar por defecto.

## Prioridad

1. Supabase si ya se usa para datos en un proyecto: revisar RLS, roles, Auth y migraciones con entorno local/sandbox.
2. n8n cuando haya workflow repetitivo claro y un servicio disponible. Planear primero los datos, permisos, retries, idempotencia y errores; probar con datos sintéticos antes de activar automatización. Los conectores y acciones de envío necesitan autorización.
3. Docker cuando haga falta reproducibilidad de dev y despliegue. No agregar contenedores si el flujo actual ya cubre la necesidad.
4. Cloudflare sólo para una necesidad concreta de sus servicios. Revisar límites/planes y evitar cambiar DNS, producción o claves durante investigación.

Las licencias de los repos cubren su código/instrucciones, no garantizan que sus servicios asociados sean gratuitos. Verificar los archivos SKILL.md de interés, versión, permisos e integraciones antes de instalación; no instalar los cuatro paquetes indiscriminadamente. Antigravity requiere validación por skill y runtime. No se instaló ni conectó ningún MCP.

[← Índice](README.md) · [Inicio](../../README.md)
