---
category: agent-skills
reviewed_through: 2026-12-25
status: research
---

# Contexto, consumo y herramientas de agentes — riesgos primero

| Recurso | Función | Decisión |
|---|---|---|
| [Claude Code Setup](https://claude.com/marketplace/plugins/claude-code-setup) | Plugin del marketplace para recomendar hooks, skills, MCP y subagentes según el repo. | Interesante para Claude Code; revisa recomendaciones antes de activar cambios. No presupone paridad Codex. |
| [Claude-Mem](https://github.com/thedotmack/claude-mem) | Memoria entre sesiones mediante worker/local MCP o servicio alojado. | Sólo si perder contexto es un problema real; requiere revisar capturas, retención, borrado y sincronización; no incluir secretos. No es sustituto de documentación de proyecto. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Compresión de contexto, proxy o MCP. | Apache-2.0 según README. Sus benchmarks no prueban ahorro propio. Beacon por defecto, desactivable; el proxy es sensible porque procesa solicitudes. Usar datos ficticios y medir calidad, no sólo tokens. |
| [Task Observer / meta-skill](https://github.com/rebelytics/one-skill-to-rule-them-all) | Aprende de correcciones y propone mejoras a skills. | CC BY 4.0 declarado. Útil para trabajo repetido; cambios en skills requieren revisión y evidencia. |
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | Router/proxy entre proveedores y modelos. | **HOLD: no recomendar instalar.** La [advisory oficial](https://github.com/advisories/GHSA-hf57-cqmx-p4gr), CVE-2026-88062, indica gravedad crítica, versiones afectadas ≤3.8.50 y ninguna versión corregida listada al 25 dic. No afirmar que todas las versiones posteriores están afectadas ni seguras. Revisar advisories actuales y términos de proveedores, no usar para evadir cuotas o compartir código/credenciales. |

## Ahorro de contexto antes de instalar

[Guía oficial de costes de Claude Code](https://code.claude.com/docs/en/costs): dar instrucciones concisas y archivos exactos, evitar cargar repos completos, usar skills bajo demanda, consultar comandos de contexto/uso disponibles, compactar con una prioridad explícita y mantener conversaciones separadas para tareas independientes. Medir ahorro y calidad, no extrapolar porcentajes de otro equipo.

Para Codex/Antigravity: el mismo principio aplica pero no necesariamente los comandos; leer la documentación del agente. No habilitar proxies, hooks, memoria global ni enviar datos fuera del entorno sin revisión y aprobación.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
