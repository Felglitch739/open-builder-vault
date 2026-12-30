---
category: roblox
reviewed_through: 2026-12-25
status: research
---

# Tres prompts de art direction y coordinación para Roblox (25 dic 2026)

[Explorar categoría](README.md) · [Índice visual](../../catalog/README.md)

@peakstop, TikTok de cuatro láminas (portada + tres prompts). Revisado visualmente. Los tres temas son entornos vivos, coordinación de subagentes independientes y uso del color/iluminación para dirigir la mirada como en el cine de animación. No presenta un repo nuevo ni demuestra que sus resultados estén medidos. [Ver publicación](https://www.tiktok.com/@peakstop/photo/7720739270528437535)

1. Living map (art direction). Prompt adaptado: Audita el mapa actual del juego e identifica zonas estáticas o confusas. Propón tres mejoras pequeñas con propósito: nubes/viento suaves en el sky, props temáticos con idle local o ambiente discreto y una reacción visual/sonora cuando una acción válida ocurre. Implementa por separado sólo la que favorezca lectura del bucle; no modificar colisiones, física, rewards, RNG ni economía. Establece baseline móvil de FPS, memoria y tiempos, limita partículas/luces/sombras y actualizaciones por frame, usa assets propios y fallbacks, compara antes/después y prueba dos jugadores. [Ver fuente](https://create.roblox.com/docs/production/game-design/design-for-roblox)

Guía técnica de ambiente: Lighting/Atmosphere/Clouds, sonido ambiental y efectos locales de baja frecuencia; evadir partículas permanentes densas y luces dinámicas innecesarias. Reutilizar assets y validar en hardware, no sólo Studio. [Ver fuente](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/construct-your-world)

Rendimiento: medir antes/después, revisar MicroProfiler, memoria, load/join y FPS; probar que las mejoras no afecten dispositivos modestos. Usar ParticleEmitter:Emit en eventos de corta duración y no añadir luces o loops si no aportan. [Ver fuente](https://create.roblox.com/docs/performance-optimization/improve)

2. Swarm de agentes. Prompt adaptado: Actúa como lead en Codex; si hay tareas realmente independientes, delega análisis read-only de UI, gameplay/server, VFX/arte y QA. Entregan observaciones verificadas, propuesta con archivos y riesgos, criterios de prueba y referencias; un único escritor integra cambios por turno en la rama acordada, sin dos agentes tocando los mismos módulos o Studio. QA revisa independientemente diff y playtest. Respeta los roles del equipo y Rojo/Git; no lanzar agentes para todo ni gastar cuota en tareas triviales. Si hay dependencia de interfaz/reset/estado, ejecutar secuencialmente.

3. Color script / jerarquía visual. Prompt adaptado: Analiza las capturas del juego en grayscale y a tamaño móvil; dibuja un pequeño color script propio con estados spawn, preparación, vuelo, reveal y recompensa. Define dónde debe mirar el jugador, controla saturación/valor/contraste y jerarquía, manteniendo fondo subordinado al personaje, indicador, recompensa y acción activa. Usa iluminación y contraste local para dirigir atención; no convertir todo en neón, no usar color como única señal de rareza o éxito. Propón paletas y capturas antes/después sin imitar personajes ni fotogramas de Pixar. Prueba en móvil, bajo nivel gráfico y modo de movimiento reducido.

Referencia primaria: Pixar describe colores y luz como lenguaje narrativo; en Finding Nemo el contraste entre arrecife vibrante y escenas posteriores más austeras ejemplifica color script. Es una metodología de dirección artística, no una fórmula exacta para Roblox. [Ver fuente](https://www.pixar.com/finding-nemo)

Referencia técnica adicional: Pixar RenderMan explica foco mediante color, contraste, patrón y dirección de luz. [Ver fuente](https://renderman.pixar.com/stories/incredible-cinematography)

Prioridad para el proyecto: primer minuto y claridad recompensa/equip; después usar color script sobre el reveal y una sola mejora ambiental del sky; paralelizar auditorías, no escrituras. No se instalaron herramientas.

[← Índice de categoría](README.md) · [Inicio](../../README.md)
