# Kotlin — Repaso general del lenguaje

![ElIAs, de pie y sonriente, se apoya en el logotipo de Kotlin y levanta el pulgar junto a un portátil.](assets/cabecera-kotlin-elias.webp)

Guía didáctica de referencia para **Programación (1.º DAW/DAM)**.

Está pensada para quienes ya han trabajado con Python y empiezan a utilizar Kotlin en la JVM.

Los fragmentos son ejemplos independientes salvo cuando se indica que forman un programa completo: para probarlos, coloca las instrucciones ejecutables dentro de `fun main()` y las declaraciones de funciones y los imports fuera de ella.

[Kotlin Playground](https://play.kotlinlang.org/) · [Documentación oficial](https://kotlinlang.org/docs/home.html)

## 1. Preparación del entorno de desarrollo

Para desarrollar nuestras primeras aplicaciones de consola en Kotlin utilizaremos **IntelliJ IDEA**, seleccionando Kotlin/JVM como entorno de desarrollo.

La siguiente guía visual explica cómo crear, configurar, abrir y ejecutar proyectos, incluyendo la gestión de repositorios de GitHub Classroom.

**[Abrir guía visual de IntelliJ IDEA](intellij-idea.html)**

## 2. Características principales

Kotlin es un lenguaje de programación desarrollado por JetBrains, presentado en 2011 y cuya primera versión estable apareció en 2016.

| Característica | Descripción |
|---|---|
| Tipado estático | Los tipos se comprueban en tiempo de compilación. |
| Inferencia de tipos | No siempre es necesario declarar explícitamente el tipo. |
| Fuertemente tipado | Restringe las conversiones implícitas entre tipos. |
| Multiparadigma | Imperativo, orientado a objetos y funcional. |
| Compilado | Puede compilar a bytecode JVM, JavaScript, WebAssembly o código nativo. |
| Multiplataforma | Android, escritorio, servidor, web, iOS, etc. |
| Interoperabilidad | Especialmente con Java en la JVM. |
| Null Safety | Control de referencias nulas mediante el sistema de tipos. |
| Sintaxis concisa | Reduce la cantidad de código necesario respecto a Java. |
| Case sensitive | Distingue entre mayúsculas y minúsculas. |
| Gestión de memoria | Automática mediante recolector de basura en la JVM. |

### Primer programa

```kotlin
fun main() {
    println("Hola, mundo!")
}
```

A diferencia de Python:

- Los bloques de código se delimitan mediante llaves.
- La indentación no determina los bloques, aunque debe respetarse por legibilidad.
- El punto y coma es opcional y normalmente se omite.
- No es necesario definir una clase para implementar `main()`.
- Las funciones se declaran mediante `fun`.

## 3. Nomenclatura y convenciones

| Elemento | Nomenclatura | Ejemplo |
|---|---|---|
| Variables | lowerCamelCase | `nombreCompleto` |
| Funciones | lowerCamelCase | `calcularTotal()` |
| Parámetros | lowerCamelCase | `precioUnitario` |
| Constantes | UPPER_SNAKE_CASE | `STOCK_MINIMO` |
| Clases | PascalCase | `CuentaBancaria` |
| Interfaces | PascalCase | `Imprimible` |
| Enumeraciones | PascalCase | `EstadoPedido` |
| Valores de enumeraciones | UPPER_SNAKE_CASE | `PENDIENTE` |
| Paquetes | minúsculas | `es.ies.programacion` |
| Ficheros | PascalCase | `GestionStock.kt` |

### Comentarios y documentación

```kotlin
// Comentario de una línea

/*
   Comentario
   de varias líneas
*/

/**
 * Calcula el precio final de un producto.
 *
 * @param precio Precio original.
 * @param descuento Porcentaje de descuento.
 * @return Precio final.
 */
```

El sistema de documentación de Kotlin se denomina **KDoc**, equivalente en propósito a Javadoc o a los docstrings de Python.

### Paquetes e importaciones

Los paquetes organizan las declaraciones (funciones, clases, etc.) en espacios de nombres. Se declaran al inicio del fichero con `package`; las importaciones (`import`) permiten utilizar declaraciones de otros paquetes sin escribir su nombre completo.

| Python | Kotlin |
|---|---|
| `import math` | `import kotlin.math.*` |
| `from math import sqrt` | `import kotlin.math.sqrt` |
| `from math import sqrt as raiz` | `import kotlin.math.sqrt as raiz` |

La importación con `*` introduce los nombres directamente en el ámbito; no equivale a importar un objeto módulo de Python (`sqrt()` se utiliza sin el prefijo `math`).

Por ejemplo, dentro de la raíz de fuentes del proyecto:

```kotlin
// utilidades/Operaciones.kt
package utilidades

fun sumar(a: Int, b: Int): Int {
    return a + b
}
```

```kotlin
// Main.kt
import utilidades.sumar

fun main() {
    println(sumar(5, 3)) // 8
}
```

`package` precede a los imports y las declaraciones. Por convención, la estructura de carpetas refleja los nombres de los paquetes; en proyectos pequeños se puede omitir `package` (paquete por defecto). El nombre del fichero o del proyecto no define por sí mismo el paquete.

## 4. Tipos de datos

### 4.1. Tipos básicos

| Tipo | Tamaño | Ejemplo |
|---|---:|---|
| `Byte` | 8 bits | `100` |
| `Short` | 16 bits | `2000` |
| `Int` | 32 bits | `25` |
| `Long` | 64 bits | `100000L` |
| `Float` | 32 bits | `3.14F` |
| `Double` | 64 bits | `3.14` |
| `Boolean` | — | `true` |
| `Char` | 16 bits (unidad de código UTF-16 en JVM) | `'A'` |
| `String` | Variable | `"Hola"` |

También existen tipos enteros sin signo: `UByte`, `UShort`, `UInt` y `ULong`.

```kotlin
val edad: Int = 25
val poblacion: Long = 8000000L
val temperatura: Float = 23.5F
val precio: Double = 19.99
val activo: Boolean = true
val letra: Char = 'A'
val nombre: String = "Diego"
```

### 4.2. Inferencia de tipos

Kotlin puede deducir el tipo a partir del valor asignado.

```kotlin
val edad = 25          // Int
val precio = 19.99     // Double
val nombre = "Diego"   // String
val activo = true      // Boolean
```

A diferencia de Python, una vez determinado el tipo estático de una variable, no puede cambiarse.

```kotlin
var dato = 10

dato = 20       // Correcto
dato = "Hola"   // Error de compilación
```

### 4.3. Otros tipos especiales

| Tipo | Significado |
|---|---|
| `Any` | Supertipo de todos los tipos no nulables. |
| `Any?` | Admite cualquier valor, incluido `null`. |
| `Unit` | Ausencia de un resultado significativo, similar a `void`. |
| `Nothing` | Tipo sin valores posibles; representa una ejecución que nunca retorna normalmente. |
| `Nothing?` | Su único valor posible es `null`. |

**Diferencia entre `Unit` y `Nothing`**

Cuando una función con tipo de retorno `Unit` termina normalmente, la ejecución continúa en el punto desde el que fue llamada, aunque no devuelve un resultado significativo. En cambio, una función cuyo tipo de retorno es `Nothing` nunca puede terminar normalmente: por ejemplo, siempre lanza una excepción.

![Comparación del flujo de ejecución con Unit y Nothing](assets/nothing-unit.svg)

Ejemplo con `Unit`:

```kotlin
fun saludar(): Unit {
    println("Hola")
}

fun main() {
    saludar()
    println("Fin del programa")
}
```

Se ejecutan ambas instrucciones de `main()`.

Ejemplo con `Nothing`:

```kotlin
fun lanzarError(): Nothing {
    throw IllegalArgumentException("Error")
}

fun main() {
    lanzarError()
    println("Fin del programa") // Código inalcanzable
}
```

El compilador sabe que `lanzarError()` nunca retorna normalmente y puede detectar que la instrucción siguiente es inalcanzable. Si se captura la excepción, el flujo se transfiere al bloque `catch` correspondiente.

**Uso de `Nothing` con excepciones**

En Kotlin, `throw` es una expresión de tipo `Nothing`. Este tipo es un subtipo de todos los demás tipos: como no puede producir un valor, es posible utilizar una expresión de tipo `Nothing` donde se espera cualquier otro tipo.

Por ejemplo, junto al operador Elvis (`?:`):

```kotlin
val edad: Int = readln().toIntOrNull()
    ?: throw IllegalArgumentException("Edad incorrecta")
```

- Si la conversión es correcta, se asigna un `Int` a `edad`.
- Si devuelve `null`, se lanza la excepción y no se realiza la asignación.

La gestión del error también puede modularizarse mediante funciones:

```kotlin
fun lanzarError(mensaje: String): Nothing {
    throw IllegalArgumentException(mensaje)
}

fun pedirEdad(): Int {
    print("Introduce tu edad: ")

    return readln().toIntOrNull()
        ?: lanzarError("Edad incorrecta")
}
```

El compilador sabe que `pedirEdad()` devolverá un `Int` siempre que termine normalmente.

No todas las funciones que pueden lanzar una excepción tienen tipo de retorno `Nothing`. Solo se utiliza cuando no existe ningún camino de ejecución que permita retornar normalmente.

```kotlin
fun comprobarEdad(edad: Int): Unit {
    if (edad < 0) {
        throw IllegalArgumentException("Edad incorrecta")
    }
}
```

Esta función tiene tipo de retorno `Unit` porque, si la edad es correcta, termina normalmente.

**La función `TODO()`**

La biblioteca estándar de Kotlin proporciona `TODO()` para señalar partes de un programa que están pendientes de implementar.

```kotlin
fun calcularTotal(precio: Double, cantidad: Int): Double {
    TODO("Implementar cálculo del total")
}
```

`TODO()` tiene tipo de retorno `Nothing`, ya que siempre lanza un `NotImplementedError`. Por ello, el compilador acepta temporalmente una función pendiente de implementar aunque todavía no devuelva el tipo de dato indicado en su cabecera.

### 4.4. Cadenas de caracteres

Las cadenas son inmutables y permiten interpolación mediante `$`.

```kotlin
val nombre = "Diego"
val edad = 25

println("Hola, $nombre")
println("Tienes $edad años")
println("El próximo año tendrás ${edad + 1}")
```

Equivalente a las f-strings de Python.

```kotlin
val texto = "Programación"

texto.length
texto.uppercase()
texto.lowercase()
texto.contains("gram")
texto.substring(0, 3)
texto.replace("Pro", "Re")
texto.trim()
texto.split("a")
texto[0]
```

Las cadenas de caracteres son **inmutables**. Métodos como `uppercase()`, `lowercase()`, `replace()`, `trim()` y `substring()` devuelven una cadena con el resultado de la operación sin modificar el contenido de la cadena original. No se garantiza una nueva instancia de memoria en todos los casos (por ejemplo, si el resultado no cambia); lo importante es que no hay modificación in situ. `length` es una propiedad, `contains()` devuelve un booleano, `split()` devuelve una lista y los corchetes permiten acceder a un `Char`.

```kotlin
val texto = "Programación"
val mayusculas = texto.uppercase()

println(texto)       // Programación
println(mayusculas)  // PROGRAMACIÓN

texto.uppercase()    // Se descarta el resultado
println(texto)       // Programación
```

Si queremos sustituir el valor de una variable, debe ser `var`:

```kotlin
var texto = "Programación"
texto = texto.uppercase()
println(texto) // PROGRAMACIÓN
```

Es la variable la que pasa a contener otro valor, no la cadena original la que cambia. En Python sucede lo mismo con `str.upper()`.

Cadenas multilínea:

```kotlin
val mensaje = """
    Bienvenido al programa.
    Selecciona una opción.
    Gracias por participar.
""".trimIndent()
```

**Formateo de cadenas y números (Kotlin/JVM)**

La interpolación `$` inserta valores, pero para controlar su presentación —por ejemplo, mostrar un precio con dos decimales— podemos usar `format()`.

```python
precio = 19.5
print(f"Precio: {precio:.2f} €")
```

```kotlin
val precio = 19.5
println("Precio: %.2f €".format(precio))
```

| Formato | Significado |
|---|---|
| `%s` | Cadena de caracteres |
| `%d` | Número entero |
| `%.2f` | Decimal con dos cifras decimales |
| `%05d` | Entero de cinco posiciones, rellenado con ceros |

El separador decimal depende de la configuración regional. Si necesitamos que sea siempre un punto, podemos especificarla: `"%.2f".format(java.util.Locale.US, precio)`.

## 5. Declaración de variables: val vs var

![Comparación visual entre val y var](assets/val-var.svg)

La sintaxis general es:

```kotlin
val identificador: Tipo = valor
var identificador: Tipo = valor
```

### Constantes: const val

Las constantes de tiempo de compilación se declaran mediante `const val`.

```kotlin
const val IVA = 0.21
const val STOCK_MINIMO = 3

fun main() {
    val precio = 100.0
    println(precio * (1 + IVA))
}
```

| Característica | `var` | `val` | `const val` |
|---|:---:|:---:|:---:|
| Permite reasignación | Sí | No | No |
| Inicialización en ejecución | Sí | Sí | No |
| Constante de compilación | No | No necesariamente | Sí |
| Declaración local | Sí | Sí | No |

`const val` se puede declarar a nivel de fichero, en un `object` o en un `companion object`, y debe tener un tipo primitivo o `String` y un valor constante de compilación. No puede tener un getter personalizado.

La principal diferencia entre `val` y `const val` es el momento en el que debe conocerse su valor. Un `val` es una referencia o propiedad de solo lectura (una variable local no se puede reasignar una vez inicializada) y puede inicializarse durante la ejecución, por ejemplo, mediante una función, entrada por teclado o cálculo con otros valores.

En cambio, `const val` exige un valor conocido en tiempo de compilación. El compilador puede incorporar su valor directamente donde se utiliza. No admite llamadas a funciones como inicializador, ni se puede declarar dentro de `main()`.

```kotlin
const val LIMITE = 100
const val DOBLE_LIMITE = LIMITE * 2

fun main() {
    val nombre = readln()         // Valor conocido al ejecutar
    val longitud = nombre.length // Solo lectura, calculado al ejecutar
    val limiteLocal = 100         // Válido, no necesita const

    // const val entrada = readln() // Error: no es constante
    // const val LOCAL = 10         // Error: const no es local
}
```

**Importante:** `val` no implica que el objeto referenciado sea inmutable.

```kotlin
val numeros = mutableListOf(1, 2, 3)

numeros.add(4)             // Correcto
numeros = mutableListOf(5) // Error
```

Como buena práctica, se recomienda utilizar `val` por defecto y recurrir a `var` únicamente cuando sea necesario reasignar.

### Buenas prácticas en programación estructurada

Se recomienda evitar las variables globales y mantener el estado del programa dentro de `main()` o de las funciones, utilizando parámetros y valores de retorno para intercambiar información. Las constantes de uso general se pueden declarar a nivel de fichero.

Kotlin permite propiedades de nivel superior tanto `val` como `var`; no es una prohibición del lenguaje. Pueden tener sentido en otros diseños (por ejemplo, una configuración de solo lectura), pero el estado global mutable tiene dependencias ocultas y dificulta las pruebas. Además, `private` a nivel de fichero limita la visibilidad a ese fichero.

```kotlin
private const val STOCK_MINIMO = 3

fun reponer(stock: Int, cantidad: Int): Int {
    return stock + cantidad
}

fun main() {
    var stock = 10
    stock = reponer(stock, 5)
    println(stock)
    println(STOCK_MINIMO)
}
```

## 6. Null Safety

Una de las características más importantes de Kotlin es el tratamiento de los valores nulos.

Por defecto, una variable no admite `null`.

```kotlin
var nombre: String = "Diego"
nombre = null // Error
```

Para permitirlo, se añade `?` al tipo.

```kotlin
var nombre: String? = null
```

| Operador o sintaxis | Función |
|---|---|
| `?` | Declara un tipo nulable. |
| `?.` | Acceso seguro. |
| `?:` | Operador Elvis: valor alternativo. |
| `!!` | Fuerza el tratamiento como no nulo. |

```kotlin
val nombre: String? = null

val longitud = nombre?.length
val resultado = nombre?.length ?: 0
val nombreFinal = nombre ?: "Desconocido"
```

También permite la conversión inteligente de tipos (*smart cast*).

```kotlin
val nombre: String? = "Diego"

if (nombre != null) {
    println(nombre.length)
}
```

Conviene evitar `!!` siempre que sea posible, ya que puede provocar una excepción `NullPointerException`.

### Operador de acceso seguro (`?.`)

El operador de acceso seguro permite acceder a las propiedades o métodos de una referencia nulable sin provocar una excepción cuando esta contiene `null`.

La expresión `nombre?.length` devuelve la longitud si `nombre` no es nulo. Si contiene `null`, no se accede a la propiedad y se obtiene `null`. El tipo inferido de `longitud` será `Int?` (entero nulable). No es obligatorio proporcionar un valor alternativo.

![Flujo del acceso seguro](assets/acceso-seguro.svg)

```kotlin
fun mostrarLongitud(nombre: String?) {
    val longitud: Int? = nombre?.length
    println(longitud)
}

fun main() {
    mostrarLongitud("Ana") // 3
    mostrarLongitud(null)  // null (sin excepción)
}
```

Equivale a:

```kotlin
val longitud: Int? = if (nombre != null) nombre.length else null
```

El compilador comprueba los tipos **antes de ejecutar** el programa; el IDE detecta y marca el error de compilación mientras escribes.

| Instrucción (nombre: String?) | ¿Compila? | Motivo |
|---|:---:|---|
| `val n = nombre.length` | No | Se intenta acceder sin comprobar si es nulo. |
| `val n = nombre?.length` | Sí | n es Int?; puede ser null. |
| `val n: Int? = nombre?.length` | Sí | Se acepta el resultado nulable. |
| `val n: Int = nombre?.length` | No | No se puede asignar Int? a Int. |
| `val n: Int = nombre?.length ?: 0` | Sí | 0 es el valor alternativo si nombre es null. |

Una vez tienes una referencia nulable, Kotlin te obliga a gestionarla si deseas usarla como no nulable:

```kotlin
val longitud = nombre?.length

// println(longitud + 1) // Error: longitud podría ser null
println(longitud)        // Válido: println acepta valores nulos
println(longitud?.plus(1)) // null si longitud es null
println((longitud ?: 0) + 1)
```

El Elvis `?:` evalúa su parte derecha únicamente si la parte izquierda es nula. Puedes proporcionar un valor por defecto, retornar de la función o lanzar una excepción si no tendría sentido continuar.

```kotlin
fun saludar(nombre: String?) {
    val nombreValido = nombre ?: return
    println("Hola, $nombreValido")
}
```

También es posible encadenar accesos seguros, como `nombre?.trim()?.uppercase()`. En una cadena de accesos, si un receptor es nulo, el resto de esa cadena no se evalúa. El método ni siquiera se ejecuta.

El IDE puede ofrecer soluciones automáticas como añadir `?.` o `!!`, pero debemos elegir el comportamiento correcto. `!!` no resuelve el caso nulo: lo convierte en un posible fallo en tiempo de ejecución. El objetivo no es eliminar avisos del IDE a cualquier precio, sino decidir qué significa un valor ausente en nuestro programa.

**Tipos genéricos y elementos nulables**

Los tipos de las colecciones se indican entre `<` y `>` (por ejemplo, `List<Int>` contiene enteros y `Map<String, Double>` asocia cadenas a decimales). La posición de `?` determina qué puede ser nulo:

| Tipo | Significado |
|---|---|
| `List<String>` | Lista no nula de cadenas no nulas |
| `List<String?>` | Lista no nula que admite elementos nulos |
| `List<String>?` | La propia lista puede ser nula; sus elementos no |
| `List<String?>?` | Tanto la lista como sus elementos pueden ser nulos |

```kotlin
val nombres: List<String?> = listOf("Ana", null)
val longitud: Int? = nombres[1]?.length // null
val lista: List<String>? = null
println(lista?.size) // null
```

## 7. Conversiones de tipos

Kotlin no realiza conversiones numéricas implícitas en las asignaciones entre variables de distintos tipos.

```kotlin
val numero: Int = 10

val decimal: Double = numero.toDouble()
```

| Método | Conversión |
|---|---|
| `toByte()` | Byte |
| `toShort()` | Short |
| `toInt()` | Int |
| `toLong()` | Long |
| `toFloat()` | Float |
| `toDouble()` | Double |
| `toString()` | String |

```kotlin
val numero = "123".toInt()
val precio = "19.99".toDouble()
val entero = 3.99.toInt() // 3
val texto = 123.toString()
```

### Conversiones en operaciones aritméticas

Aunque Kotlin no realiza conversiones numéricas implícitas en las asignaciones entre variables de distinto tipo, los operadores aritméticos admiten diferentes combinaciones de tipos numéricos. Están sobrecargados para estas combinaciones y el tipo resultante depende de los operandos y de la operación realizada.

Por ejemplo, la división de un `Int` por un `Double` devuelve un `Double`. En la JVM se convierte el operando entero al tipo adecuado para calcular la operación en coma flotante, sin cambiar el tipo de la variable original.

```kotlin
val num = 10

val decimal: Double = num / 0.5
println(decimal) // 20.0

// val otro: Double = num // Error: Int no se asigna a Double
val otro: Double = num.toDouble() // Correcto

val a = 7 / 2   // Int: 3
val b = 7 / 2.0 // Double: 3.5
// val c: Double = 7 / 2 // Error: el resultado es Int
val d = (7 / 2).toDouble() // 3.0; la división entera ya ocurrió
```

El tipo esperado a la izquierda de la asignación no convierte por sí solo el resultado de la expresión.

### Conversiones seguras

```kotlin
val numero = "abc".toIntOrNull()

println(numero) // null
```

```kotlin
val numero = "abc".toIntOrNull() ?: 0
```

### Comprobación y conversión de objetos

```kotlin
val dato: Any = "Hola"

if (dato is String) {
    println(dato.length)
}
```

| Operador | Función |
|---|---|
| `is` | Comprueba el tipo. |
| `!is` | Comprueba que no es de ese tipo. |
| `as` | Conversión de referencia explícita. |
| `as?` | Conversión segura; devuelve `null` si falla. |

```kotlin
val texto = dato as String
val numero = dato as? Int // null
```

## 8. Entrada y salida de datos

### Salida estándar

```kotlin
print("Hola")
println("Hola")
println("Resultado: ${10 + 5}")
```

### Entrada estándar

```kotlin
print("Introduce tu nombre: ")
val nombre = readln()

print("Introduce tu edad: ")
val edad = readln().toInt()
```

Entrada con conversión segura:

```kotlin
print("Introduce tu edad: ")
val edad = readln().toIntOrNull()
```

| Kotlin | Python |
|---|---|
| `readln()` | `input()` |
| `readln().toInt()` | `int(input())` |
| `println()` | `print()` |
| `print()` | `print(..., end="")` |

Para los programas interactivos de consola utilizaremos habitualmente `readln()`. Lee una línea completa sin incluir su terminador; un Enter sin texto produce una cadena vacía (`""`), no `null`. Si se alcanza el final de la entrada (EOF), `readln()` lanza una excepción mientras que `readlnOrNull()` devuelve `null`. Esta última es útil si procesamos entradas redirigidas o leemos hasta EOF de forma controlada. `toIntOrNull()` tiene un propósito diferente: validar el formato del número.

**Lectura de caracteres y palabras**

Para obtener caracteres o palabras a partir de una línea de texto:

```kotlin
print("Introduce una inicial: ")
val inicial: Char? = readln().trim().firstOrNull()
println(inicial ?: "Entrada vacía")

print("Introduce una palabra: ")
val palabra = readln().trim().split(Regex("\\s+")).first()
println(palabra)
```

Aquí se sigue consumiendo la línea completa; después se extrae su primer carácter o palabra. Para obtener todas las palabras, filtrando vacías:

```kotlin
val palabras = readln().trim()
    .split(Regex("\\s+"))
    .filter { it.isNotEmpty() }
```

En Kotlin/JVM se puede usar un `Scanner` de Java para leer tokens separados por espacios sin consumir necesariamente el resto de la línea:

```kotlin
import java.util.Scanner

fun main() {
    val scanner = Scanner(System.`in`)
    print("Introduce dos palabras: ")
    val primera = scanner.next()
    val segunda = scanner.next()
    println("$primera / $segunda")
}
```

También existen lectores de Java como `System.in.reader()` que permiten leer un carácter (retornan su código como Int, o -1 al terminar) o bloques de caracteres. En una terminal normal, la entrada suele quedar retenida hasta pulsar Enter; leer directamente una tecla sin Enter necesita manejo específico de terminal. Para evitar problemas de almacenamiento intermedio, no conviene mezclar `Scanner`, `readln()` y otros lectores del mismo flujo en un programa.

## 9. Operadores

### 9.1. Aritméticos

| Operador | Operación |
|---|---|
| `+` | Suma |
| `-` | Resta |
| `*` | Multiplicación |
| `/` | División |
| `%` | Resto |
| `++` | Incremento |
| `--` | Decremento |

```kotlin
val a = 7
val b = 2

println(a / b)            // 3
println(a.toDouble() / b) // 3.5
println(a % b)            // 1
```

A diferencia de Python, la división entre dos enteros produce un entero, truncando hacia cero.

Kotlin no dispone del operador `**` para potencias.

```kotlin
import kotlin.math.pow

fun main() {
    val resultado = 2.0.pow(3) // 8.0
}
```

### 9.2. Relacionales

| Operador | Operación |
|---|---|
| `==` | Igualdad estructural |
| `!=` | Desigualdad estructural |
| `>` | Mayor que |
| `<` | Menor que |
| `>=` | Mayor o igual |
| `<=` | Menor o igual |
| `===` | Igualdad referencial |
| `!==` | Desigualdad referencial |

`==` compara la igualdad según `equals()`, mientras que `===` comprueba si dos referencias apuntan al mismo objeto. Para tipos primitivos representados como tales, la igualdad referencial puede equivaler a la comparación de valores.

### 9.3. Lógicos

| Kotlin | Python |
|---|---|
| `&&` | `and` |
| <code>&#124;&#124;</code> | `or` |
| `!` | `not` |

```kotlin
val acceso = edad >= 18 && activo
val descuento = estudiante || jubilado
val bloqueado = !activo
```

Los operadores `&&` y `||` realizan una evaluación en cortocircuito: el segundo operando solo se evalúa cuando es necesario determinar el resultado de la expresión.

### 9.4. Asignación

```kotlin
var numero = 10

numero += 5
numero -= 2
numero *= 3
numero /= 2
numero %= 4

numero++
numero--
```

### 9.5. Pertenencia y rangos

```kotlin
val edad = 25

edad in 18..65
edad !in 18..65
```

```kotlin
val nombres = listOf("Ana", "Luis")

"Ana" in nombres    // true
"Pedro" !in nombres // true
```

## 10. Expresiones y sentencias

Una **expresión** produce un valor. Una **sentencia** realiza una acción.

Una particularidad de Kotlin es que muchas estructuras de control también pueden utilizarse como expresiones.

```kotlin
val mayor = if (a > b) a else b
```

Equivalente en Python:

```python
mayor = a if a > b else b
```

Kotlin no tiene operador ternario `? :`, porque `if` puede cumplir esa función.

También pueden utilizarse como expresiones `when` y `try`.

```kotlin
val numero = try {
    readln().toInt()
} catch (e: NumberFormatException) {
    0
}
```

Sin embargo, las asignaciones y los bucles `for` y `while` no son expresiones que produzcan un valor utilizable.

## 11. Estructuras de control de flujo

### 11.1. Condicional simple

```kotlin
if (edad >= 18) {
    println("Mayor de edad")
}
```

### 11.2. Condicional doble

```kotlin
if (edad >= 18) {
    println("Mayor de edad")
} else {
    println("Menor de edad")
}
```

### 11.3. Condicional múltiple

```kotlin
if (nota >= 9) {
    println("Sobresaliente")
} else if (nota >= 7) {
    println("Notable")
} else if (nota >= 5) {
    println("Aprobado")
} else {
    println("Suspenso")
}
```

### 11.4. Estructura when

Equivalente al `switch` de Java, aunque mucho más flexible.

```kotlin
when (opcion) {
    1 -> println("Añadir")
    2 -> println("Eliminar")
    3 -> println("Consultar")
    0 -> println("Salir")
    else -> println("Opción incorrecta")
}
```

Permite agrupar valores y utilizar rangos (ejemplo con nota entera).

```kotlin
val calificacion = when (nota) {
    0, 1, 2, 3, 4 -> "Suspenso"
    5, 6 -> "Aprobado"
    in 7..8 -> "Notable"
    in 9..10 -> "Sobresaliente"
    else -> "Nota incorrecta"
}
```

También puede utilizarse sin argumento.

```kotlin
val calificacion = when {
    nota < 0 || nota > 10 -> "Incorrecta"
    nota >= 9 -> "Sobresaliente"
    nota >= 7 -> "Notable"
    nota >= 5 -> "Aprobado"
    else -> "Suspenso"
}
```

No necesita `break` al finalizar cada alternativa.

## 12. Estructuras repetitivas

### 12.1. Rangos

Antes de estudiar `for`, es importante conocer los rangos y progresiones.

![Rangos y progresiones en Kotlin](assets/rangos.svg)

| Kotlin | Python |
|---|---|
| `1..5` | `range(1, 6)` |
| `1..<5` | `range(1, 5)` |
| `1 until 5` | `range(1, 5)` |
| `5 downTo 1` | `range(5, 0, -1)` |
| `1..9 step 2` | `range(1, 10, 2)` |

### 12.2. Bucle for

```kotlin
for (i in 1..5) {
    println(i)
}
```

Recorrido de una colección:

```kotlin
val nombres = listOf("Ana", "Luis", "Pedro")

for (nombre in nombres) {
    println(nombre)
}
```

Recorrido por índices:

```kotlin
for (i in nombres.indices) {
    println(nombres[i])
}
```

**Comparación con el bucle `for` de Java y C**

Kotlin no dispone de la estructura clásica de tres partes (inicialización, condición y actualización). En su lugar, utiliza rangos, progresiones y elementos de colecciones. En Java o C podemos escribir `for (int i = 0; i < 10; i++)`. En Kotlin se utiliza un rango/progresión mediante `for (i in 0..<10)`. Si necesitas una condición o actualización arbitraria, utiliza un `while`.

```java
for (int i = 0; i < 10; i += 2) {
    System.out.println(i);
}
```

```kotlin
for (i in 0..<10 step 2) {
    println(i)
}
```

```kotlin
var i = 0
while (i < 10) {
    println(i)
    i += 2
}
```

**Recorrido con índice y valor: desestructuración**

```kotlin
for ((indice, nombre) in nombres.withIndex()) {
    println("$indice: $nombre")
}
```

`withIndex()` sería el equivalente a `enumerate()` de Python.

La función `withIndex()` proporciona un iterable cuyos elementos son objetos `IndexedValue<T>`, que contienen las propiedades `index: Int` y `value: T`. Kotlin permite la **desestructuración**: asignar varias partes de un objeto a variables separadas usando paréntesis. En un `for`, la desestructuración se aplica a cada objeto del iterable.

```kotlin
val nombres = listOf("Ana", "Luis", "Pedro")

// Sin desestructurar:
for (elemento in nombres.withIndex()) {
    println("${elemento.index}: ${elemento.value}")
}

// Desestructurando el mismo objeto:
for ((indice, nombre) in nombres.withIndex()) {
    println("$indice: $nombre")
}
```

La desestructuración utiliza funciones `component1()`, `component2()`, etc. No depende del concepto de tupla.

```kotlin
val primerElemento = nombres.withIndex().first()
val (indice, nombre) = primerElemento

// Equivale a:
// val indice = primerElemento.component1()
// val nombre = primerElemento.component2()
```

Kotlin no dispone de un tipo tupla general como Python. Sí tiene `Pair<A, B>` y `Triple<A, B, C>`, que también permiten desestructurarse (ver 13.8). Las `data class` generan automáticamente estas funciones para sus propiedades del constructor principal.

### 12.3. Bucle while

```kotlin
var contador = 1

while (contador <= 5) {
    println(contador)
    contador++
}
```

### 12.4. Bucle do-while

A diferencia de Python, Kotlin incorpora esta estructura de forma nativa.

```kotlin
var opcion: String

do {
    print("Introduce una opción (0 para salir): ")
    opcion = readln()
} while (opcion != "0")
```

Resulta especialmente útil para menús y validación de entradas sin recurrir a bucles infinitos.

### 12.5. Función repeat()

```kotlin
repeat(5) {
    println("Hola")
}
```

Con índice:

```kotlin
repeat(5) { indice ->
    println(indice)
}
```

### 12.6. Alteración del flujo

| Sentencia | Función |
|---|---|
| `break` | Finaliza el bucle. |
| `continue` | Salta a la siguiente iteración. |
| `return` | Finaliza una función. |

**Etiquetas en bucles anidados**

Las etiquetas permiten indicar explícitamente sobre qué bucle debe actuar una instrucción `break` o `continue` cuando existen bucles anidados.

```kotlin
exterior@ for (i in 1..5) {
    for (j in 1..5) {
        if (i == 3 && j == 2) {
            break@exterior
        }
    }
}
```

`exterior@` declara una **etiqueta** asociada al bucle externo. `break@exterior` indica qué bucle queremos finalizar. Sin la etiqueta, `break` solo finalizaría el bucle más interno; con la etiqueta, salen ambos bucles y la ejecución continúa justo después del bucle exterior.

![Comparación de un break simple y un break etiquetado](assets/etiquetas.svg)

```kotlin
exterior@ for (i in 1..3) {
    for (j in 1..3) {
        if (i == 2 && j == 2) {
            break@exterior
        }
        println("i=$i, j=$j")
    }
}
println("Fin")
```

Salida:

```text
i=1, j=1
i=1, j=2
i=1, j=3
i=2, j=1
Fin
```

Si utilizáramos solo `break`, también se ejecutaría el bucle exterior para `i = 3`. Si utilizáramos `continue@exterior`, se saltaría el resto de la iteración externa actual y comenzaría la siguiente (i = 3). Las etiquetas llevan la arroba al final en su declaración (`exterior@`) y justo después de la palabra reservada en su uso (`break@exterior`).

Como norma, conviene no abusar de estas construcciones. En ocasiones, separar la búsqueda en una función y usar un `return` puede ser más claro; cuando hay bucles anidados y la intención es terminar uno concreto, las etiquetas permiten expresarla directamente.

## 13. Funciones

### 13.1. Sintaxis general

```kotlin
fun nombreFuncion(parametro: Tipo): TipoRetorno {
    // Instrucciones
    return resultado
}
```

Ejemplo:

```kotlin
fun sumar(a: Int, b: Int): Int {
    return a + b
}

fun main() {
    val resultado = sumar(5, 3)
    println(resultado)
}
```

### 13.2. Funciones sin retorno

```kotlin
fun saludar(nombre: String): Unit {
    println("Hola, $nombre")
}
```

El tipo `Unit` puede omitirse.

```kotlin
fun saludar(nombre: String) {
    println("Hola, $nombre")
}
```

### 13.3. Funciones de expresión única

```kotlin
fun sumar(a: Int, b: Int): Int = a + b
```

También permite inferir el tipo de retorno en este caso.

```kotlin
fun sumar(a: Int, b: Int) = a + b
```

### 13.4. Parámetros con valores por defecto

```kotlin
fun saludar(nombre: String, saludo: String = "Hola") {
    println("$saludo, $nombre")
}

saludar("Diego")
saludar("Diego", "Buenos días")
```

### 13.5. Argumentos nombrados

```kotlin
fun calcularTotal(
    precio: Double,
    cantidad: Int,
    descuento: Double = 0.0
): Double {
    return precio * cantidad * (1 - descuento)
}
```

```kotlin
val total = calcularTotal(
    cantidad = 3,
    precio = 10.0,
    descuento = 0.10
)
```

### 13.6. Número variable de argumentos

```kotlin
fun sumar(vararg numeros: Int): Int {
    return numeros.sum()
}

println(sumar(1, 2, 3, 4))
```

Similar a `*args` en Python.

### 13.7. Sobrecarga de funciones

Kotlin permite definir varias funciones con el mismo nombre y diferentes listas de parámetros.

```kotlin
fun sumar(a: Int, b: Int): Int {
    return a + b
}

fun sumar(a: Double, b: Double): Double {
    return a + b
}

fun sumar(a: Int, b: Int, c: Int): Int {
    return a + b + c
}
```

### 13.8. Retorno de varios valores

Kotlin no dispone de tuplas generales como Python, pero incorpora `Pair` y `Triple`.

```kotlin
fun calcular(a: Int, b: Int): Pair<Int, Int> {
    return Pair(a + b, a - b)
}

val (suma, resta) = calcular(10, 5)
```

Para estructuras más complejas, es preferible utilizar una `data class`.

### 13.9. Funciones lambda

```kotlin
val sumar: (Int, Int) -> Int = { a, b -> a + b }

println(sumar(5, 3))
```

Con un único parámetro puede utilizarse el identificador implícito `it`.

```kotlin
val cuadrado: (Int) -> Int = { it * it }
```

### 13.10. Funciones de orden superior

Son funciones que reciben otras funciones como parámetros o las devuelven.

```kotlin
fun operar(
    a: Int,
    b: Int,
    operacion: (Int, Int) -> Int
): Int {
    return operacion(a, b)
}

val resultado = operar(5, 3) { a, b -> a + b }
```


El parámetro `operacion` tiene tipo `(Int, Int) -> Int`: recibe dos enteros y devuelve un entero.

**Sintaxis de la lambda como último argumento (trailing lambda)**

Cuando el último parámetro de una función es de tipo función, Kotlin permite escribir la expresión lambda que se le pasa como argumento fuera de los paréntesis de la llamada. Por convención, se suele colocar el parámetro de tipo función al final para aprovechar esta sintaxis y mejorar la legibilidad.

Estas dos llamadas son equivalentes:

```kotlin
val resultado1 = operar(5, 3, { a, b -> a + b })
val resultado2 = operar(5, 3) { a, b -> a + b }

println(resultado1) // 8
println(resultado2) // 8
```

Si la lambda es el único argumento de la llamada, también se pueden omitir por completo los paréntesis. Esta sintaxis es específica de las expresiones lambda: las referencias a funciones y las variables de tipo función se pasan dentro de los paréntesis.

**Referencias a funciones**

En lugar de pasar una expresión lambda, también podemos pasar una referencia a una función previamente definida, siempre que su tipo sea compatible con el parámetro de tipo función esperado.

```kotlin
fun sumar(a: Int, b: Int): Int {
    return a + b
}

fun multiplicar(a: Int, b: Int): Int {
    return a * b
}

val resultado1 = operar(10, 5, ::sumar)
val resultado2 = operar(10, 5, ::multiplicar)

println(resultado1) // 15
println(resultado2) // 50
```

El operador `::` permite obtener una referencia a una función declarada mediante `fun`. La expresión `sumar(10, 5)` ejecuta la función y obtiene su resultado; `::sumar` obtiene una referencia a la función, sin ejecutarla. Será `operar()` la que decida cuándo y con qué argumentos ejecutarla.

**Almacenar referencias a funciones en variables**

Una referencia a una función también puede almacenarse en una variable de tipo función y utilizarse posteriormente.

```kotlin
val operacion: (Int, Int) -> Int = ::sumar

println(operacion(10, 5)) // 15
```

Si utilizamos `var`, podemos sustituirla por una referencia a otra función compatible:

```kotlin
var operacion: (Int, Int) -> Int = ::sumar

println(operacion(10, 5)) // 15

operacion = ::multiplicar

println(operacion(10, 5)) // 50
```

**Comparación con Python**

| Python | Kotlin |
|---|---|
| `operar(10, 5, sumar)` | `operar(10, 5, ::sumar)` |
| `operar(10, 5, lambda a, b: a + b)` | `operar(10, 5) { a, b -> a + b }` |
| `operacion = sumar` | `val operacion = ::sumar` |
| `operacion(10, 5)` | `operacion(10, 5)` |

La principal diferencia es que Kotlin utiliza `::` para obtener una referencia a una función declarada mediante `fun`, mientras que en Python basta con utilizar su nombre sin paréntesis.

### 13.11. Funciones de extensión

Permiten añadir funcionalidad a un tipo existente sin modificar su clase ni heredar de ella.

```kotlin
fun String.contarVocales(): Int {
    return count { it.lowercaseChar() in "aeiou" }
}

println("Hola".contarVocales()) // 2
```

## 14. Estructuras de datos complejas

Kotlin diferencia entre arrays y colecciones. Además, las colecciones pueden proporcionar una interfaz de solo lectura o una interfaz mutable.

![Clasificación de las estructuras de datos](assets/colecciones.svg)

### Comparativa general

| Estructura | Ordenada por posición | Duplicados | Tamaño modificable |
|---|:---:|:---:|:---:|
| `Array` | Sí | Sí | No |
| `List` | Sí | Sí | No desde su interfaz |
| `MutableList` | Sí | Sí | Sí |
| `Set` | No | No | No desde su interfaz |
| `MutableSet` | No | No | Sí |
| `Map` | Por claves | Claves únicas (valores repetibles) | No desde su interfaz |
| `MutableMap` | Por claves | Claves únicas (valores repetibles) | Sí |

Los conjuntos y mapas pueden mantener un orden de iteración dependiendo de su implementación, pero no se accede a ellos mediante posiciones como en una lista. La interfaz de solo lectura no garantiza que el objeto subyacente no pueda modificarse desde otra referencia mutable.

### 14.1. Arrays

Estructuras de tamaño fijo cuyos elementos pueden modificarse.

```kotlin
val numeros = arrayOf(10, 20, 30, 40)
val nombres = arrayOf("Ana", "Luis", "Pedro")
```

Declaración explícita:

```kotlin
val numeros: Array<Int> = arrayOf(1, 2, 3)
```

Arrays especializados para tipos primitivos:

```kotlin
val enteros = intArrayOf(1, 2, 3)
val decimales = doubleArrayOf(1.5, 2.5)
val booleanos = booleanArrayOf(true, false)
```

Inicialización:

```kotlin
val numeros = IntArray(5)
// [0, 0, 0, 0, 0]

val cuadrados = IntArray(5) { it * it }
// [0, 1, 4, 9, 16]
```

Operaciones:

```kotlin
numeros[0] = 10

println(numeros[0])
println(numeros.size)
println(numeros.first())
println(numeros.last())
println(numeros.contentToString())
```

Los índices comienzan en cero y no se admiten índices negativos como en Python.

### 14.2. Listas (List y MutableList)

Colecciones ordenadas que permiten elementos duplicados.

**Lista de solo lectura:**

```kotlin
val numeros: List<Int> = listOf(10, 20, 30)
```

**Lista mutable:**

```kotlin
val numeros: MutableList<Int> = mutableListOf(10, 20, 30)
```

Lista vacía:

```kotlin
val numeros = mutableListOf<Int>()
```

Otras formas de inicialización:

```kotlin
val nombres = emptyList<String>() // Lista de solo lectura vacía
val ceros = MutableList(5) { 0 } // [0, 0, 0, 0, 0]
val cuadrados = List(5) { it * it } // [0, 1, 4, 9, 16]
```

La lambda recibe el índice de cada posición, desde cero. Para acceder sin lanzar una excepción si el índice no existe, usamos `getOrNull()` (también disponible para arrays):

```kotlin
val numeros = listOf(10, 20, 30)
println(numeros.getOrNull(1)) // 20
println(numeros.getOrNull(8)) // null
```

Operaciones principales:

| Operación | Kotlin | Python |
|---|---|---|
| Añadir | `add(10)` | `append(10)` |
| Insertar | `add(0, 10)` | `insert(0, 10)` |
| Eliminar valor | `remove(10)` | `remove(10)` |
| Eliminar posición | `removeAt(0)` | `pop(0)` |
| Modificar | `lista[0] = 5` | `lista[0] = 5` |
| Tamaño | `lista.size` | `len(lista)` |
| Vaciar | `clear()` | `clear()` |
| Ordenar in situ | `sort()` | `sort()` |
| Copia ordenada | `sorted()` | `sorted(lista)` |
| Buscar índice | `indexOf(10)` | `index(10)` |
| Comprobar pertenencia | `10 in lista` | `10 in lista` |

`indexOf()` devuelve -1 si no encuentra el elemento, a diferencia de `index()` de Python, que lanza una excepción. `remove()` en Kotlin devuelve un booleano indicando si eliminó el elemento.

```kotlin
val numeros = mutableListOf(30, 10, 20)

numeros.add(40)
numeros.remove(10)
numeros.sort()

println(numeros) // [20, 30, 40]
```

### 14.3. Conjuntos (Set y MutableSet)

Colecciones que no permiten elementos duplicados.

```kotlin
val numeros = setOf(1, 2, 2, 3)

println(numeros) // [1, 2, 3]
```

Conjunto mutable:

```kotlin
val numeros = mutableSetOf(1, 2, 3)

numeros.add(4)
numeros.add(2) // No añade un duplicado
numeros.remove(1)
```

Operaciones entre conjuntos:

![Unión, intersección y diferencia de conjuntos](assets/conjuntos.svg)

```kotlin
val a = setOf(1, 2, 3)
val b = setOf(3, 4, 5)

val union = a union b
// [1, 2, 3, 4, 5]

val interseccion = a intersect b
// [3]

val diferencia = a subtract b
// [1, 2]
```

### 14.4. Mapas (Map y MutableMap)

Equivalentes a los diccionarios de Python. Almacenan parejas clave-valor con claves únicas.

```kotlin
val productos = mapOf(
    "Pan" to 1.20,
    "Leche" to 0.95,
    "Arroz" to 2.10
)
```

Declaración explícita:

```kotlin
val productos: Map<String, Double> = mapOf(
    "Pan" to 1.20,
    "Leche" to 0.95
)
```

Mapa mutable:

```kotlin
val productos = mutableMapOf<String, Double>()

productos["Pan"] = 1.20
productos["Leche"] = 0.95
productos["Pan"] = 1.30
```

Operaciones principales:

| Operación | Kotlin |
|---|---|
| Obtener valor | `mapa["Pan"]` |
| Obtener con valor alternativo | `mapa.getOrDefault("Pan", 0.0)` |
| Añadir o modificar | `mapa["Pan"] = 1.50` |
| Eliminar | `mapa.remove("Pan")` |
| Obtener claves | `mapa.keys` |
| Obtener valores | `mapa.values` |
| Obtener entradas | `mapa.entries` |
| Comprobar clave | `mapa.containsKey("Pan")` |
| Comprobar valor | `mapa.containsValue(1.50)` |
| Tamaño | `mapa.size` |
| Vaciar | `mapa.clear()` |

Acceso a una clave inexistente:

```kotlin
val precio = productos["Huevos"] // null
```

A diferencia de Python, el acceso mediante corchetes a una clave inexistente no genera una excepción.

```kotlin
val precio = productos["Huevos"] ?: 0.0
```

Recorrido de un mapa:

```kotlin
for ((producto, precio) in productos) {
    println("$producto: $precio €")
}
```

Equivalente a:

```python
for producto, precio in productos.items():
    print(f"{producto}: {precio} €")
```

Ordenación por clave (en la JVM):

```kotlin
for ((producto, precio) in productos.toSortedMap()) {
    println("$producto: $precio")
}
```

Ordenación por valor:

```kotlin
for ((producto, precio) in productos.entries.sortedBy { it.value }) {
    println("$producto: $precio")
}
```

### 14.5. Estructuras bidimensionales

```kotlin
val matriz = Array(3) { IntArray(4) }
```

![Array de 3 filas y 4 columnas, matriz[1][2] = 10](assets/matriz.svg)

```kotlin
val matriz = arrayOf(
    intArrayOf(1, 2, 3),
    intArrayOf(4, 5, 6),
    intArrayOf(7, 8, 9)
)

for (fila in matriz) {
    for (elemento in fila) {
        print("$elemento ")
    }
    println()
}
```

**Listas de listas**

También se pueden representar matrices mediante listas, una estructura familiar en Python:

```kotlin
val matriz = List(3) { MutableList(4) { 0 } }
matriz[1][2] = 10
```

El resultado representa la misma matriz 3 × 4 del esquema anterior. La lista exterior es de solo lectura, pero las filas son mutables. Cada fila se crea de forma independiente.

### 14.6. Conversión y copia de colecciones

![Conversión entre arrays, listas y conjuntos](assets/conversion-colecciones.svg)

```kotlin
val numeros = listOf(1, 2, 2, 3)

val lista = numeros.toMutableList() // [1, 2, 2, 3]
val conjunto = numeros.toSet() // [1, 2, 3]
val array = numeros.toTypedArray() // Array<Int>
val otraLista = array.toList()
```

Al igual que en Python, asignar una colección a otra variable no crea una copia independiente:

```kotlin
val original = mutableListOf(1, 2, 3)
val referencia = original
val copia = original.toMutableList()

referencia.add(4)
println(original)  // [1, 2, 3, 4]
println(copia)     // [1, 2, 3]
```

`toMutableList()` crea una nueva lista con los mismos elementos (copia superficial). Si los elementos fueran objetos mutables, seguirían compartiéndose sus referencias.

## 15. Operaciones funcionales sobre colecciones

Este es uno de los puntos fuertes de Kotlin respecto a la programación tradicional en Java.

```kotlin
val numeros = listOf(1, 2, 3, 4, 5, 6)
```

![Ejemplos de filter, map, sortedDescending, take y sum](assets/operaciones.svg)

### Métodos principales

| Método | Función |
|---|---|
| `filter` | Filtrar elementos. |
| `map` | Transformar elementos. |
| `forEach` | Recorrer elementos. |
| `find` | Encontrar el primer elemento que cumple una condición. |
| `any` | Algún elemento cumple la condición. |
| `all` | Todos cumplen la condición. |
| `none` | Ninguno cumple la condición. |
| `count` | Contar elementos. |
| `sum` | Sumar elementos. |
| `sumOf` | Sumar valores calculados. |
| `average` | Calcular la media. |
| `minOrNull` | Obtener el mínimo. |
| `maxOrNull` | Obtener el máximo. |
| `sortedBy` | Ordenar según un criterio. |
| `distinct` | Eliminar duplicados. |
| `groupBy` | Agrupar elementos. |
| `reduce` | Acumular utilizando el primer elemento como valor inicial. |
| `fold` | Acumular partiendo de un valor inicial explícito. |

**Aplicar lambdas y referencias a funciones en colecciones**

Las operaciones como `filter()` reciben una función que se aplica a cada elemento. En `filter`, el parámetro es un predicado: para una lista de enteros, una función de tipo `(Int) -> Boolean`. Estas tres llamadas son equivalentes:

```kotlin
fun esPar(numero: Int): Boolean {
    return numero % 2 == 0
}

val numeros = listOf(1, 2, 3, 4, 5)

val pares1 = numeros.filter { it % 2 == 0 }
val pares2 = numeros.filter { numero -> numero % 2 == 0 }
val pares3 = numeros.filter(::esPar)

// Las tres listas contienen [2, 4].
```

En una lambda con varios enunciados, su última expresión produce el resultado (sin escribir `return`). Cuando solo tiene un parámetro podemos nombrarlo explícitamente o usar `it`. `filter()` devuelve la lista de elementos para los que el predicado resulta verdadero, sin modificar la colección de origen.

Estas operaciones pueden encadenarse.

```kotlin
val numeros = listOf(1, 2, 3, 4, 5, 6)

val resultado = numeros
    .filter { it % 2 == 0 }
    .map { it * it }
    .sum()

println(resultado) // 56
```

## 16. Gestión de excepciones

```kotlin
try {
    val numero = readln().toInt()
    println(numero)
} catch (e: NumberFormatException) {
    println("Debes introducir un número entero")
} finally {
    println("Fin de la operación")
}
```

Lanzamiento de excepciones:

```kotlin
fun comprobarEdad(edad: Int) {
    if (edad < 0) {
        throw IllegalArgumentException("Edad incorrecta")
    }
}
```

También incorpora funciones específicas para validar condiciones.

```kotlin
require(edad >= 0) { "Edad incorrecta" }

check(stock >= 0) { "Estado de stock incorrecto" }

assert(stock >= 0) { "El stock no puede ser negativo" }
```

| Función | Uso |
|---|---|
| `require()` | Validación de argumentos. |
| `check()` | Validación del estado interno. |
| `assert()` | Comprobación de supuestos internos durante el desarrollo. |

En la JVM, las aserciones pueden estar desactivadas, por lo que no deben utilizarse para validaciones imprescindibles.

A diferencia de Java, Kotlin no obliga a capturar o declarar las excepciones comprobadas (*checked exceptions*).

## 17. Ejemplo completo de programación estructurada

Un pequeño programa de gestión de stock que integra buena parte de los conceptos anteriores, manteniendo la modularización mediante funciones y evitando `while (true)`.

```kotlin
const val STOCK_MINIMO = 3

fun mostrarMenu() {
    println("\n--- GESTIÓN DE STOCK ---")
    println("1. Vender unidades")
    println("2. Reponer unidades")
    println("3. Consultar stock")
    println("0. Salir")
}

fun pedirOpcion(): String {
    print("Selecciona una opción: ")
    return readln().trim()
}

fun pedirCantidad(): Int {
    print("Introduce la cantidad: ")

    val cantidad = readln().toIntOrNull()
        ?: throw IllegalArgumentException(
            "Debes introducir un número entero"
        )

    require(cantidad > 0) {
        "La cantidad debe ser positiva"
    }

    return cantidad
}

fun vender(stock: Int, cantidad: Int): Int {
    require(cantidad > 0) {
        "La cantidad debe ser positiva"
    }

    require(cantidad <= stock) {
        "Stock insuficiente"
    }

    return stock - cantidad
}

fun reponer(stock: Int, cantidad: Int): Int {
    require(cantidad > 0) {
        "La cantidad debe ser positiva"
    }

    return stock + cantidad
}

fun consultarStock(stock: Int) {
    println("Stock actual: $stock unidades")

    if (stock < STOCK_MINIMO) {
        println("Aviso: stock bajo")
    }
}

fun main() {
    var stock = 10
    var opcion: String

    do {
        mostrarMenu()
        opcion = pedirOpcion()

        try {
            when (opcion) {
                "1" -> stock = vender(stock, pedirCantidad())
                "2" -> stock = reponer(stock, pedirCantidad())
                "3" -> consultarStock(stock)
                "0" -> println("Hasta pronto")
                else -> println("Opción incorrecta")
            }
        } catch (e: IllegalArgumentException) {
            println("Error: ${e.message}")
        }

    } while (opcion != "0")
}
```

## 18. Resumen de equivalencias entre Python y Kotlin

| Concepto | Python | Kotlin |
|---|---|---|
| Tipado | Dinámico | Estático |
| Variable | `x = 10` | `var x = 10` |
| Variable no reasignable | Sin equivalente directo | `val x = 10` |
| Constante | Por convención | `const val` |
| Entero | `int` | `Int`, `Long`... |
| Decimal | `float` | `Float`, `Double` |
| Cadena | `str` | `String` |
| Booleano | `bool` | `Boolean` |
| Nulo | `None` | `null` |
| Función | `def` | `fun` |
| Retorno sin valor significativo | `None` | `Unit` |
| Condicional múltiple | `elif` | `else if` |
| Selección múltiple | `match` | `when` |
| Bucle | `for`, `while` | `for`, `while`, `do-while` |
| Lista | `list` | `MutableList` |
| Tupla | `tuple` | `Pair`, `Triple` (limitados) |
| Conjunto | `set` | `MutableSet` |
| Diccionario | `dict` | `MutableMap` |
| Longitud | `len()` | `.size`, `.length` |
| Interpolación | `f"{variable}"` | `"$variable"` |
| Excepciones | `try-except` | `try-catch` |
| Lanzar excepción | `raise` | `throw` |
| Documentación | Docstring | KDoc |
| Función anónima | `lambda` | `{ ... }` |
| Índices y valores | `enumerate()` | `withIndex()` |

---

**Referencias oficiales para ampliar o contrastar los ejemplos:**

- [Documentación de Kotlin](https://kotlinlang.org/docs/home.html) y [Kotlin Playground](https://play.kotlinlang.org/).
- [Convenciones de código](https://kotlinlang.org/docs/coding-conventions.html), [cadenas](https://kotlinlang.org/docs/strings.html), [números y conversiones](https://kotlinlang.org/docs/numbers.html) y [propiedades y constantes](https://kotlinlang.org/docs/properties.html).
- [Null Safety](https://kotlinlang.org/docs/null-safety.html), [entrada estándar](https://kotlinlang.org/docs/read-standard-input.html), [control de flujo](https://kotlinlang.org/docs/control-flow.html), [rangos](https://kotlinlang.org/docs/ranges.html) y [saltos y etiquetas](https://kotlinlang.org/docs/returns.html).
- [Desestructuración](https://kotlinlang.org/docs/destructuring-declarations.html), [IndexedValue](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-indexed-value/), [funciones](https://kotlinlang.org/docs/functions.html), [colecciones](https://kotlinlang.org/docs/collections-overview.html), [excepciones](https://kotlinlang.org/docs/exceptions.html).

- [Paquetes e importaciones](https://kotlinlang.org/docs/packages.html), [construcción de colecciones](https://kotlinlang.org/docs/constructing-collections.html), [funciones de orden superior](https://kotlinlang.org/docs/lambdas.html).

## 19. Y ahora…

<div class="elias-card"><img class="elias-img" src="assets/elias-kotlin.webp" alt="ElIAs, el tutor de programación, señala un portátil con el logotipo de Kotlin." loading="lazy">
<div class="speech"><div class="shout">¡Ya sabes programar!</div><p>No necesitas aprender a programar de nuevo, sino adaptarte a cada lenguaje de programación.</p>
<p><strong>¡Y OLVÍDATE DE PYTHON MIENTRAS PROGRAMAS EN KOTLIN!</strong></p><p><em>Tranquilo… Python no se va a poner celoso.</em> 😉</p><p class="sign">ElIAs · Tutor IA de Programación</p></div></div>

## 20. Reto para aprender Kotlin básico

<p class="intro-reto">El objetivo de este reto, <strong>voluntario pero muy recomendable</strong>, es poner en práctica los conocimientos de Kotlin antes de comenzar con la programación orientada a objetos (POO).</p>

<p>Desarrolla un pequeño videojuego de consola durante las vacaciones de Navidad utilizando programación estructurada y funciones, sin crear clases propias. Empieza por una versión sencilla y funcional, y amplíala solo cuando funcione correctamente.</p>

<aside class="reto-aviso" aria-label="Importante: desactivar Inline Code Completion">
<p class="reto-aviso-title">¡Importante! Desactiva Inline Code Completion</p>
<p>Antes de empezar el reto, desactiva las sugerencias automáticas de líneas completas de código en IntelliJ IDEA:</p>
<ol><li>Abre <strong>Settings</strong> (<kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>S</kbd> en Windows/Linux).</li>
<li>Ve a <strong>Editor → General → Code Completion → Inline</strong>.</li>
<li>Desmarca <strong>Enable inline completion using language models</strong> y aplica los cambios.</li></ol>
<p>En otras versiones del IDE, busca <strong>Inline Completion</strong> o <strong>Inline Code Completion</strong> en Settings y desactiva las sugerencias en línea (locales y de IA en la nube, si aparecen por separado).</p>
<p><strong>¿Por qué te lo pido?</strong> El objetivo del reto es que practiques la sintaxis de Kotlin, pienses cómo resolver cada problema, escribas tú el código, cometas errores y aprendas a corregirlos. Si el IDE te propone automáticamente la solución, es fácil aceptarla sin comprenderla.</p>
<p>No tienes que renunciar a la IA: puedes conversar y hacer todas las preguntas que necesites a tu tutor de Kotlin. Pídele explicaciones, pistas y ejemplos para resolver las dudas, no que escriba automáticamente el programa por ti. Puedes seguir utilizando las sugerencias habituales del IDE (nombres de funciones, propiedades y tipos), sus avisos y el depurador.</p>
<p class="reto-aviso-source"><a href="https://www.jetbrains.com/help/idea/full-line-code-completion.html">Configuración oficial de IntelliJ IDEA</a> · <a href="https://www.jetbrains.com/help/ai-assistant/code-completion.html">Configuración de AI Assistant</a></p>
</aside>

### 20.1. Elige tu reto

<table class="game-table"><thead><tr><th>Juego</th><th>Dificultad</th><th>Descripción</th></tr></thead><tbody><tr><td>La carta más alta</td><td><span class="diff easy">Muy baja</span></td><td>Obtén una carta aleatoria y compárala con la del ordenador.</td></tr><tr><td>Piedra, papel o tijeras</td><td><span class="diff easy">Muy baja</span></td><td>Juega rondas contra el ordenador y determina quién gana.</td></tr><tr><td>Adivina el número</td><td><span class="diff easy">Muy baja</span></td><td>Encuentra un número secreto con pistas y un número de intentos.</td></tr><tr><td>Dados: el primero en llegar a 50</td><td><span class="diff easy">Baja</span></td><td>Acumula puntos lanzando dados y compite contra otro jugador o el ordenador.</td></tr><tr><td>El ahorcado</td><td><span class="diff easy">Baja-media</span></td><td>Descubre una palabra letra a letra antes de agotar los intentos.</td></tr><tr><td>Tres en raya</td><td><span class="diff medium">Media</span></td><td>Realiza movimientos en un tablero y comprueba si hay tres fichas en línea.</td></tr><tr><td>Mastermind</td><td><span class="diff medium">Media</span></td><td>Deduce una combinación secreta mediante pistas.</td></tr><tr><td>Blackjack (21)</td><td><span class="diff medium">Media</span></td><td>Acércate a 21 puntos sin pasarte, con reglas simplificadas.</td></tr><tr><td>Busca el tesoro</td><td><span class="diff medium">Media</span></td><td>Explora un tablero, recibe pistas y localiza un tesoro oculto.</td></tr><tr><td>Conecta 4</td><td><span class="diff medium">Media-alta</span></td><td>Coloca fichas en columnas y comprueba cuatro en línea.</td></tr><tr><td>Buscaminas</td><td><span class="diff high">Alta</span></td><td>Descubre casillas de un tablero evitando las minas.</td></tr></tbody></table>

<p>También puedes proponer otro juego. Elige uno que te motive y que puedas desarrollar con los conocimientos que tienes.</p>

### 20.2. Organiza el desarrollo

<ul><li>Define las reglas y las funcionalidades imprescindibles de tu primera versión.</li><li>Divide el problema en funciones pequeñas y elige las estructuras de datos adecuadas.</li><li>Implementa una función cada vez, valida las entradas y comprueba su funcionamiento antes de integrarla.</li><li>Consulta esta guía y la documentación de Kotlin; utiliza el IDE para probar y depurar tu código.</li></ul>

### 20.3. Mi tutor de programación en Kotlin

<p>Intenta resolver el reto por ti mismo. Cuando necesites ayuda, utiliza el siguiente prompt para convertir a la IA en tu tutor de Kotlin. Te orientará según tus necesidades, con pistas, explicaciones y ejemplos, sin darte directamente la solución.</p>

<p>Conversa con tu tutor con total libertad. <strong>Cuéntale la idea que tienes o cómo resolverías el problema, aunque todavía no sepas hacerlo en Kotlin.</strong> Pídele que te ayude a traducir tu razonamiento a las estructuras del lenguaje, que te explique los conceptos con el nivel de detalle que necesites y que te oriente para que seas tú quien escriba el código.</p>

<p>Por ejemplo, puedes preguntarle:</p>

<ul><li>«¿Por qué Kotlin no me permite modificar esta variable?»</li><li>«¿Qué significa este error del compilador?»</li><li>«¿Cómo puedo recorrer una lista? Ponme un ejemplo distinto al de mi juego».</li><li>«¿Puedes darme una pista para implementar esta función sin mostrarme la solución?»</li><li>«Tengo pensado guardar las letras que ya he utilizado y comprobar si alguna se repite, pero no sé hacerlo en Kotlin. ¿Qué estructura me recomiendas y por qué?»</li><li>«No entiendo cómo funciona esa instrucción. ¿Puedes explicármela paso a paso con un ejemplo sencillo?»</li></ul>

<div class="level-boxes">
<div class="level-box"><strong>1. Orientación</strong><p>Preguntas, pistas breves y recordatorios de sintaxis.</p></div>
<div class="level-box"><strong>2. Diseño guiado</strong><p>Reglas, estructuras de datos y organización en funciones.</p></div>
<div class="level-box"><strong>3. Paso a paso</strong><p>Explicaciones detalladas y ejemplos análogos para que programes tú.</p></div>
</div>

<div class="prompt-card"><div><h3>Prompt · Mi tutor de programación en Kotlin</h3><p>Ábrelo, cópialo y pégalo en una conversación nueva con tu IA. Elige el juego y tu nivel de ayuda.</p></div><a class="btn" href="prompt-tutor-kotlin.html">Abrir prompt</a></div>

<p>Solo si sigues atascado tras varios intentos, pídele la solución explicada de una función concreta. Debes poder comprenderla, probarla e integrarla en tu programa.</p>

<blockquote><p><strong>Es preferible terminar un juego sencillo que comprendas completamente a desarrollar uno complejo cuyo código no sepas explicar.</strong></p></blockquote>
