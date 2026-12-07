Módulo 1, punto 1: qué es Python, instalación, REPL y scripts

1. Qué es Python

Python es un lenguaje de programación de propósito general: se usa para web, automatización, datos, IA, scripts, ciberseguridad y más. Lo creó Guido van Rossum en 1991. Tres características clave:

• Sintaxis legible: se parece bastante a leer inglés, y por eso se aprende más rápido que otros lenguajes.
• Interpretado: no se convierte antes en un ejecutable. Un programa llamado intérprete lee tu código y lo ejecuta línea por línea. Es más lento que lenguajes como C, pero para la gran mayoría de los trabajos alcanza de sobra.
• Tipado dinámico: no tenés que avisarle qué tipo de dato guarda cada variable. Lo vas a ver en el punto de variables.

2. En PC con Windows: bajalo de python.org y, en el instalador, marcá "Add python.exe to PATH". Si no, la terminal no va a encontrar el comando python.

En Linux: ya viene instalado, y el comando suele ser python3.

3. El REPL

REPL significa Read-Eval-Print Loop: lee lo que escribís, lo evalúa, imprime el resultado y vuelve a esperar. Es una calculadora interactiva para probar ideas rápido. Se abre escribiendo python y Enter:

>>> 2 + 3
5
>>> print("Hola, mundo")
Hola, mundo
>>> exit()
• >>> es el prompt: Python te avisa que está esperando que escribas. No lo tipeás vos.
• print(...) es una función que muestra algo en pantalla. Lo que va entre comillas " " es un texto (lo que Python llama string).
• exit() cierra el REPL (también sirve Ctrl+D).
• Si una instrucción queda incompleta, aparece ... como prompt de continuación.

Todo lo que escribís en el REPL se pierde al cerrarlo. Sirve para probar, no para guardar trabajo.

4. Ejecutar un script .py

Un script es un archivo de texto con extensión .py que contiene instrucciones. A diferencia del REPL, queda guardado y se puede ejecutar cuantas veces quieras.

mkdir python-practicas
cd python-practicas
echo 'print("Hola, mundo")' > hola.py
ls
python hola.py
• mkdir crea una carpeta; cd entra en ella.
• echo imprime un texto. Usé comillas simples afuera para poder usar las dobles adentro.
• > redirige la salida de un comando: en vez de mostrarla en pantalla, la escribe en el archivo que le indiques (lo crea, o lo pisa si ya existía). Acá mete el texto dentro de hola.py.
• ls lista los archivos de la carpeta, para confirmar que hola.py existe.
• python hola.py le dice al intérprete que lea el archivo completo y lo ejecute de arriba hacia abajo. Debería imprimir Hola, mundo.