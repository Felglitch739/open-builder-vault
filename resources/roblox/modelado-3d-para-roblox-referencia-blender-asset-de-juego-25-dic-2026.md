---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Modelado 3D para Roblox: referencia → Blender → asset de juego (25 dic 2026)

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
<details>
<summary>Ver 4 fichas con imágenes</summary>

[Claude Roblox Blender Skill](../../catalog/roblox/modelar.md#ficha-claude-roblox-blender-skill) · [Scenario Blender Expert](../../catalog/roblox/modelar.md#ficha-scenario-blender-expert) · [Animate Roblox Characters](../../catalog/roblox/modelar.md#ficha-animate-roblox-characters) · [Studio Importer](../../catalog/roblox/modelar.md#ficha-studio-importer)

</details>
<!-- catalog:end -->

@nochuhere_, 18 dic 2026. Video visto: compara un modelo de mascota tosco con otro de alas más definidas, malla visible y resultado colorido en Studio; el creador ofrece una skill gratuita. No verifiqué la topología, rig, rendimiento o la entrega del reel directamente. [Ver publicación](https://www.instagram.com/reel/DhHlR9QutqA/)

[1. Claude Roblox Blender Skill / UIverse](https://github.com/VynoxGames/claude-roblox-blender-skill-uiverse) — PRIORIDAD ALTA si se dispone de GPU compatible. Encontré el repositorio público (VynoxGames, anteriormente uiverse-dev) que enlaza el tutorial del mismo creador. La versión vigente muestra la skill blender-3d-uiverse; MIT. Hunyuan3D-2mini genera la forma desde una vista; Blender por Python/MCP limpia, orienta, separa las piezas, reduce topología, revisa renders desde varios ángulos y exporta un FBX con partes coloreables. No es puramente Claude dibujando mallas; el generador es aparte. El README documenta Windows con build portátil, Blender 4.2+, Python/Pillow y NVIDIA de 8 GB VRAM o más. Codex puede leer SKILL.md pero adaptación no probada. Verificar licencia comunitaria de Hunyuan antes de monetizar. Para computadoras con gráfica integrada AMD, priorizar la ruta procedural; comprobar la GPU antes de descargar el modelo. Los pasos de Blender sí pueden ejecutarse sin ese generador.

[2. MCP for Blender (ahujasid)](https://github.com/ahujasid/mcp-for-blender) — PRIORIDAD ALTA. Permite controlar Blender con Codex/Antigravity desde Python; documentación Windows y clientes específicos. PyPI actual mcp-for-blender, anteriormente blender-mcp. Plugin comunitario, licencia GPL-3.0 y MIT para partes del repo; generación por servicios externos aparte, puede requerir créditos. Usar modo local, no habilitar integraciones remotas, mantener servidor localhost y auditar scripts; el MCP permite ejecutar Python en Blender y por tanto tiene capacidades amplias. No instalar sin autorización.

[3. Scenario Blender Expert](https://github.com/scenario-labs/skills/tree/main/skills/dcc/blender) — complemento de la familia Roblox ya documentada. Skill base y especialistas para geometría procedural, hard-surface, retopología, UV, rig, animación y exportación. La base contiene Python compartido; escoger la familia según documentación y usar modelado procedural, sin invocar generación de pago. Sirve para modelar manual/procedural con IA en CPU y crear props low-poly con siluetas claras.

[4. Animate Roblox Characters (dillydog580)](https://github.com/dillydog580/animate-roblox-characters) — MIT, Codex y Claude. Especializada en rigs originales R6/R15 de avatar en Blender, incluye planificación de poses, revisión frontal/lateral, contacto del pie, curvas y loops, exportación rbxanim o FBX y GIF comparativo. Blender 4.5 LTS, Python 3.10+, Pillow y Blender MCP; Studio MCP opcional. No confundir con rig automático de mascota personalizada; rig propio requiere adaptarla. Complementa los VFX catalogados.

Ruta recomendada en hardware modesto: (1) imagen original de un personaje/objeto con frontal, lateral, trasera y 3/4; (2) construir silueta low-poly por piezas en Blender mediante MCP o scripts bpy, con formas claras en lugar de texturas fotográficas; (3) revisión de wireframe, normales, UV/textura, pivote/escala y nombres; (4) optimizar cantidad de geometría y partes en función del número de instancias y móvil; (5) rig/weights/idle/walk sólo si es criatura animada; (6) guardar archivo .blend editable y exportar FBX/GLTF según caso; verificar reimportación y vista Studio, materiales/colisiones, rendimiento y QA; (7) no subir/publicar sin aprobación. Esta ruta no requiere Hunyuan3D. Si un objeto procedural se ve plástico o deforme, mejorar silueta y proporciones antes de añadir detalles.

Documentación oficial de Roblox: especificaciones de malla, texturas, rigging, exportación e importación; el artefacto final debe pasar las reglas de su tipo (prop/mascota vs avatar). La guía del repo propone <5k triángulos para mascotas/props como referencia, no garantía ni límite único. Usar instancias y materiales de forma consciente, comprobar en teléfono. [Ver fuente](https://create.roblox.com/docs/art/modeling/specifications)

[Importador oficial (FBX/glTF/OBJ, previsualización, escala, import de rig/texturas):](https://create.roblox.com/docs/studio/importer)

Estado: repos y documentación repasados; no se instalaron ni probaron en una experiencia. Recomendación: Blender MCP + procedural primero; UIverse para generación de mallas a partir de imagen si hardware/licencia lo permiten; Animate Roblox Characters cuando realmente necesites animar R6/R15.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
