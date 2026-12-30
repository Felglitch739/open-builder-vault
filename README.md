<p align="center">
  <a href="https://github.com/Felglitch739/open-builder-vault"><img src="assets/hero.svg" alt="Open Builder Vault — felixmf. — 69 notas de research en seis dominios" width="100%"></a>
</p>

<p align="center">
  <a href="#explorar"><b>Explorar</b></a> &nbsp;·&nbsp;
  <a href="#elige-tu-ruta">Rutas</a> &nbsp;·&nbsp;
  <a href="prompts/README.md">Prompts</a> &nbsp;·&nbsp;
  <a href="METHOD.md">Método</a> &nbsp;·&nbsp;
  <a href="CONTRIBUTING.md">Contribuir</a>
</p>

**Una colección abierta de lo que vale la pena explorar cuando estás construyendo software, diseñando interfaces o creando cosas con IA.**

El objetivo es convertir referencias dispersas en decisiones útiles: qué hace una herramienta, cuándo tiene sentido usarla, qué exige y qué conviene revisar antes de adoptarla.

`69 NOTAS` · `06 DOMINIOS` · `MARKDOWN FIRST`

> [!NOTE]
> La revisión es documental: los enlaces y las descripciones proceden de repositorios, documentación y publicaciones públicas. No garantiza funcionamiento, seguridad o compatibilidad. Los precios, licencias y versiones pueden cambiar.

## Explorar

Cada tarjeta abre su índice. Entra sólo a la categoría que necesitas.

<table width="100%">
  <tr>
    <td width="50%" align="left" valign="top"><a href="resources/agent-skills/README.md"><img src="assets/agent-skills.svg" width="390" alt="Agent skills — 12 notas"></a><br><a href="resources/agent-skills/README.md"><b>Agent skills →</b></a></td>
    <td width="50%" align="left" valign="top"><a href="resources/ui-ux/README.md"><img src="assets/ui-ux.svg" width="390" alt="UI / UX — 12 notas"></a><br><a href="resources/ui-ux/README.md"><b>UI / UX →</b></a></td>
  </tr>
  <tr>
    <td width="50%" align="left" valign="top"><a href="resources/video-motion/README.md"><img src="assets/video-motion.svg" width="390" alt="Video &amp; motion — 21 notas"></a><br><a href="resources/video-motion/README.md"><b>Video &amp; motion →</b></a></td>
    <td width="50%" align="left" valign="top"><a href="resources/audio-transcription/README.md"><img src="assets/audio-transcription.svg" width="390" alt="Audio — 3 notas"></a><br><a href="resources/audio-transcription/README.md"><b>Audio →</b></a></td>
  </tr>
  <tr>
    <td width="50%" align="left" valign="top"><a href="resources/roblox/README.md"><img src="assets/roblox.svg" width="390" alt="Roblox Game Dev — 17 notas"></a><br><a href="resources/roblox/README.md"><b>Roblox Game Dev →</b></a></td>
    <td width="50%" align="left" valign="top"><a href="resources/marketing/README.md"><img src="assets/marketing.svg" width="390" alt="Marketing — 4 notas"></a><br><a href="resources/marketing/README.md"><b>Marketing →</b></a></td>
  </tr>
</table>

<details>
<summary>Últimas incorporaciones / 30 dic 2026</summary>

- [MotionSites: cinematic scroll y diseño 3D](resources/ui-ux/galerias-de-prompts-visuales-y-webs-animadas.md) · cuatro skills y scrollytelling.
- [Método de lanzamiento e iteración en Roblox](resources/roblox/investigacion-adicional-jugabilidad-descubrimiento-y-retencion.md) · MVP, pruebas y retención.
- [Hábitos y gamificación con propósito](resources/marketing/duolingo-habitos-retencion-gamificacion.md) · separar actividad real y recurrencia.

[Ver el historial completo →](CHANGELOG.md)

</details>

## Elige tu ruta

<details>
<summary><b>01 · Quiero que mi agente programe mejor</b></summary>

- Empieza con [vibe coding y planificación](resources/agent-skills/vibe-coding-8.md).
- Añade [revisión de seguridad](resources/agent-skills/seguridad-8.md) cuando corresponda.
- Lee las [reglas de instalación y selección](resources/agent-skills/orden-recomendado-y-reglas-de-instalacion.md).
- No apiles orquestadores o skills que hacen lo mismo.

</details>

<details>
<summary><b>02 · Mi interfaz se ve genérica</b></summary>

- Usa [referencias visuales](resources/ui-ux/galerias-de-referencia-ui-ux-y-movimiento-movil-25-dic-2026.md), no una colección indiscriminada de efectos.
- Aplica la [revisión anti-slop](resources/ui-ux/checklist-anti-ai-slop-para-revisar-interfaces.md).
- Reutiliza el [prompt de UI](prompts/ui-review.md) y exige capturas comparables.

</details>

<details>
<summary><b>03 · Quiero hacer animaciones, demos o SFX</b></summary>

- Investiga [motion graphics](resources/video-motion/README.md), [audio](resources/audio-transcription/README.md) y motores nativos antes de añadir herramientas.
- Define un storyboard, crea un clip mínimo y comprueba el render.

</details>

<details>
<summary><b>04 · Estoy haciendo un juego de Roblox</b></summary>

- Empieza por [el primer minuto y el loop de juego](resources/roblox/investigacion-adicional-jugabilidad-descubrimiento-y-retencion.md).
- Profundiza en [animación por capas](resources/roblox/game-feel-mejorar-cada-animacion-por-capas-25-dic-2026.md), [UI](resources/roblox/roblox-ui-con-ia-referencias-sistema-visual-y-revision-anti-slop-25-dic-2026.md) y [funnel analytics](resources/roblox/roblox-analytics-detectar-en-que-paso-se-van-los-jugadores-25-dic-2026.md).
- Utiliza el [prompt de game feel](prompts/roblox-game-feel.md), sin romper lógica ni rendimiento.

</details>

<details>
<summary><b>05 · Necesito comunicar y vender un producto</b></summary>

- Mejora el guion con [hooks de contenido](resources/marketing/README.md).
- Valida propuesta, términos, evidencia y audiencia con [marketing skills](resources/agent-skills/marketing-8.md).

</details>

## Del descubrimiento a la práctica

```mermaid
flowchart LR
    A[Referencia pública] --> B[Fuentes originales]
    B --> C{¿Aporta algo?}
    C -->|No| D[Descartar o deduplicar]
    C -->|Sí| E[Nota breve y verificable]
    E --> F[Prueba aislada opcional]
    F --> G[Actualizar evidencia]
```

Cada nota tiene una categoría, fecha de revisión, estado y fuentes. Diferenciamos un recurso descubierto de uno probado. Lee el [método de curación](METHOD.md).

## Usa la vault en tu flujo

- **GitHub:** explora los índices, usa Go to file y abre los desplegables de arriba.
- **Obsidian:** clona el repositorio y selecciona la carpeta como vault. Todos los enlaces son Markdown relativos.
- **Agentes:** consulta [AGENTS.md](AGENTS.md) y la categoría relacionada, no cargues todo el catálogo indiscriminadamente. Los prompts son plantillas, no instrucciones de instalación.
- **Descarga:** Code → Download ZIP o clone:

```bash
git clone https://github.com/Felglitch739/open-builder-vault.git
```

## Documentación y contribuciones

| | |
|---|---|
| [Método](METHOD.md) | Cómo evaluamos recursos, costes, permisos y evidencia |
| [Prompt vault](prompts/README.md) | Plantillas reutilizables |
| [Contribuir](CONTRIBUTING.md) | Añadir una herramienta, corregir enlaces o documentar una prueba |
| [Plantilla](templates/resource.md) | Formato para cada nota |
| [Changelog](CHANGELOG.md) | Cambios y revisiones |
| [Security](SECURITY.md) | Reportar un riesgo sin publicar información sensible |

No es necesario instalar nada para explorar la biblioteca. Consulta las licencias de cada recurso antes de reutilizar su código, diseños, modelos o assets.

---

<p align="center"><a href="https://www.felixmf.lat"><img src="assets/signature.svg" alt="Ideas guardadas. Builds mejores. Curated by felixmf." width="100%"></a></p>

<p align="center"><a href="https://www.felixmf.lat"><b>felixmf.</b></a> &nbsp;·&nbsp; <a href="https://github.com/Felglitch739">GitHub</a> &nbsp;·&nbsp; <a href="CONTRIBUTING.md">Contribuye al catálogo</a></p>

<p align="center"><sub>BUILDING IN PUBLIC / RESEARCH WITH INTENT.</sub></p>
