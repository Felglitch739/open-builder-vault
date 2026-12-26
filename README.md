<p align="center"><img src="assets/hero.svg" alt="Open Builder Vault — Research with care. Build with intent." width="100%"></p>
<p align="center">
  <a href="#explorar">Explorar</a> · <a href="#elige-tu-ruta">Rutas de aprendizaje</a> · <a href="prompts/README.md">Prompt vault</a> · <a href="METHOD.md">Método</a> · <a href="CONTRIBUTING.md">Contribuir</a>
</p>

<p align="center"><b>Una biblioteca abierta de herramientas, prompts y workflows para builders.</b><br>
Not another list of links. Research, practical context and a reason to use each resource.</p>

> [!NOTE]
> La revisión es documental: los enlaces y las descripciones proceden de repositorios, documentación y publicaciones públicas. No garantiza funcionamiento, seguridad o compatibilidad. Los precios, licencias y versiones pueden cambiar.

## Explorar

Haz clic en cada tarjeta para abrir su índice.

<table>
<tr>
<td width="50%"><a href="resources/agent-skills/README.md"><img src="assets/agent-skills.svg" alt="Agent skills — Coding · QA · security" width="100%"></a></td>
<td width="50%"><a href="resources/ui-ux/README.md"><img src="assets/ui-ux.svg" alt="UI / UX — Design systems · motion" width="100%"></a></td>
</tr>
<tr>
<td width="50%"><a href="resources/video-motion/README.md"><img src="assets/video-motion.svg" alt="Video &amp; motion — Video · 3D · rendering" width="100%"></a></td>
<td width="50%"><a href="resources/audio-transcription/README.md"><img src="assets/audio-transcription.svg" alt="Audio — SFX · captions · transcription" width="100%"></a></td>
</tr>
<tr>
<td width="50%"><a href="resources/roblox/README.md"><img src="assets/roblox.svg" alt="Roblox Game Dev — Game feel · UI · Blender" width="100%"></a></td>
<td width="50%"><a href="resources/marketing/README.md"><img src="assets/marketing.svg" alt="Marketing — Storytelling · hooks · growth" width="100%"></a></td>
</tr>
</table>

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

## Cómo funciona el radar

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

## Usarla en tu flujo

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

<p align="center"><sub>Curated for builders. Improve the craft, not the tool count.</sub></p>
