---
category: roblox
reviewed_through: 2026-12-31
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

## Modelos de animales listos para prototipar (30 dic 2026)

Priorizar muestras gratuitas con licencia comercial explícita y estilo coherente. CC0 permite uso comercial y adaptación sin atribución; CC BY 4.0 exige atribución y conservar información de licencia/cambios. Gratis no significa que cualquier asset de la Toolbox se pueda redistribuir. Revisión de fichas, no descarga ni runtime.

| Recurso | Coste y licencia | Alcance |
|---|---|---|
| [Kenney Cube Pets](https://kenney.nl/assets/cube-pets) · [ficha GDevelop](https://gdevelop.io/asset-store/free/cube-pets-3d-cube-pets) | Gratis, CC0 según GDevelop | 24 modelos de animales cúbicos en ficha GDevelop; verificar contenido/licencia del ZIP actual de Kenney (su web bloqueó el índice de búsqueda). |
| [Sneznyj Animated Cube Pets Free](https://3d.sneznyj.com/assets/cube-pets-free/) | Gratis, CC BY 4.0 | Chick, bunny, ladybug; 5 animaciones por animal; .rbxm con versión smooth y classic studs y animaciones por código, según autor. Atribuir al autor y licencia e indicar modificaciones; auditar scripts antes de importar. |
| [Quaternius Ultimate Animated Animals](https://quaternius.com/packs/ultimateanimatedanimals.html) | Gratis, CC0 | 12 animales, animaciones incluidas, FBX/OBJ/glTF/Blend. |
| [Quaternius Farm Animal Pack](https://quaternius.com/packs/farmanimal.html) | Gratis, CC0 | 7 animales de granja con animaciones. |
| [Quaternius Cute Animated Monsters](https://quaternius.com/packs/cutemonsters) | Gratis, CC0 | 21 criaturas animadas, alternativas para biomas ficticios. |
| [Quaternius Animated Dinosaur Pack](https://quaternius.com/packs/animateddinosaurs.html) | Gratis, CC0 | 6 dinosaurios con animaciones. |
| [Vuena Free Rigged Low Poly Pets](https://vuena.itch.io/blocky-pets-free) | Gratis, CC0 en las dos muestras | Cat, fox, owl (13 clips cada uno); pig, sheep, cow en muestra de granja separada. FBX/GLB; pack completo distinto, de pago y licencia comercial propia. |
| [Riclmbr 50 Rigged & Animated Studs Blocky Animals](https://riclmbr.itch.io/low-poly-animal-pack-50-rigged-animated-blocky-animals) | $3.24 USD en oferta, precio normal $4.99; CC0 anunciado | 50 animales, estética studs/blocky, rig, idle/walk, FBX/GLB/OBJ/Blend/PNG. No probado; comprobar licencia incluida antes de publicar y coste actual antes de comprar. |

**[Pet Factory](https://3d.sneznyj.com/tools/pet-factory/)**: herramienta web gratuita de Sneznyj que admite GLB/glTF/FBX/OBJ con texturas, selecciona pose/cámara y genera iconos consistentes por animal/variante, exporta ZIP PNG/WebP, tabla Luau con nombres, rarezas y referencias, y modelos GLB con mutaciones. El autor indica ejecución local WebGL; no auditada. Los efectos animados del preview como lava o estrellas requieren implementación propia en Studio; no dar por hecho que se exportan. El derecho sobre el icono sigue la licencia del modelo original, incluida atribución si aplica. No usar probabilidades del generador como economía aprobada.

**Flujo de prueba:** registrar URL, autor, versión, licencia y hash del archivo descargado; probar un cuadrúpedo, un ave y una criatura sencilla con poses idle/walk/reveal. Verificar jerarquía, escala, pivote, texturas, importación de clips, permisos de asset y coste de instanciar varias mascotas. Evitar scripts desconocidos en .rbxm, conservar assets visuales autorizados y animar localmente cuando sea posible. Exportar iconos a 256 o 512px según uso; no subir archivos de terceros sin permiso/licencia ni publicar como modelos reutilizables sin revisar los derechos y términos de Roblox. Referencia: [Studio Importer](https://create.roblox.com/docs/studio/importer) y [Creator Store](https://create.roblox.com/docs/production/creator-store). No se instalaron, descargaron, adquirieron ni probaron en Studio estos paquetes.

## PBR y normal baking para modelos low-poly (31 dic 2026)

[Reel de @theriomorph_](https://www.instagram.com/reel/DhnadxMuhii/). El autor explica la diferencia de color, normal y height usando una roca de demostración; no es un asset de producción del juego y no se verificaron cifras de rendimiento. Fuentes: [Roblox PBR](https://create.roblox.com/docs/art/modeling/surface-appearance), [especificaciones de textura](https://create.roblox.com/docs/art/modeling/texture-specifications), [Blender Cycles baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html).

- **Color/albedo:** pigmentos sin iluminación fija. **Normal:** altera el vector de iluminación y sugiere grietas/relieve sin cambiar malla, silueta ni colisión. **Height:** representa alturas; sólo desplazar realmente la geometría con un motor/modificador compatible cambia la silueta. No confundir height con bump/parallax. Roblox SurfaceAppearance admite ColorMap, NormalMap, RoughnessMap y MetalnessMap; no tiene un slot de height/displacement, así que el relieve que deba alterar contorno debe formar parte de la geometría exportada.
- **Flujo:** diseñar silueta y un low-poly original; detallar high-poly (o material procedimental); UV sin solapes no intencionales, margen adecuado y tangentes. En Blender Cycles, habilitar Selected to Active, seleccionar high-poly y al final low-poly activo con imagen destino, bake Normal en tangent space OpenGL Y+; ajustar cage/rayos para evitar artefactos; guardar PNG y mapear color, rugosidad y metalidad cuando aporten. Exportar GLB/FBX e importar en Studio; colocar SurfaceAppearance en MeshPart y comprobar mapas con distintas luces/ángulos. Los datos normal/roughness/metalness se tratan como no-color en Blender y no deben contener sombras baked de una luz concreta. Si se necesitan relieves grandes, conservarlos en low-poly y simplificar la colisión por separado.
- **QA móvil:** comparar primero una variante simple y una PBR con mismo encuadre; empezar con 256–512 texels por textura en props pequeños según tamaño en pantalla; reutilizar atlas/IDs; no aumentar texturas ni mallas si no mejoran la lectura. Medir tiempo por frame, draw calls, triángulos y memoria. Normal maps no son gratis en GPU/memoria: no usar cuatro mapas en todos los objetos por defecto. Para estilo clásico studs, preservar colores, siluetas y materiales legibles; reservar PBR para detalles protagonistas. No se ejecutó ni importó nada.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
