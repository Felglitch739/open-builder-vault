# <img src="assets/catalog/contribuir.svg" width="600" alt="Contribuir">

Las correcciones y sugerencias bien fundamentadas son bienvenidas. No se requiere ningún runtime para editar el catálogo.

1. Busca el nombre o URL upstream antes de abrir una contribución.
2. Copia [la plantilla](templates/resource.md) a la categoría adecuada y utiliza un nombre de archivo estable.
3. Incluye **fuente primaria**, fecha de revisión, licencia/coste, compatibilidad, restricciones y un ejemplo.
4. Si una fuente no confirma una afirmación, etiquétala como reportada o pendiente; no inventes resultados.
5. Actualiza el índice de categoría y CHANGELOG. Conserva los enlaces relativos.
6. Abre un PR con un cambio pequeño y describe qué se comprobó. No incluyas datos personales, repos privados, tokens, archivos .env, capturas de clientes, materiales propietarios o assets de terceros sin permiso.

## Añadir una ficha visual

Puedes proponer solo una nota. Para incluir también una ficha, busca el tema adecuado en los [archivos JSON del catálogo](catalog/), copia la estructura de una entrada y usa la URL primaria. En `note` escribe la ruta desde `resources/`. Elige una vista previa pública del autor o del repositorio, sin credenciales ni enlaces temporales. Indica su procedencia en `credit`. Si pertenece al paquete, acláralo.

Desde la raíz, con Python 3.10 o posterior, ejecuta `python scripts/catalog.py` y después `python scripts/catalog.py --check`. El generador solo usa la biblioteca estándar. Edita el JSON y conserva los bloques delimitados con comentarios en las notas. Comprueba la imagen y los enlaces en la vista de GitHub, también con pantalla estrecha.

## Checklist de PR

- [ ] No es duplicado.
- [ ] Los enlaces primarios son identificables.
- [ ] La revisión distingue documentación de prueba real.
- [ ] Licencias, costes y permisos están claros.
- [ ] Los enlaces relativos funcionan.
- [ ] No se añadió información sensible, ni instrucción de instalación automática.

Para corregir una nota, utiliza su archivo existente y añade la fuente que sustenta el cambio.

Al enviar una contribución aceptas publicarla bajo las mismas licencias del repo: [CC BY 4.0](LICENSE) para el contenido y [MIT](LICENSE-CODE) para el código.

[← Inicio](README.md)
