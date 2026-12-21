# Mantenimiento de la guía

La fuente principal de la guía es `README.md`. Los diagramas están en `assets/`. El fichero `index.html` es la versión web estática, generada con Pandoc y Python; incluye los diagramas, estilos y JavaScript en su interior, sin dependencias externas.

## Actualizar el contenido

1. Clonar el repositorio y editar `README.md` y, si procede, sus diagramas.
2. Tener instalados Python 3 y [Pandoc](https://pandoc.org/installing.html).
3. Desde la raíz del repositorio ejecutar:

```bash
python build.py
```

4. Abrir `index.html` localmente para revisar los cambios. La generación comprueba que existan 17 capítulos de nivel 2; si se amplía o reorganiza la estructura habrá que ajustar ese control.
5. Hacer commit y push de los cambios en `main`.

GitHub Pages publica automáticamente la página desde la raíz de la rama `main`.

La guía es pública y no requiere registro, ni recopila datos del alumnado.
