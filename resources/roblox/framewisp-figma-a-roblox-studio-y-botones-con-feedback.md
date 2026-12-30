---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Framewisp: Figma a Roblox Studio y botones con feedback

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

<!-- catalog:start -->
**Fichas** · [Framewisp](../../catalog/roblox/interfaz.md#ficha-framewisp)
<!-- catalog:end -->

[Fuente: @phox_dev, 29 nov 2026. Reel y descripción vistos.](https://www.instagram.com/reel/DgV2v0XJIq5/)

Construcción del botón: base oscura visible debajo de la cara principal, textura de semitono y reflejos contenidos en la cara; icono y texto independientes para moverlos sin deformar todo. Efectos Framewisp: _smooth (escala al hover y pulsación), _gleam (brillo que cruza la etiqueta), _lean (inclinación de icono). Se puede conseguir el mismo efecto visual con Luau/UI nativos, sin plugin.

[Framewisp](https://framewisp.com/) — plugins Figma y Roblox Studio. Importa un frame mediante código breve y genera instancias UI nativas; posiciones proporcionales, esquinas, contornos, degradados; texto estilizado puede quedar rasterizado. No transfiere directamente auto layout, restricciones Figma, blend modes ni prototipado. Free: 15 conversiones/día, hasta 1,000 imágenes por diseño; motion, botones avanzados, datos vivos y librerías requieren Pro; 7 días de Pro anunciados sin tarjeta, después Free. Pro publicado $5 USD/mes o $45/año al 25 dic. No suscribirse si basta TweenService/Ripple.

Ver documentación antes de configurar. La web del autor avisa que la ficha Creator Store puede estar indisponible y ofrece .rbxm v4.8 manual; no se descargó ni probó. Requiere Roblox OAuth con lectura/escritura de assets y conexión a api.framewisp.com; no permitir entrenamiento de diseños, conservarlo desactivado y usar diseño ficticio/copia de lugar si se decide probar. Revocar permisos si no se usa. Sin repo público localizado ni MCP de Framewisp verificado. [Ver fuente](https://framewisp.com/docs)

Política de privacidad: el proveedor dice que mantiene códigos/planos de diseño cerca de 24 h y tokens de acceso para subir imágenes. Consentimiento de entrenamiento opcional e independiente. [Ver fuente](https://framewisp.com/privacy)

Sugerencia para Codex: crear un componente de botón reutilizable con cara y base, icono y etiqueta independientes; pulsación UIScale 0.94–0.97 (80–120 ms) y retorno suave 140–200 ms, guiado por Activated y estados de entrada; hover sólo en puntero y selección de mando equivalente. Un brillo breve opcional para estados de recompensa o compra, sin distracción continua. Mantener texto vivo, hitbox estable, touch y texto cómodos, estados disabled/loading/error y no confundir animación con transacción confirmada. Implementar con TweenService o Ripple y playtest celular. Para todo el menú usar una misma escala de movimiento.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
