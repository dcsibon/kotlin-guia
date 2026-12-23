# Historial de cambios

Este documento recoge las novedades de **Kotlin - Repaso general del lenguaje** a partir del historial real de commits. Los cambios se agrupan por fecha, en orden cronológico inverso. No se asignan números de versión retrospectivos: el historial de Git conserva el detalle de cada modificación.

## 2026-12-23 – Documentación, mantenimiento y configuración del JDK

- Integración de estadísticas de uso con GoatCounter en las tres páginas de la guía, con exclusión de previsualizaciones locales y nota de privacidad.
- Generalización de los nombres utilizados en los ejemplos de código de la guía.
- Aclaración de la diferencia entre SDK y JDK en la configuración de proyectos Kotlin/JVM en IntelliJ IDEA.
- Unificación de las referencias a Classroom50 y ajuste de la redacción de la guía de IntelliJ IDEA como material de repaso y adaptación a Kotlin.
- Sustitución de seis capturas de IntelliJ IDEA por las variantes oficiales en modo oscuro; se conserva la captura de opciones avanzadas de Gradle de la documentación de Kotlin.
- Recomendación de JDK 25 LTS (Eclipse Temurin) en la guía de IntelliJ IDEA, con instalación desde el IDE, instalador y gestores de paquetes de Windows, Linux y macOS.
- Reorganización del README como página de presentación del repositorio, con acceso a los materiales, estructura de archivos e instrucciones de generación y publicación.
- Separación de los apuntes completos en `guia-kotlin.md` y adaptación de `build.py` para utilizar ese fichero, sin modificar la web generada.
- Incorporación de este historial de cambios.

## 2026-12-22 – Ampliaciones didácticas y mejoras de la web

### Contenido de Kotlin

- Integración de las aclaraciones en los apartados correspondientes y unificación de la terminología (tipos nulables) ([ed20403](https://github.com/dcsibon/kotlin-guia/commit/ed204039deea9916609d0d2fdb95c4cd7d40f33d)).
- Ampliación de `Nothing` y su diferencia con otros tipos especiales ([5ad0aa7](https://github.com/dcsibon/kotlin-guia/commit/5ad0aa7cbe8358857a43e877dd08742f209a458a)).
- Ampliación de las funciones de orden superior, referencias a funciones y la convención del último parámetro funcional para utilizar trailing lambda ([023d205](https://github.com/dcsibon/kotlin-guia/commit/023d205f775aa5e3c14363c53e2ac5c453bbd22c)).
- Seis ampliaciones de Kotlin básico y nueva guía visual de creación y apertura de proyectos IntelliJ IDEA; incorporación del apartado de preparación del entorno y renumeración de la guía ([b683d3a](https://github.com/dcsibon/kotlin-guia/commit/b683d3a20bc895e6c52947dfa8dbdbed7ea37047)).

### Reto y tutor de programación

- Nuevo cierre protagonizado por ElIAs y reto de juegos de consola antes de POO; publicación de la página del tutor y del prompt descargable ([5764c84](https://github.com/dcsibon/kotlin-guia/commit/5764c84048cbf8fada00cf6d6e388a805162516c)).
- Recomendación de desactivar Inline Code Completion para practicar la escritura del código y reforzar la autonomía ([73a7acc](https://github.com/dcsibon/kotlin-guia/commit/73a7acc6beeee451e14d20fb3c465f5a953d2737)).
- Orientaciones para conversar con el tutor, pedir pistas y explicaciones o compartir el planteamiento de una función ([ad04520](https://github.com/dcsibon/kotlin-guia/commit/ad045202d519721425f611b8fb928f6d211f2442)).
- Instrucciones de uso de AI Chat en IntelliJ IDEA, recomendación del modo Chat frente a los agentes y nuevas reglas del prompt para impedir cambios directos en los archivos y favorecer la revisión guiada ([53970e6](https://github.com/dcsibon/kotlin-guia/commit/53970e60dcf11a3705390f5d7e47c2551b42c969)).

### Diseño, navegación y correcciones

- Ajuste visual para evitar que `Nothing` y `Nothing?` se dividan en varias líneas ([b9fd8a9](https://github.com/dcsibon/kotlin-guia/commit/b9fd8a96f9c1f2fa21597e8b98d61ebb07fa4754)).
- Mejora de la introducción y creación de una cabecera panorámica ([47bf655](https://github.com/dcsibon/kotlin-guia/commit/47bf655ff9cc6268e0ee8ae06e6095e1a3062656)).
- Integración de ElIAs en la portada y unificación de las referencias a 1.º DAW/DAM ([73a7acc](https://github.com/dcsibon/kotlin-guia/commit/73a7acc6beeee451e14d20fb3c465f5a953d2737)).
- Unificación del título de la página con el encabezado principal y eliminación de enlaces duplicados ([3464899](https://github.com/dcsibon/kotlin-guia/commit/346489939da785f9cddd11af21c2aa2cb83d3a5e)).
- Acceso al inicio desde el título del menú y el índice; enlace para volver al apartado de preparación del entorno desde IntelliJ IDEA ([6286588](https://github.com/dcsibon/kotlin-guia/commit/6286588355ee6a7bb6a9b9f7a47a7f4091cd9623)).
- Nuevas cabeceras panorámicas con ElIAs en las páginas de IntelliJ IDEA y del tutor ([152461e](https://github.com/dcsibon/kotlin-guia/commit/152461ea769343120dd7a1da50012e192bd0b1f6)).
- Mejora de la adaptación móvil en ambas páginas secundarias: tablas, bloques de código, textos, márgenes e interacción con los botones del tutor ([7e8e8b6](https://github.com/dcsibon/kotlin-guia/commit/7e8e8b6c7db4b194917111b7885c546fc291e4f4)).

## 2026-12-21 – Publicación inicial

### Añadido

- Creación del repositorio de la guía.
- Primera versión de los apuntes didácticos de Kotlin, ejemplos de código, tablas y diagramas.
- Generación de la web estática con índice navegable y publicación mediante GitHub Pages ([8490ab0](https://github.com/dcsibon/kotlin-guia/commit/8490ab0b21ed2cdf789aa650fb2f7359bc7b2602)).

---

[Volver al README](README.md) · [Historial completo de commits](https://github.com/dcsibon/kotlin-guia/commits/main/)
