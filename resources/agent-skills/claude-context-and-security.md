---
category: agent-skills
reviewed_through: 2026-12-25
selected_additions: 2026-12-30
status: research
---

# Contexto, consumo y herramientas de agentes — riesgos primero

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 9 fichas con imágenes</summary>

[Caveman](../../catalog/agent-skills/contexto.md#ficha-caveman) · [Ponytail](../../catalog/agent-skills/contexto.md#ficha-ponytail) · [RTK](../../catalog/agent-skills/contexto.md#ficha-rtk) · [Headroom](../../catalog/agent-skills/contexto.md#ficha-headroom) · [Claude-Mem](../../catalog/agent-skills/contexto.md#ficha-claude-mem) · [One Skill to Rule Them All](../../catalog/agent-skills/contexto.md#ficha-one-skill-to-rule-them-all) · [OmniRoute](../../catalog/agent-skills/contexto.md#ficha-omniroute) · [Elephant-Goldfish](../../catalog/agent-skills/plan.md#ficha-elephant-goldfish) · [Claude Code Setup](../../catalog/agent-skills/plan.md#ficha-claude-code-setup)

</details>
<!-- catalog:end -->

## Ahorrar tokens

Revisión documental del 30 de diciembre de 2026 · `research` · Sin pruebas locales. Las licencias cubren el software. El modelo y los servicios conectados pueden cobrar por uso.

### El agente explica cada paso tres veces

**Qué probar** · [Caveman](https://github.com/JuliusBrussee/caveman) · Apache-2.0 · Codex y Claude Code

**Ejemplo y límite** · Prueba primero la skill de respuestas breves. Pide solo causa, cambio y prueba. Conserva mensajes de error literales. El proxy opcional procesa tráfico del agente y requiere una revisión aparte.

### Un arreglo pequeño termina en cinco archivos nuevos

**Qué probar** · [Ponytail](https://github.com/DietrichGebert/ponytail) · MIT · Codex y Claude Code

**Ejemplo y límite** · Para corregir un formulario, busca primero el validador existente. Conserva pruebas y accesibilidad. Revisa los hooks del plugin. [Ejemplo en Roblox](../roblox/herramientas-y-repos-verificados-para-el-flujo-de-desarrollo.md).

### La terminal devuelve miles de líneas

**Qué probar** · [RTK](https://github.com/rtk-ai/rtk) · Apache-2.0 · CLI para agentes

**Ejemplo y límite** · Compara el resumen de una suite con la salida original. Si falta la causa, revisa el log completo. Sus hooks pueden reescribir comandos y algunas configuraciones envían contenido a modelos externos.

**Prueba rápida** — Repite una tarea desde el mismo commit en sesiones nuevas, con el mismo modelo y una sola herramienta distinta. Registra tokens de entrada y salida, coste total, reintentos y pruebas superadas. Si la respuesta se acorta pero necesitas tres turnos más, cuenta los tres.

## Elephant-Goldfish de Google

[Plugin oficial](https://github.com/google/elephant-goldfish-model) · [Entornos compatibles](https://github.com/google/elephant-goldfish-model/blob/main/docs/harnesses.md) · Apache-2.0 · `research` · 2026-12-30

**Elephant** conserva el contexto y redacta una especificación. Los revisores **Goldfish** reciben el borrador y las fuentes citadas sin la conversación anterior. Así pueden detectar decisiones que solo se entienden si estuviste en la conversación. Las revisiones adicionales pueden consumir más tokens.

Por ejemplo, el equipo acuerda en el chat que una reserva pendiente vence a los diez minutos. El borrador solo dice «liberar reservas vencidas». Un revisor independiente debería preguntar por el plazo, cuándo empieza y qué pasa si el pago llega justo al vencer.

1. Redacta el flujo esperado, sus excepciones y los criterios de aceptación.
2. Abre una sesión nueva por revisor. Comparte solo el borrador y las fuentes autorizadas. Verifica qué archivos y herramientas puede consultar cada sesión.
3. Pide que cada hallazgo cite una frase y proponga una prueba. Devuelve las dudas al autor antes de implementar.

Puedes ensayar este flujo manualmente en dos chats. El aislamiento depende del entorno, la memoria compartida y los permisos. Revisa la guía del plugin para Codex, ChatGPT o Antigravity antes de configurarlo.

## Otras herramientas de contexto

Revisión original del 25 de diciembre de 2026.

### [Claude Code Setup](https://claude.com/marketplace/plugins/claude-code-setup) · [Ficha](../../catalog/agent-skills/plan.md#ficha-claude-code-setup)

**Función** · Plugin del marketplace para recomendar hooks, skills, MCP y subagentes según el repo.

**Decisión** · Interesante para Claude Code; revisa recomendaciones antes de activar cambios. No presupone paridad Codex.

### [Claude-Mem](https://github.com/thedotmack/claude-mem) · [Ficha](../../catalog/agent-skills/contexto.md#ficha-claude-mem)

**Función** · Memoria entre sesiones mediante worker/local MCP o servicio alojado.

**Decisión** · Sólo si perder contexto es un problema real; requiere revisar capturas, retención, borrado y sincronización; no incluir secretos. No es sustituto de documentación de proyecto.

### [Headroom](https://github.com/headroomlabs-ai/headroom) · [Ficha](../../catalog/agent-skills/contexto.md#ficha-headroom)

**Función** · Compresión de contexto, proxy o MCP.

**Decisión** · Apache-2.0 según README. Sus benchmarks no prueban ahorro propio. Beacon por defecto, desactivable; el proxy es sensible porque procesa solicitudes. Usar datos ficticios y medir calidad, no sólo tokens.

### [Task Observer / meta-skill](https://github.com/rebelytics/one-skill-to-rule-them-all) · [Ficha](../../catalog/agent-skills/contexto.md#ficha-one-skill-to-rule-them-all)

**Función** · Aprende de correcciones y propone mejoras a skills.

**Decisión** · CC BY 4.0 declarado. Útil para trabajo repetido; cambios en skills requieren revisión y evidencia.

### [OmniRoute](https://github.com/cheaper-inference/OmniRoute) · [Ficha](../../catalog/agent-skills/contexto.md#ficha-omniroute)

**Función** · Router/proxy entre proveedores y modelos.

**Decisión** · **HOLD: no recomendar instalar.** La [advisory oficial](https://github.com/advisories/GHSA-hf57-cqmx-p4gr), CVE-2026-88062, indica gravedad crítica, versiones afectadas ≤3.8.50 y ninguna versión corregida listada al 25 dic. No afirmar que todas las versiones posteriores están afectadas ni seguras. Revisar advisories actuales y términos de proveedores, no usar para evadir cuotas o compartir código/credenciales.

## Ahorro de contexto antes de instalar

[Guía oficial de costes de Claude Code](https://code.claude.com/docs/en/costs): dar instrucciones concisas y archivos exactos, evitar cargar repos completos, usar skills bajo demanda, consultar comandos de contexto/uso disponibles, compactar con una prioridad explícita y mantener conversaciones separadas para tareas independientes. Medir ahorro y calidad, no extrapolar porcentajes de otro equipo.

Para Codex/Antigravity: el mismo principio aplica pero no necesariamente los comandos; leer la documentación del agente. No habilitar proxies, hooks, memoria global ni enviar datos fuera del entorno sin revisión y aprobación.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
