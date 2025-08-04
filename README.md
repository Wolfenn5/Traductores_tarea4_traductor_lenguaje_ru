# Tarea-examen: Traductor en antlr4 para el lenguaje Ru

Este proyecto implementa un traductor/intérprete del lenguaje **Ru**, utilizando **ANTLR4** para generar el analizador léxico y sintáctico, un **Visitor en Python** para ejecutar instrucciones utilizando una interfaz grafica con **tkinter**. Soporta estructuras básicas como asignacion de variables, condicionales (`if`, `else`), bucles (`while`, `for`), impresión y funciones con parámetros y retorno.




## Ejecucion del programa
Se puede iniciar el programa que traduce el lenguaje **Ru** mediante el uso de una terminal utilizando el siguiente comando:


    python main.py 


Donde se abre una interfaz grafica para utilizar y ejecutar codigo de forma interactiva, guardar la salida del programa y cargar desde un archivo on extension **.ru** por uno de los archivos adjuntos que tienen los siguientes nombres:

- prueba_for.ru
- prueba_funcion.ru
- prueba_hola_mundo.ru
- prueba_if_else.ru
- prueba_if_true.ru
- prueba_while.ru

Con el fin de realizar las pruebas correspondientes al lenguaje y su traduccion.


## Requerimientos Adicionales
Utilizando el IDE IntelliJ (aunque no absolutamente necesario). Primero se descarga antlr mediante una terminal utilizando el comando 

    brew install antlr

Una vez descargado, tambien es necesario un archivo con extension **.jar** que se puede descargar o en el siguiente enlace:
[Descargar ANTLR](https://www.antlr.org/download.html). El cual contiene las bibliotecas necesarias para generar los archivos del lexer y el parser e indicarlo en intelliJ en ***File -> Project Structure -> Modules -> Dependencies -> JARs or directories***

En este caso se utilizo python en lugar de java y fue necesario instalar el target de python utilizando el siguiente comando en una terminal:

    pip install antlr4-python3-runtime


Para generar el parser y el lexer junto a sus archivos correspondientes de ANTLR se utilizo el siguiente comando

    antlr -Dlanguage=Python3 -visitor MiniLang.g4





## ⚙️ Componentes Principales

### 1. **Analizador Léxico**
Este es generado automáticamente por ANTLR a partir de la gramatica que se encuentra en  `Ru.g4`.

Se encarga de identificar los **tokens**  entre los que se incluyen:

- Identificadores (`ID`)
- Números (`INT`, `FLOAT`)
- Strings (`STRING`)
- Palabras reservadas (`if`, `while`, `funcion`, etc.)
- Operadores (`+`, `-`, `==`, `&&`, etc.)
- Símbolos (`;`, `{`, `}`, etc.)



### 2. **Analizador Sintáctico (`RuParser.py`)**
Este es generado automáticamente por ANTLR y reconoce las **estrutcuras gramaticales** del lenguaje como las expresiones, asignaciones, ciclos, bloques, estructuras de control, etc.




### 3. **Visitor (`MyVisitor.py`)**
Este es extendido del visitor que generó ANTLR (`RuVisitor.py`) e **implementa la lógica de ejecución** del programa. Es decir, es lo que le da vida al lenguaje ya que es en donde se decide que es lo que hace.

Contiene métodos como `visitAsignacion`, `visitSentencia_if`, `visitSentencia_for`, etc. Que como se sugiere es en donde se indica que es lo que hace al *visitar* una asignacion, sentencia etc.

- Soporta:
  - Variables locales/globales
  - Evaluación de expresiones aritméticas/lógicas
  - Condicionales y ciclos
  - Declaración y llamada de funciones
  - Retorno de valores (`return`)
  - Impresión de resultados



## 🧱 Clases e Instancias Utilizadas
### 📌 Generadas por ANTLR:
- `RuLexer.py`: Analizador léxico
- `RuParser.py`: Analizador sintáctico
- `RuVisitor.py`: Clase base para (`MyVisitor.py`)



### 📌 `MyVisitor.py`
Clase principal del intérprete que extiende de `RuVisitor.py`.

#### Atributos:
- `memory`: Diccionario para variables globales.
- `functions`: Diccionario con funciones definidas (`params`, `block`).
- `call_stack`: Lista de diccionarios para soportar variables locales por llamada.

#### Métodos clave:
- `visitPrograma`: Ejecuta el programa completo.
- `visitAsignacion`, `visitImprimir`: Soporte básico de expresiones para asignacion de variables e impresion.
- `visitSentencia_if`, `visitSentencia_while`, `visitSentencia_for`: Control de flujo para bloques if, while y for.
- `visitFuncion`, `visitLlamada_funcion`, `visitReturn_stmt`: Soporte para las funciones y retorno.
- `RedirectText`: Redirección de stdout/stderr a la interfaz grafica Tkinter.
- 📌 `ReturnValue`: Es una clase de excepción que se utiliza para detener la ejecución dentro de una función y *retornar* un valor.

## 🔁 Flujo Principal (`main.py`)

```Python
from antlr4 import *
from RuLexer import RuLexer
from RuParser import RuParser
from MyVisitor import MyVisitor

# Leer archivo de entrada
input_stream = FileStream("ejemplos/prueba.ru", encoding='utf-8')

# Fase léxica
lexer = RuLexer(input_stream)
token_stream = CommonTokenStream(lexer)

# Fase sintáctica
parser = RuParser(token_stream)
tree = parser.programa()

# Ejecutar Visitor
visitor = MyVisitor()
visitor.visit(tree)


## Generar los archivos:
java -jar ~/antlr/antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor Ru.g4
```



### 🔁 Flujo principal En Ejecucion

1. **Inicialización**:
Primero se crea una ventana utilizando Tkinter con áreas de texto y botones, ademas se configura la redirección de salida estándar hacia la interfaz tkinter.

2. **Ejecución de código**:
Cuando el usuario hace clic en "Ejecutar";
Se obtiene el texto del área de código para luego crear un `InputStream` con el código. Se instancia el lexer (`RuLexer.py`) y genera tokens. Luego crea el parser (`RuParser.py`) con el flujo de tokens del lexer. Despues genera el árbol de sintaxis (`parser.programa()`). Y al final ejecuta el visitor (`visitor.visit(tree)`) para visitar el arbol generado anteriormente.

3. **Ciclo de eventos**:
`root.mainloop()` mantiene la interfaz activa hasta que el usuario la cierre y decida terminar la ejecucion.