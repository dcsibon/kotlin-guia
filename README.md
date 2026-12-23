# Kotlin - Repaso general del lenguaje

![ElIAs junto al logotipo de Kotlin](assets/cabecera-kotlin-elias.webp)

Guía didáctica de referencia para **Programación (1.º DAW/DAM)**, dirigida al alumnado que ya ha trabajado con Python y comienza a utilizar Kotlin/JVM antes de abordar la programación orientada a objetos (POO).

## Acceso a los materiales

| Recurso | Descripción |
|---|---|
| **[Guía web de Kotlin](https://dcsibon.github.io/kotlin-guia/)** | Apuntes de referencia, ejemplos, esquemas e índice navegable. |
| [Guía visual de IntelliJ IDEA](https://dcsibon.github.io/kotlin-guia/intellij-idea.html) | Creación, configuración, apertura y ejecución de proyectos Kotlin/JVM; uso de Classroom50. |
| [Reto de Kotlin básico](https://dcsibon.github.io/kotlin-guia/#reto) | Propuestas de juegos de consola para practicar programación estructurada. |
| [Mi tutor de programación en Kotlin](https://dcsibon.github.io/kotlin-guia/prompt-tutor-kotlin.html) | Prompt de ayuda progresiva y orientación para utilizarlo en el modo Chat de IntelliJ IDEA. |
| [Apuntes completos en Markdown](guia-kotlin.md) | Fichero fuente de la guía web principal. |
| [Prompt en Markdown](prompt-tutor-kotlin.md) | Texto del prompt para copiar, reutilizar o descargar. |

## Contenido

La guía recorre las características y convenciones de Kotlin, los tipos de datos, `val` y `var`, la seguridad frente a nulos, las conversiones, la entrada y salida, los operadores, las expresiones, el control de flujo, las funciones, las colecciones, las excepciones y un ejemplo de programación estructurada. Incluye comparaciones con Python y material visual para facilitar la transición entre ambos lenguajes.

El objetivo del reto final es desarrollar un juego de consola utilizando funciones y estructuras de datos, sin clases propias. El tutor de IA ayuda a razonar, practicar y depurar: **el alumnado escribe, prueba y comprende su propio código**.

## Estructura del repositorio

```text
kotlin-guia/
├── README.md                   # Presentación y acceso a los materiales
├── CHANGELOG.md                # Historial de cambios
├── guia-kotlin.md               # Fuente Markdown de la guía principal
├── prompt-tutor-kotlin.md       # Fuente Markdown del prompt del tutor
├── build.py                    # Generador de la guía y la página del tutor
├── index.html                  # Guía web principal (generada)
├── intellij-idea.html           # Guía visual de IntelliJ IDEA (HTML independiente)
├── prompt-tutor-kotlin.html     # Página del tutor (generada)
├── assets/                     # Ilustraciones, cabeceras y diagramas
└── .nojekyll                    # Publicación de HTML estático en GitHub Pages
```

## Actualización y publicación

El sitio es estático y no requiere servidor de aplicaciones. Para regenerarlo en local se necesita **Python 3 y Pandoc** instalados y disponibles en el PATH.

```bash
git clone https://github.com/dcsibon/kotlin-guia.git
cd kotlin-guia
python build.py
python -m http.server 8000
```

Abre [http://localhost:8000](http://localhost:8000) para revisar la web. Si tu sistema utiliza el comando `python3`, empléalo en lugar de `python`.

- Para editar la guía principal, modifica `guia-kotlin.md`.
- Para editar el contenido del tutor, modifica `prompt-tutor-kotlin.md`; las instrucciones de uso en el IDE están en `build.py`.
- Para editar la guía de IntelliJ IDEA, modifica `intellij-idea.html` directamente.
- Tras cambiar las fuentes Markdown o sus plantillas, ejecuta `python build.py`, revisa los HTML generados y registra los cambios en el changelog.
- Los cambios incorporados a la rama `main` se publican mediante GitHub Pages.

## Estadísticas de uso

La guía integra [GoatCounter](https://www.goatcounter.com/) para obtener estadísticas de uso agregadas. `assets/analytics.js` limita la integración a las tres páginas del sitio publicado; no registra parámetros de las URL, referencias externas ni eventos, respeta las señales de privacidad del navegador y no se ejecuta en las pruebas locales. La página principal se contabiliza como una única ruta, tanto si se abre con `index.html` como sin él.

El panel de estadísticas debe mantenerse privado y la recogida de páginas vistas individuales desactivada. No se publica ningún contador ni se incorporan credenciales o claves de API al repositorio. La configuración de recogida adicional se gestiona desde el panel del servicio. Consulta su [política de privacidad](https://www.goatcounter.com/help/privacy) y su [documentación para excluir las visitas propias](https://www.goatcounter.com/help/skip-dev).

## Referencias

- [Documentación oficial de Kotlin](https://kotlinlang.org/docs/home.html).
- [Kotlin Playground](https://play.kotlinlang.org/).
- [Documentación de IntelliJ IDEA](https://www.jetbrains.com/help/idea/).
- [Documentación de AI Chat de JetBrains](https://www.jetbrains.com/help/ai-assistant/chat-mode.html).
- [Apuntes adicionales de Kotlin](https://revilofe.github.io/section1/u04/teoria/PROG-U4.1.-kotlin/).

Consulta el [historial de cambios](CHANGELOG.md) para conocer la evolución de la guía.
