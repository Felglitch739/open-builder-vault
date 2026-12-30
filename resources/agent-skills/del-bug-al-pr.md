# Del bug al PR con cuatro skills de Codex

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 5 fichas con imágenes</summary>

[OpenAI Skills](../../catalog/agent-skills/pruebas.md#ficha-openai-skills) · [Playwright · Codex](../../catalog/agent-skills/pruebas.md#ficha-playwright-codex) · [Screenshot · Codex](../../catalog/agent-skills/pruebas.md#ficha-screenshot-codex) · [GH Fix CI](../../catalog/agent-skills/pruebas.md#ficha-gh-fix-ci) · [GH Address Comments](../../catalog/agent-skills/pruebas.md#ficha-gh-address-comments)

</details>
<!-- catalog:end -->

2026-12-30 · `research` · [Catálogo oficial de OpenAI](https://github.com/openai/skills)

Imagina que el botón Guardar desaparece en móvil. Elige la fila que corresponde al problema actual. Puedes resolverlo con una sola skill.

### [playwright](https://github.com/openai/skills/tree/main/skills/.curated/playwright) · [Ficha](../../catalog/agent-skills/pruebas.md#ficha-playwright-codex)

**Cuándo usarla** · Puedes reproducir el fallo en una web. Requiere Node y npx o la CLI disponible.

**Ejemplo de pedido** · Abre la demo local a 375 y 1280 px. Encuentra qué contenedor recorta el botón y guarda una captura por tamaño.

### [screenshot](https://github.com/openai/skills/tree/main/skills/.curated/screenshot) · [Ficha](../../catalog/agent-skills/pruebas.md#ficha-screenshot-codex)

**Cuándo usarla** · El problema está en una ventana nativa o fuera del navegador. Puede requerir permisos de captura del sistema.

**Ejemplo de pedido** · Captura solo la región del diálogo de prueba. Confirma el destino del archivo.

### [gh-fix-ci](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci) · [Ficha](../../catalog/agent-skills/pruebas.md#ficha-gh-fix-ci)

**Cuándo usarla** · El PR falla en GitHub Actions. Requiere GitHub CLI autenticada y acceso a las ejecuciones.

**Ejemplo de pedido** · Ubica el primer error de la prueba móvil, enlaza el job y propón un cambio. Espera mi aprobación para editar.

### [gh-address-comments](https://github.com/openai/skills/tree/main/skills/.curated/gh-address-comments) · [Ficha](../../catalog/agent-skills/pruebas.md#ficha-gh-address-comments)

**Cuándo usarla** · Ya hay comentarios en el PR de la rama actual. Requiere GitHub CLI autenticada.

**Ejemplo de pedido** · Numera los hilos abiertos, agrupa duplicados y dime qué cambio pide cada uno. Espera a que elija.

## Antes de dar acceso

- Revisa el SKILL.md, sus scripts y las dependencias de la carpeta enlazada. Cada una incluye LICENSE.txt con Apache 2.0. El agente, las ejecuciones de CI y otros servicios pueden consumir cuota o generar cargos.
- Usa datos ficticios y una sesión de prueba. Una interacción web puede enviar formularios. Las capturas y los logs pueden revelar información privada.
- Para diagnóstico, limita el acceso a lectura. Pide autorización antes de subir archivos, responder en GitHub, hacer push o volver a ejecutar jobs. Para CI externa, conserva el enlace al proveedor y revisa sus permisos por separado.

**Qué comprobar al terminar** — Repite el caso original con los mismos tamaños. Adjunta al informe local la diferencia observable y el resultado de la prueba. Si solo leíste el log, deja pendiente la reproducción.

[← Skills](README.md) · [Inicio](../../README.md)
