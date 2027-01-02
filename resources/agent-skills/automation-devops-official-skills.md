---
category: agent-skills
reviewed_through: 2026-12-31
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

## EveryApp — herramientas internas en Cloudflare (30 dic 2026)

- [Reel de @gittrend.io / @makeeveryapp](https://www.instagram.com/reel/DhTKxm4MLrl/), caption observado; [repo oficial MIT](https://github.com/every-app/every-app), [documentación](https://everyapp.com/docs). Es una plataforma **alpha** de alojamiento de apps internas y MCP común, no una skill ni un sustituto universal de un VPS. 
- El Gateway comparte autenticación y gestión de claves/integraciones, media las llamadas a proveedores y enruta a Workers independientes; cada app tiene su propia base D1. El stack estándar usa Workers, D1, KV y R2. [Diseño y límites](https://everyapp.com/docs/how-it-works): Cloudflare Access, identidad firmada de corta duración, rutas públicas explícitas; el autor declara reporte diario de uso agregado opt-out. No se ha auditado aislamiento ni gestión de secretos. Revisar permisos de cada app y herramientas MCP; limitar tokens, desactivar telemetría si procede, no conectar correo real durante evaluación. 
- [Apps disponibles](https://everyapp.com/docs/apps): OpenSEO (búsqueda de keywords y auditoría), OpenCRM (gestión de contactos), OpenScribe (notas de reuniones para Mac), OpenAnalytics (analítica web sin cookies, según autor), OpenMail (bandeja asistida por IA). Verificar licencia, requisitos y estado de cada app por separado.
- [Precio oficial](https://everyapp.com/pricing): EveryApp gratuito, pero requiere Workers Paid desde **USD 5/mes por cuenta + uso**, dominio y R2 habilitado. Los 10 millones de solicitudes incluidos no equivalen a capacidad ilimitada: CPU, bases, KV/R2 y proveedores se facturan según sus propios límites. OpenSEO usa DataForSEO de pago por consumo; modelos IA también. [Cloudflare pricing](https://developers.cloudflare.com/workers/platform/pricing/). Los límites de gasto de integraciones no cubren todos los proveedores ni impiden todos los excesos. 
- [Quickstart](https://everyapp.com/docs/quickstart) documenta CLI `everyapp`, setup con dominio e instalación de repos; no ejecutar su instalador ni el prompt de configuración automáticamente. Requiere autorización para activar plan, DNS, OAuth y desplegar. Leer cada dependencia y elegir un subdominio de prueba independiente; limitar acceso, revisar costes, alertas, exportación/restauración y revocación. Mantener cuentas/datos ficticios hasta superar una prueba de acceso y recuperación.
- **Prioridad media/alta condicional** si un equipo necesita varias herramientas internas y el plan cubre un problema concreto; no comprarlo ni migrar SaaS existentes por una demo. Para una sola app pequeña, considerar primero Cloudflare Workers Free, una alternativa gratuita existente o infraestructura ya pagada. Evitar dependencia del Gateway para flujos críticos sin soporte, seguridad, backups y portabilidad comprobados.
- Revisión documental, sin instalación, despliegue, compra, conexión de cuentas ni pruebas runtime.

## OpenWA-OTP — códigos de verificación por WhatsApp (31 dic 2026)

- [Reel de @gittrend.io](https://www.instagram.com/reel/DhmUZ0ohdum/) del 30 dic, leído el caption y el nombre WA OTP Gateway en pantalla. [Repo verificado UmangSattawan/OpenWA-OTP](https://github.com/UmangSattawan/OpenWA-OTP), MIT, Node 20+/pnpm, API Express y consola React 19. No confundir con rmyndharis/OpenWA, un proyecto diferente.
- El README anuncia emisión y comprobación de OTP, endpoints y claves por aplicación, límites de solicitudes y verificación resistente a comparaciones temporales; no se ha auditado la implementación. El código de ocho dígitos que aparece en la interfaz vincula el emisor, no es el OTP de seis dígitos de un usuario final.
- Dos proveedores documentados: Baileys (cliente no oficial de WhatsApp Web, riesgo de bloqueo y rotura de sesión; el propio autor advierte que no es la opción de producción) y Meta Cloud API. **HOLD para autenticación real con Baileys**: no vincular números personales ni comerciales, no automatizar envíos por canales no autorizados. Código gratuito no significa servicio confiable o sin coste.
- Producción: [plataforma oficial de Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview/), [plantillas Authentication](https://developers.facebook.com/docs/graph-api/reference/whats-app-business-account/upsert_message_templates/) y [precios](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing). Se factura por mensaje entregado según categoría y mercado, con excepciones específicas de Meta. Confirmar tarifa vigente y moneda de la cuenta antes de presupuesto; alojamiento y mantenimiento son adicionales.
- Si se necesita verificación telefónica legítima, usar proveedor oficial y servicio de autenticación existente; el gateway no sustituye la identidad, autorización ni sesión de usuario. Vincular cada código al usuario/teléfono/acción/tenant y consumirlo una sola vez; caducidad, límites de intentos/reenvíos, protección contra enumeración y abusos, secretos sólo en backend, no registrar OTP ni datos innecesarios. Probar con datos sintéticos y emisor simulado; contemplar error, timeout, caducidad, repetición, límites, webhook autenticado y fallback email. No conectar cuenta real ni ejecutar código de terceros durante una investigación.
- **Prioridad baja como dependencia**, útil como referencia de interfaz y flujo. No se instaló ni comprobó delivery real; no asumir que el SDK demuestra seguridad.

## TwinDesk — escritorio y dispositivos conectados (31 dic 2026)

**Candidato condicionado a seguridad / research, no instalado.** [Post de @rammcodes_](https://www.instagram.com/p/DhJyEKDoA40/) · [InukaAsith/TwinDesk](https://github.com/InukaAsith/TwinDesk) · [releases](https://github.com/InukaAsith/TwinDesk/releases) · [seguridad](https://github.com/InukaAsith/TwinDesk/blob/main/SECURITY.md) · [privacidad](https://github.com/InukaAsith/TwinDesk/blob/main/docs/guide/privacy-and-security.md).

Aplicación GPL-3.0 gratuita para combinar Windows, macOS, Linux, Android, iOS y navegador: control con mouse/teclado, intercambio de archivos y clipboard, pantalla extendida/espejo, notificaciones. Funciones varían por plataforma. Conexión directa en red local, USB, Wi-Fi Direct, Bluetooth o tailnet; sin cuenta obligatoria. El README describe un plugin de agentes con permisos, pero los datos consultados pueden salir hacia su proveedor. No es una skill de programación ni sustituye una conexión oficial a un agente.

El propio proyecto documenta emparejamiento con confirmación, TLS certificado fijado, cifrado de entrada y archivos por defecto. No equivale a auditoría independiente. Tokens de emparejamiento en archivos del usuario, reglas de firewall amplias en Windows, servicio privilegiado opcional para control del login/UAC, permisos Android sensibles. Documentación de firma de instaladores no uniforme; verificar autenticidad, firma y versión oficial del artefacto concreto. No desactivar SmartScreen, Smart App Control, Play Protect ni otras protecciones para instalarlo. Si el sistema bloquea, no forzar.

Prueba opcional tras revisión: red privada confiable, edición estándar sin servicios privilegiados ni escalamiento, solo pantalla o transferencia de archivo ficticio; desactivar sincronización de clipboard, mensajes, desbloqueo, plugins de agentes y acceso remoto innecesarios. Mantener cifrado y revocar emparejamiento al terminar. No exponer puertos a Internet ni conectar un equipo con datos sensibles antes de validar. Para compartir archivos únicamente, usar una herramienta de alcance más limitado en lugar de KVM completo.

## Magic Scraper — extracción trazable a JSON y CSV (31 dic 2026)

**Candidato alto para investigación estructurada / research, no probado.** [Reel de @gittrend.io](https://www.instagram.com/reel/DhmxFbJtU-m/) · [Abomination81/magic-scraper](https://github.com/Abomination81/magic-scraper) · [release](https://github.com/Abomination81/magic-scraper/releases) · [seguridad](https://github.com/Abomination81/magic-scraper/blob/main/SECURITY.md). MIT, Python 3.11+, Windows/macOS/Linux; v3.0.0a69 alpha. No confundir con extensiones de navegador homónimas.

CLI local y MCP stdio. Extrae datos de páginas, APIs y documentos, exporta JSON/CSV, permite reanudar recolecciones y conservar evidencia por campo (p. ej. origen del precio, moneda, SKU). Incluye modo strict para retener registros dudosos, diagnósticos y verificación de archivos; un checksum no demuestra que la información original sea cierta. Chromium opcional para páginas dinámicas; ejemplos offline sin navegador ni API key. Los proveedores externos opcionales pueden cobrar.

**Prueba recomendada:** revisar código, dependencias y release fijado; entorno virtual aislado; `python -m examples.offline_demo` después de instalar de fuente según README. Luego usar un sitio de práctica o autorizado con límite de dos páginas; validar campos y revisar cobertura, criterio de parada y advertencias antes de consumir exportaciones. El MCP compacto reduce el catálogo inicial, no constituye aislamiento de seguridad. No habilitar hosts privados, sesiones autenticadas, llaves ni perfiles personales para pruebas. El directorio de estado puede almacenar cookies y credenciales sin cifrado por defecto de sistema de archivos; excluirlo de Git, compartir sólo datos saneados y revisar inyección de fórmulas en CSV. Respetar restricciones de acceso, robots, términos, límites de frecuencia y privacidad; no evadir CAPTCHA ni extraer datos privados o sensibles.

## Reverse API Engineer — clientes HTTP tipados (31 dic 2026)

**Candidato para integraciones y pruebas de APIs autorizadas; revisión documental, sin instalación.** [Reel de @gittrend.io](https://www.instagram.com/reel/DhgqQnWRNiL/) · [Repositorio oficial](https://github.com/kalil0321/reverse-api-engineer) · [Skill oficial](https://github.com/kalil0321/reverse-api-engineer/blob/main/skills/reverse-api-engineer/SKILL.md) · [PyPI 0.19.0](https://pypi.org/project/reverse-api-engineer/0.19.0/). MIT; Python 3.11+, Windows x64/Linux/macOS Apple Silicon; Node 20.19+ para el modo agente.

Captura solicitudes/respuestas del navegador y genera un cliente reutilizable en Python, TypeScript, JS u otros lenguajes; no crea una API del servidor. Puede generar código desde una captura HAR previa. Compatible según documentación con Claude Code, Codex, OpenCode y Antigravity; el CLI es gratis, no necesariamente la inferencia (cuota o pago según SDK). A diferencia de Magic Scraper, la salida principal es código de cliente, no un dataset. Una API oficial o un esquema OpenAPI existente siempre tiene prioridad.

**Prueba propuesta:** revisar dependencias, versión y skill antes de instalar; usar entorno separado, app de demostración propia con datos ficticios, una operación de lectura, y presupuesto explícito. Inspeccionar el código generado y validar tipos, paginación, resultados, manejo de errores y límites de frecuencia. No confiar en un HTTP 200 como prueba de corrección. Interfaces internas sin contrato pueden cambiar sin aviso; no depender de ellas en producción crítica.

**Privacidad y alcance:** los archivos HAR pueden almacenar cookies, tokens y datos personales; la redacción automática es parcial y el modelo puede recibir contenido de la página. Usar navegador aislado sin sesiones personales, no habilitar acceso amplio al perfil habitual, excluir capturas y credenciales de Git y no compartirlas. Tratar la salida de sitios como datos no confiables. Sólo sistemas propios o con autorización explícita; respetar restricciones de acceso, términos y límites; no evadir CAPTCHA ni controles. No ejecutar código generado sin revisión, ni permitir cambios, compras o instalaciones automáticas. No se verificó rendimiento ni seguridad en ejecución.

## Open Skydive — agente de voz y escritorio (31 dic 2026)

[Reel de @gittrend.io](https://www.instagram.com/reel/DhR_cjQhkWq/) · [Anil-matcha/open-skydive](https://github.com/Anil-matcha/open-skydive), MIT. No confundir con otros proyectos homónimos. App macOS 14+ Apple Silicon y clientes Windows/Linux documentados (Windows MSI; el flujo de confirmación interactivo completo de macOS no está disponible en el modo Background de Windows).

Interpreta voz o texto, usa capturas de pantalla y ejecuta acciones del ratón/teclado. Compatible con APIs, modelos locales y CLI oficiales Codex/Claude Code autenticados, según README; usar la suscripción consume su cuota, no acceso ilimitado. Incluye dry-run, guía, y MCP; transcripción local opcional. Capturas y contexto pueden llegar al proveedor elegido; logs locales pueden incluir datos sensibles. La app macOS no está notarizada según README. No conceder permisos de escritorio indiscriminados ni desactivar protecciones. Evaluar únicamente en sandbox con un documento ficticio, dry-run y guía de sólo lectura; no conectar sesiones reales ni permitir envíos, cambios o compras automáticamente. Ninguna prueba de ejecución realizada.

## WavePost — gateway WhatsApp self-hosted (31 dic 2026)

[Reel de @gittrend.io](https://www.instagram.com/reel/DhfHC8PBQf3/) · [blackshrub/wavepost](https://github.com/blackshrub/wavepost) · [sitio](https://wavepost.dev/) · [seguridad](https://github.com/blackshrub/wavepost/blob/main/SECURITY.md). Rust, LGPL-3.0 (clientes MIT según README), REST/webhooks, MCP, n8n e integración Chatwoot, bandeja compartida y demo que simula contactos sin teléfono. Software gratis; servidor, operación, backups y otros proveedores pueden costar. El autor anuncia una prueba controlada de 10,000 mensajes y 100 caídas sin pérdida; no es evidencia de garantía de entrega real ni auditoría independiente.

**HOLD para producción con clientes:** no es un producto aprobado por WhatsApp/Meta y vincula el teléfono, por lo que existe riesgo de bloqueo, cambios de protocolo y exposición de mensajes. Preferir [WhatsApp Business Platform oficial](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview) y proveedor autorizado. Candidato sólo para demo local aislada con datos inventados, sin teléfono ni cuenta real; comparar outbox persistente, idempotencia al reintentar, estados queued/accepted/delivered/read, límites de acceso, firma de webhooks, retención, auditoría, revocación y restauración. No activar blasts, OTP reales, acceso MCP a chats privados, ni enviar mensajes automáticamente. No se instaló ni se verificó runtime.
 
## Gocker — plataforma de despliegue self-hosted (1 ene 2027)

[Reel de @gittrend.io](https://www.instagram.com/reel/DhfuhqyB7p4/) · [boracomet/gocker](https://github.com/boracomet/gocker) · [sitio](https://gocker.org/) · [benchmark](https://github.com/boracomet/gocker/blob/main/docs/BENCHMARK.md). Apache-2.0; panel ligero en Go para Linux, Windows, macOS y FreeBSD. Alternativa a Coolify/Dokploy para gestionar aplicaciones en infraestructura propia: despliegues desde Git, imágenes y Compose, variables/secretos, dominios HTTPS, comprobaciones, rollback, logs, backups, API y CLI. El autor documenta mecanismos de integración con asistentes y el CLI incluye MCP. Para apps en contenedores se necesita Docker o Podman (algunas funciones y Compose requieren Docker).

El valor de ~45 MB del reel corresponde al panel en reposo en una prueba del autor, no a todo el servidor: el benchmark con WordPress, n8n y Uptime Kuma ronda 1 GB en conjunto, sin usuarios ni compilaciones. Licencia gratuita no equivale a hosting gratis: VPS, almacenamiento de copias, tráfico y mantenimiento tienen costes. Es un proyecto joven, sin evaluación independiente aquí.

**Candidato para laboratorio DevOps**: probar una app Node ficticia y un contenedor desechable en una VM Linux aislada, sin conectar repositorios sensibles; medir RAM total durante compilación y carga, probar healthcheck fallido/rollback, persistencia y restauración fuera del host. Panel privado, TLS y 2FA; no publicar el socket Docker ni bases de datos, no usar instaladores remotos con privilegios sin revisión y versión fijada, llaves limitadas de sólo lectura para asistentes. No ejecutar código ajeno directamente en el host; redes aisladas no sustituyen seguridad entre tenants. No migrar producción automáticamente. Sin instalación ni prueba de runtime.

## Luna Translator — interpretación en tiempo real (1 ene 2027)

[Reel de @gittrend.io](https://www.instagram.com/reel/DhiSo8cu5Vk/) · [VUILabsAI/Luna-Translator](https://github.com/VUILabsAI/Luna-Translator) · [proveedores](https://github.com/VUILabsAI/Luna-Translator/blob/main/docs/providers.en.md) · [Windows](https://github.com/VUILabsAI/Luna-Translator/tree/main/windows). También llamado LunaLingo; no confundir con LunaTranslator para videojuegos. Edición comunitaria Apache-2.0 con backend Go y clientes Web, Android, iOS, macOS, Linux y Windows según el README actual; Windows x64 implementa captura de audio del sistema y subtítulos flotantes. Android usa Kotlin/Compose. Transcripción, traducción, audio sintetizado, exportación SRT/WebVTT y overlay OBS; algunas funciones de reunión multiparte y salas de audiencia siguen en roadmap.

**Coste:** demo simulada sin clave (no es traducción real); para uso real el backend necesita un proveedor como Luna API, OpenAI Realtime, Gemini Live o Qwen. Luna anuncia alrededor de diez minutos de cuota inicial de interpretación; confirmar condiciones actuales y costes por modelo. Self-host del cliente/backend no implica inferencia offline ni privacidad absoluta, y la suscripción a un chatbot no garantiza crédito API. La app oficial alojada incluye partes propietarias; distinguirla de la compilación comunitaria. Verificar el par inglés-español y calidad del audio con el proveedor elegido antes de pagar.

**Prueba recomendada:** primero usar un audio propio o autorizado de 1–2 min, medir latencia, exactitud de números y nombres, estabilidad de subtítulos y audio; evaluar exportación y consumo. Para eventos, clases o reuniones, solicitar permiso antes de transmitir/guardar voces, limitar retención y evitar información sensible. No asumir que la salida TTS se inyecta automáticamente al micrófono de una reunión, ni que el broadcast QR está terminado. Útil como apoyo de comprensión, no sustituto de interpretación certificada. Sin instalación ni ejecución.

## Moltskin Browser — sesiones separadas para QA (1 ene 2027)

[Reel](https://www.instagram.com/reel/DhgOkYaBj4S/) · [yushui2022/Moltskin-Browser](https://github.com/yushui2022/Moltskin-Browser). MIT, beta, Chromium modificado, Windows x64, macOS Apple Silicon y Linux; dispone de integración mediante CLI/MCP y skill para agentes. El navegador mantiene cookies y almacenamiento separados por perfil. La huella modificada no es garantía de anonimato ni permiso para operar cuentas de terceros. Por su enfoque anti-detect y el acceso a sesiones autenticadas, **preferir perfiles/contextos normales de Playwright** para QA de roles propios; no usar para evadir CAPTCHA, restricciones, límites de servicio ni manipular cuentas. Si se evalúa, sólo en una app de laboratorio con usuarios ficticios y sin credenciales reales. El software es gratuito, modelos externos pueden costar. Sin instalación.

## Syna — workspace colaborativo self-hosted (1 ene 2027)

[Reel](https://www.instagram.com/reel/DhoY8g-hxoY/) · [usesyna/syna](https://github.com/usesyna/syna) · [documentación](https://usesyna.com/docs). AGPL-3.0; alternativa a Notion y Slack que reúne páginas, bases/tableros, chat, pizarras, formularios y automatizaciones. Incluye MCP con permisos por proyecto y nivel de confidencialidad, agentes con actividad registrada, skill oficial de instalación, importación y exportación. Backend FastAPI/Python, PostgreSQL 17/pgvector y React/Vite/TypeScript. Requiere Docker Compose v2 en Linux o macOS según README (Windows con WSL2 sería una vía de laboratorio por validar). Sin límite de usuarios según el autor; no requiere API de IA para funcionalidad base. Respuestas de IA y embeddings requieren proveedor configurado (puede ser local Ollama/LM Studio); servidor, almacenamiento y modelos externos tienen costes. Proyecto joven; idiomas de interfaz documentados inglés/italiano.

**Candidato a piloto:** revisar demo con proyectos ficticios y dos roles; comprobar lectura, búsqueda, MCP y respuestas ante un documento restringido, revocación de acceso y auditoría; exportar datos y probar restaurar en otro host. Mantener control de credenciales y minimizar conectores; no importar correo, repos privados o información de clientes sin autorización. La promesa de permisos no sustituye verificación técnica. No migrar herramientas existentes ni instalar todavía.

## InstaAddict — bot de engagement de Instagram (1 ene 2027)

[Reel de @github_dev](https://www.instagram.com/reel/DhRcA8QSWOu/) · [joeahkim/InstaAddict](https://github.com/joeahkim/instaaddict). MIT, fork de GramAddict mantenido para cambios en la interfaz Android; automatiza engagement. Que use la aplicación real no lo convierte en integración oficial ni garantiza protección de la cuenta. **HOLD/no recomendado:** riesgo de sanciones y actividad inauténtica, no usar para seguidores, comentarios, likes o mensajes automáticos. Para marketing real, usar [Instagram API oficial](https://developers.facebook.com/docs/instagram/platform/instagram-api/changelog/) o publicación manual con revisión. No se instaló ni probó.

## ShipRight Audit — auditoría de UI (1 ene 2027)

[Reel](https://www.instagram.com/reel/DhhTaP8BHrs/) · comentario del autor declarado @ai.with.altaz. Según el reel realiza revisión pantalla por pantalla, desktop y móvil, y entrega propuestas de corrección reutilizables. **Pendiente de verificar repositorio y licencia**; el perfil público no cargó y la búsqueda no devolvió un repo inequívoco. No confundir con otros proyectos llamados ShipRight.

Alternativas verificadas en repos oficiales (no son ShipRight): [Kappaemme-git/codex-design-audit-skill](https://github.com/Kappaemme-git/codex-design-audit-skill) (MIT, presets de portfolio, landing y dashboard, comparaciones antes/después), y [sabirmgd/ux-audit](https://github.com/sabirmgd/ux-audit) (MIT, skill para Claude que produce hallazgos con criterios de UX/accesibilidad y plan de arreglos). Revisar sus scripts/instrucciones antes de incorporar; no ejecutar instaladores ni aplicar cambios automáticamente.

Método sugerido: auditoría inicial con capturas y navegación real en viewport móvil y desktop; priorizar los defectos por impacto y evidencia; revisar jerarquía, tokens comunes, foco, estados vacíos/carga/error y objetivo de cada flujo; corregir desde componentes compartidos y verificar regresiones con pruebas y capturas antes/después. Complementar con una prueba voluntaria con usuario nuevo, no aprobar por puntaje de IA. Sin instalación.

## StableBar y YASB — barras de escritorio personalizables (1 ene 2027)

[Reel de @gittrend.io](https://www.instagram.com/reel/DhbLPBhhtcp/) · [stablebox/StableBar](https://github.com/stablebox/StableBar) · [stablebar.app](https://stablebar.app/). MIT, gratis, Swift/AppKit/SwiftUI para macOS 14+ con Apple Silicon; no Windows. Alternativa a SketchyBar: editor de widgets visual, temas, JSON editable, monitores múltiples, indicadores de batería/CPU, calendario y gestores de espacios de trabajo. Widgets externos pueden ejecutar scripts y acceder a datos, por lo que conviene revisar permisos, hosts y comandos; usar paquetes confiables y releases firmadas.

**Alternativa Windows:** [amnweb/yasb](https://github.com/amnweb/yasb) ([licencia MIT](https://github.com/amnweb/yasb/blob/main/LICENSE), [docs](https://docs.yasb.dev/latest/installation.html)). Python, configuración y temas, widgets de sistema/ventanas/reloj y compatibilidad con GlazeWM/Komorebi opcional. El README advierte que YASB 3 es una reescritura en desarrollo; elegir una release estable compatible con la versión de Windows y no suponer que las configuraciones de v2 y v3 sean intercambiables. Mantener visible la barra original al evaluar una app de personalización, medir uso de CPU/RAM y comprobar suspensión, pantalla completa y múltiples monitores. No instalar ni habilitar scripts/tokens de terceros automáticamente.

## Cuatro apps Android open source y un recurso extra (1 ene 2027)

[Carrusel de @junaid_jamel](https://www.instagram.com/p/DhVTN45CPpQ/), seis diapositivas revisadas. La sexta es cierre, no otra aplicación.

| Recurso | Licencia y utilidad | Evaluación |
|---|---|---|
| [DashHub](https://github.com/alexistb2904/DashHub) | MIT; convierte teléfono/tablet Android o navegador en superficie de control para PC, con paneles, accesos y widgets. Desktop Windows/Linux/macOS y servidor Docker opcional. | Candidato alto para trabajo con PC. Red local y emparejamiento autorizado; [privacidad](https://github.com/alexistb2904/DashHub/blob/main/docs/PRIVACY.md) y [seguridad](https://github.com/alexistb2904/DashHub/blob/main/SECURITY.md). |
| [FocusBuddy](https://github.com/toprakpt1/Focusbuddy) | GPL-3.0 o posterior según README; Pomodoro Android con mascota, afirmada operación offline, XP, rachas y registro de foco; React Native/Expo. | Referencia de UX y gamificación amable. El README describe APK local sin firmar; verificar el paquete distribuido antes de probar. |
| [Paperize](https://github.com/Anthonyy232/Paperize) | GPL-3.0; rotación local de imágenes de pantalla de inicio/bloqueo, horarios, blur y viñeta; Kotlin/Compose. | Candidato de personalización; README indica que no solicita permiso de Internet. Validar restricciones de batería del fabricante y comportamiento de distintos launchers. |
| [Trail Sense](https://github.com/kylecorry31/Trail-Sense) | Código MIT; navegación y sensores Android sin conexión, rutas, brújula y mapas offline. Contenido de guía con licencia independiente. | Referencia para diseño de herramientas offline/sensores; hardware y calibración limitan exactitud. No confiar en esta app como único medio de navegación. |

**DashHub:** puede manejar acciones y aprobaciones de agentes de IA desde otro dispositivo; no conceder control total ni aprobaciones automáticas, ni exponer la interfaz directamente a Internet. Comenzar con widgets locales de lectura y un dispositivo de prueba, sin conectar cuentas ni permitir ejecutar comandos. Mantener permisos mínimos, verificar instaladores firmados/versiones, desconectar/revocar dispositivos y medir estabilidad.

**Extra en los comentarios (no es una quinta diapositiva):** [Mobicraft](https://github.com/luckydx109/mobicraft) v0.1.2, MIT o Apache-2.0, editor móvil Android 8+ arm64 de motion graphics basado en el motor Rust EffectCraft. Según README ofrece capas, curvas de animación, máscaras, composiciones, texto, cámara 3D, audio y exportación H.264 MP4, sin watermark/cuenta, proyectos locales. El autor sólo confirma pruebas automatizadas y flujo en emulador Android 11; rendimiento/GPU en teléfonos reales no probado. Exportación mientras la app está abierta, preview reducida para 1080p, sin tracking/rotoscopia. Evaluar una pieza propia de 5–10 s, guardado, reapertura y exportación; verificar APK y licencia de recursos de terceros, conservar original. No sustituir un editor estable antes de validar. Sin instalaciones.

**Lección de diseño:** FocusBuddy muestra bien cómo convertir una sesión significativa en progreso visual (mascota + XP + resumen) sin saturar la pantalla principal. Usar como inspiración; no copiar código o arte GPL a un producto de licencia incompatible. DashHub y Mobicraft son referencias de interacción táctil y herramientas productivas. No se realizó prueba de runtime.


## ntfy — notificaciones operativas por HTTP (1 ene 2027)

Fuente: [post de @rammcodes_](https://www.instagram.com/p/DhoJ4rXNLdv/). [Repositorio](https://github.com/binwiederhier/ntfy) · [API de publicación](https://docs.ntfy.sh/publish/) · [configuración](https://docs.ntfy.sh/config/) · [servicio alojado](https://ntfy.sh/).

**Verificado en documentación:** servidor, web y CLI con licencia dual Apache-2.0/GPLv2; clientes Android/iOS y navegador. Publicación mediante HTTP POST/PUT, suscripción por tema, prioridades y adjuntos. Servicio alojado con modalidad gratuita sin registro y límites; planes de pago para más capacidad y temas reservados. Autoalojar elimina la suscripción al servicio, no el coste de infraestructura; entrega inmediata en iOS autoalojado puede depender de un upstream de APNs. Útil para GitHub Actions, cron, logs de CI, renders y alertas operativas.

**Seguridad:** los temas anónimos no equivalen a canales privados; cualquier persona con el nombre puede leer/escribir en un tema abierto. Para datos reales, servidor HTTPS con autenticación, `auth-default-access: deny-all`, ACLs separadas para publicación y lectura, credenciales en secrets del backend y mensajes sin datos personales ni credenciales. Un topic aleatorio sólo sirve para pruebas no sensibles. No exponer tokens al frontend, no enviar recibos ni reportes de clientes, no tratar la notificación como garantía de entrega. Probar primero un evento ficticio, recepción en Android, permisos, reintentos y deduplicación. Usar alertas de fallo/éxito de procesos largos, no notificar cada log. No se instaló ni envió nada.

## Mergestorm — Three.js Game Rendering Skills (1 ene 2027)

Fuente: [reel de @mergestormai](https://www.instagram.com/reel/DhnVE3eoc4U/). [Repo oficial](https://github.com/marginsystems/threejs-game-rendering) · [catálogo y demos oficiales](https://mergestorm.ai/threejs-skills).

**Verificado:** el reel anuncia siete; la página oficial ahora anuncia 14 skills gratuitas para Claude Code, Codex y Cursor. Código MIT; modelos, texturas y otras dependencias conservan su licencia individual. Node >=22.20 para instalador, Python >=3.10 para scripts de assets y Blender para bakes/conversiones. Ejemplos de código dirigidos a Three.js 0.180/WebGLRenderer (adaptar en otras versiones; no migrar automáticamente). El catálogo local no requiere cuenta de Mergestorm; las pruebas GPU en la nube son opcionales y requieren aprobación de acceso. No se verificó rendimiento ejecutando demos en dispositivo propio.

- `threejs-game-rendering`: iluminación precalculada, probes, reflejos, agua, antialiasing y verificación de GLB.
- `threejs-polyhaven-sky` y `threejs-photogrammetry`: HDRI y materiales/escaneos CC0, comprobación de escala y mapas; elegir resolución adecuada al dispositivo.
- `threejs-simready`: props de NVIDIA SimReady, verificar licencia individual y conversión USD → GLB.
- `threejs-character-animation` y `threejs-contact-rigging`: locomoción, apoyo del pie e IK para manos y objetos.
- `threejs-performance`, `threejs-asset-loading`, `threejs-game-loop` y otras de entrada, física, sincronización y depuración: presupuestos de draw calls y frame time, carga compartida de GLB, simulación de paso fijo e interpolación.
- El repo también ofrece guía de CAD y maquinaria y base TypeScript estricta. Revisar el catálogo exacto antes de seleccionar; no instalar todo por defecto.

**Prueba sugerida:** revisar primero el SKILL.md y scripts; el instalador documenta `npx threejs-skills --list` (ejecuta paquete npm, sólo tras revisión y autorización) y selección individual `npx threejs-skills --skill threejs-performance --agent claude-code` (también `codex`). En un prototipo independiente, cargar un GLB original, comparar imagen y frame time en dos perfiles de dispositivo, probar pérdida de contexto, resize, carga y fallback estático. Para Roblox, transferir principios de composición, mallas, PBR y pruebas, no el runtime Three.js/JS, shaders o física de Rapier directamente a Luau; Studio tiene su propio renderizador. No se instaló ninguna skill.


## Seis recursos para construir aplicaciones web (1 ene 2027)

Fuente: [post de @build_andlift](https://www.instagram.com/p/DheAT00n3Zo/). Se identificaron las seis herramientas por su caption; revisión de fuentes primarias, no instalación ni ejecución. shadcn ya existía en el catálogo.

| Herramienta | Qué ofrece / licencia / decisiones |
| --- | --- |
| [drawDB](https://github.com/drawdb-io/drawdb) · [galería](https://www.drawdb.app/examples) | Editor visual ERD AGPL-3.0, gratuito sin cuenta, export/import SQL, DBML y JSON; self-host Docker, diagramas locales. Galería oficial declara 101 esquemas de dominio público; son ejemplos de terceros inspirados en productos, no sus bases reales. Seis plantillas incluidas en editor según docs. Pro añade nube, MCP y colaboración ([precio](https://www.drawdb.app/pricing)); no necesario para diseño local. |
| [shadcn/ui login blocks](https://ui.shadcn.com/blocks/login) | [Código MIT](https://github.com/shadcn-ui/ui); bloques React personalizables, ya catalogado en [bibliotecas UI](../ui-ux/react-component-libraries.md). La pantalla login no implementa autenticación. Conservar tokens/stack, validar formularios, sesiones, mensajes de error y accesibilidad; no reinstalar todo ni introducir auth falsa. |
| [React Email](https://github.com/resend/react-email) · [demo](https://demo.react.email/) | MIT, plantillas HTML y texto plano con React, previsualización de emails y [skill oficial](https://github.com/resend/react-email/tree/canary/skills/react-email) para Claude/Codex. No equivale a un servicio de envío: usar proveedor existente, sujeto a cuotas/costes. Probar localmente con datos ficticios, Gmail/Outlook/móvil, enlaces públicos seguros, modo oscuro y fallback de texto. No enviar emails reales sin autorización. |
| [Typesense](https://github.com/typesense/typesense) · [demo recipes](https://recipe-search.typesense.org/) | GPL-3.0 servidor, clientes Apache-2.0 según README. Búsqueda tolerante a errores, facetas e índices sobre documentos; requiere infraestructura Docker/Linux/macOS o WSL en Windows, cloud opcional. Demo oficial declara ~2M recetas, no prueba de rendimiento local. Para catálogos pequeños, preferir SQL full-text/trigram según medición. Nunca usar admin key en cliente ni indexar credenciales/datos sensibles. Claves de búsqueda con filtros obligatorios por usuario/tenant desde backend ([guía](https://typesense.org/docs/guide/data-access-control.html)), pruebas cruzadas entre tenants y mecanismo de actualización/eliminación. |
| [Apache ECharts](https://github.com/apache/echarts) | Apache-2.0, gráficos interactivos JS/TS en Canvas/SVG, temas y zoom; [ejemplos oficiales](https://echarts.apache.org/examples/en/index.html). Útil si el gráfico existente queda corto. Priorizar unidades, escalas veraces, agregados, tabla alternativa accesible, móvil, resize/cleanup, import selectivo y evitar animación pesada en POS. |
| [YummySEO](https://github.com/furqan4545/yummyseo) · [servicio](https://yummyseo.com/) | MIT web y plugin; fork de OpenSEO, auditoría de URLs, metadatos, indexabilidad y análisis. README ofrece hasta 100 páginas por auditoría anónima y análisis IA de cinco páginas; otros límites/IA de pago. Sitio alojado no pudo abrirse mediante búsqueda; cuota no probada. Plugin Claude Code 2.1.275+/Python 3.9+, no necesita API key para flujo local declarado, pero funcionalidades de datos self-host exigen DataForSEO. No ejecutar comandos de publicación ni contactar prospectos; limitar auditoría a páginas públicas propias/autorizadas, comprobar hallazgos manualmente, aplicar cambios en rama y no inventar rankings. |

**Referencias de esquemas directamente verificadas:** [app gamificada estilo Duolingo en PostgreSQL](https://www.drawdb.app/examples/duolingo-language): 13 tablas, conceptos de lecciones/racha/desbloqueo/repetición. [Calendario y horarios PostgreSQL](https://www.drawdb.app/examples/calendar-scheduling): 11 tablas. [Citas de clínica MySQL](https://www.drawdb.app/examples/clinic-appointments): disponibilidad, reservas y lista de espera. No son esquemas de producción comprobados ni un plan de migración. Para cualquier base existente, comparar ERD con esquema actual, constraints, permisos, políticas de acceso, timestamps, backups y pruebas de conflictos antes de tocar migraciones. Para app de hábitos usar eventos de progreso idempotentes y siembra de contenido propio; no copiar mecánicas que penalicen descanso.

**Orden recomendado:** DrawDB y React Email primero (poco costo de adopción), ECharts si se necesita un nuevo gráfico, shadcn según stack existente. Typesense sólo tras medir necesidad de búsqueda; YummySEO primero como auditoría externa de lectura, sin datos confidenciales. No se instaló ni publicó nada.


## Tinydroid — capa de compatibilidad Android ligera (1 ene 2027)

Fuente: [reel @gittrend.io](https://www.instagram.com/reel/DhrBlvbMq7b/). [Repositorio original](https://github.com/zhinea/tinydroid), [release v0.11.5](https://github.com/zhinea/tinydroid/releases/tag/v0.11.5), [guía de uso](https://github.com/zhinea/tinydroid/blob/main/docs/usage.md). Candidato experimental para previsualizar APK propios en equipos modestos; no es un emulador Android completo. Rust/Java implementan parte de AOSP 11 en un único proceso sin kernel invitado, con traducción de bibliotecas ARM64 a x86-64; Windows 10 1803+ x64, Linux x86-64 en hardware real, WebAssembly más lento y sin red. No requiere activar virtualización; Linux no admite WSL/contenedores según documentación.

- **RAM:** 6 MB corresponde a Markor recién abierto e inactivo durante 45s en la prueba del autor en Linux; compara con 2,962 MB de emulador oficial. Con 84 aplicaciones offline en uso reportó 25 MB de promedio y picos promedio de 42 MB; 16 superaron 50 MB. Instalación aproximadamente 120 MB en esa prueba. RSS/PSS y plataforma importan; no extrapolar a Windows ni a cualquier APK.
- **Desarrollo:** arrastrar APK o conectar ADB local; `adb install`, `logcat`, instrumentation y puertos de desarrollo. Según la guía puede ser detectado por Android Studio, Gradle, Flutter y React Native, pero todavía sin debugger JDWP. Bibliotecas nativas sólo arm64-v8a. Una instancia/una app en primer plano; sin cámara, Bluetooth, ubicación, NFC, USB/telefonía ni Google Play Services, sin tareas de fondo equivalentes y compatibilidad parcial. No valida integraciones de hardware ni rendimiento 3D de un teléfono real.
- **Licencia:** [PolyForm Noncommercial 1.0.0](https://github.com/zhinea/tinydroid/blob/main/LICENSE), código visible pero no licencia open-source permisiva. El README anuncia permiso adicional para desarrolladores que trabajan solos incluso si venden sus apps; [licencia del release](https://github.com/zhinea/tinydroid/blob/v0.11.5/LICENSE) y notas indican licencia pagada para negocios. Confirmar el permiso aplicable a la versión exacta antes de usarlo en trabajo remunerado; no asumir que todo uso comercial es gratis.
- **Seguridad:** ejecutable Windows sin firma según autor y posibles detecciones antivirus; no ignorarlas ni desactivar protecciones. Verificar artefacto/procedencia y preferir compilación revisada o esperar versión firmada. La documentación indica telemetría de fallos/equipo; desactivar estadísticas para una prueba y no proporcionar carpetas compartidas, credenciales ni APK de producción. Mantener ADB sólo local y cerrarlo al terminar.

**Prueba si se autoriza:** APK debug propio para una pantalla aislada con datos sintéticos y red apagada; comprobar layout, navegación, errores y arranque. Medir RAM/CPU del proceso y latencia frente a una ejecución equivalente en Android Studio; luego validar en móvil físico. No reemplazar AVD para APIs recientes, permisos, sensores, notificaciones, pagos, impresión ni QA final. Alternativa de bajo overhead si ya existe teléfono: [scrcpy](https://github.com/Genymobile/scrcpy) Apache-2.0 refleja/controla el dispositivo por USB autorizado (no emula); conserva hardware y Android reales. Revocar depuración USB cuando no se necesite. No instalado ni probado.


## Zeus Panel — proxy en Workers, HOLD (1 ene 2027)

Fuente: [@gittrend.io, reel](https://www.instagram.com/reel/DhJWWpYhGHR/). Anuncia un panel para administrar proxies sobre Cloudflare Workers y D1, con usuarios/quotas. Se identificó la referencia [zeus-panel/ZEUS-PANEL](https://github.com/zeus-panel/ZEUS-PANEL), pero upstream no abrió en la consulta pública; un [repositorio derivado](https://github.com/miladjahani/newdworker) conserva el README con limitaciones de uso personal y prohibición de redistribución o modificaciones. No confirma el estado/licencia del original. Por tanto, **no verificamos que sea open source en el sentido de una licencia libre**, ni que sus scripts, privacidad o seguridad sean confiables.

**Motivo de HOLD:** el [contrato self-serve de Cloudflare, §2.2.1(j)](https://www.cloudflare.com/terms/) restringe proporcionar VPN/proxy similar sin permiso escrito, y el [nuevo contrato aplicable el 15 ene 2027](https://www.cloudflare.com/terms-update/) conserva esa restricción. No confundir infraestructura autorizada de acceso a recursos propios con usar Workers como VPN de propósito general. Workers Free tiene cuotas (100,000 solicitudes/día, 10ms CPU por solicitud, según [límites](https://developers.cloudflare.com/workers/platform/limits/)), y el [plan Paid](https://developers.cloudflare.com/workers/platform/pricing/) parte de USD5/mes más consumos aplicables; no es garantía de servicio VPN gratuito o ilimitado. No es anonimato ni sustituto de un VPN auditado.

**Alternativas para acceso legítimo a equipos/servicios propios:** [Cloudflare Tunnel + Access](https://developers.cloudflare.com/cloudflare-one/setup/secure-private-apps/private-web-app/) para aplicaciones internas web con políticas de identidad, o [Tailscale Personal](https://tailscale.com/pricing) (plan personal gratuito; uso empresarial depende de términos y plan) para conectar equipos autorizados. Evitar proxies abiertos; usar autenticación, identidad y mínimo privilegio. No se recomienda desplegar Zeus Panel ni introducir credenciales, ejecutar scripts remotos o enrutar tráfico en cuentas de proyectos. Sin instalación, compra ni cambios.


## Nexting — coordinación local y control móvil de agentes (2 ene 2027)

Fuente: [@gittrend.io](https://www.instagram.com/reel/DhsczjOh-wQ/). [Repo oficial Nexting](https://github.com/Nexting-ai/nexting) y [documentación de scheduling](https://nexting.ai/agent-scheduling). El scheduler, adapters, bridge, skill, MCP y clientes comunitarios publicados tienen licencia MIT; aplicaciones oficiales completas, servicios alojados, remote desktop y Ring son propietarios. No se necesita hardware.

- **Dos funciones diferentes:** (A) control remoto de sesiones existentes, enviar tareas y autorizar solicitudes desde el móvil con la app y el equipo encendido/conectado; (B) scheduler local que permite a Claude Code/Codex escoger otro CLI, registrar alcance/tiempo/criterio de éxito, limitar archivos y pedir revisión independiente. El scheduler sin cuenta ni servidor usa MCP stdio, Node 22.13+ o 24+. [Quickstart](https://github.com/Nexting-ai/nexting/blob/main/docs/getting-started/quickstart-scheduler.md) y [cómo funciona](https://github.com/Nexting-ai/nexting/blob/main/docs/concepts/how-it-works.md).
- **Compatibilidad:** [descarga oficial](https://nexting.ai/download) Android 8+ (APK firmado según autor, v3.1.11) y Windows 10/11 x64 (0.5.5-test.28 anunciado), además Mac/iOS. No confundir presencia de apps con cualificación: [matriz upstream](https://github.com/Nexting-ai/nexting/blob/main/docs/reference/compatibility.md) registra la prueba MCP real Claude→Codex→Grok en macOS; Windows y Linux no tienen flujos de CLI reales cualificados de extremo a extremo; Android Community probado en emulador y protocolo, no en teléfono físico. En particular hay que probar el scheduling en Windows por separado del control remoto de una sesión.
- **Precio:** conexión a agentes propios sin mensualidad adicional según [FAQ](https://nexting.ai/); el consumo y límites de Claude/Codex propios siguen contando. [Planes alojados](https://nexting.ai/pricing) desde USD29/mes, no necesarios para el scheduler local; no promete eliminar cuotas.
- **Privacidad:** [política](https://nexting.ai/privacy): cifrado de extremo a extremo optativo (Advanced Privacy no viene activo), limitado al contenido de sesiones compatibles; texto de sesiones puede tener copia cloud cifrada en reposo, voz/chat alojado/diagnósticos se procesan por separado. No ejecutar scripts remotos o instalar daemon, exponer puertos, vincular cuenta o conceder aprobaciones permanentes sin autorización. Separar invitaciones/secretos de logs, usar un repo de laboratorio sin datos reales, verificar firma y código, no desactivar protecciones.

**Prueba sugerida:** una tarea pequeña aislada, por ejemplo un componente visual con fixture sintético: un agente dueño, otro revisor de sólo lectura. Acordar de principio `make`/criterio verificable, `touch`/alcance exacto, tiempo y dependencias. Una rama/worktree por escritor; no dejar ambos editar los mismos archivos ni integrar sin test/diff. Revisar desde el móvil únicamente la solicitud puntual; si denegada, debe parar sin reintentos, registrar el resultado. Probar primero control de una sesión con permisos mínimos, después scheduling si plataforma compatible. Medir tiempo total y uso; coordinación puede costar más tokens que un solo agente. No ejecutar contra datos sensibles, production, ni cuentas reales de clientes. Sin instalación ni prueba propia.

[← Índice](README.md) · [Inicio](../../README.md)
