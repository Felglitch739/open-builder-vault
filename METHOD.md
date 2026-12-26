# Método de curación

Esta biblioteca documenta **qué usar, para qué, cuándo y con qué límites**. No es un paquete de instalación ni una auditoría de seguridad.

## Flujo

1. Identificar el recurso de una referencia pública. Si no se puede leer el contenido, dejarlo pendiente; no atribuir nombres por intuición.
2. Consultar fuentes primarias: repositorio, docs, licencia, versión y proveedor original.
3. Deduplicar por URL canónica. Agregar la nueva referencia a una nota existente cuando corresponda.
4. Documentar propósito, compatibilidad, costes, permisos, riesgos y un ejemplo concreto. Priorizar alternativas nativas y herramientas ya disponibles.
5. Distinguir evidencia documental de pruebas. Cuando se pruebe, anotar versión, OS, entorno, pasos y limitaciones.
6. Revisar cambios antes de integrar. Los datos de proyectos privados, credenciales y clientes nunca pertenecen a una nota pública.

## Estados

| Estado | Significado |
|---|---|
| research | Descripción consultada en fuentes; no ejecución validada. |
| tested | Hay prueba reproducible y evidencia; no implica seguridad absoluta. |
| hold | Compatibilidad, licencia o requisitos pendientes. |
| skip | Duplicado, no aporta valor o no cumple las condiciones. |

**Licencia:** cada proyecto referenciado conserva sus propias condiciones. Un repo público no equivale a código libre. No redistribuir fuentes o assets sin verificar permisos.

**Coste:** distinguir software libre, plan limitado, licencia comercial, créditos y cuenta externa. Etiquetar fecha de consulta.

**Privacidad:** usar datos sintéticos y entornos de prueba; no autorizar integraciones, subidas ni permisos extensos por defecto. Nunca incluir datos internos en un commit público.

[← Inicio](README.md)
