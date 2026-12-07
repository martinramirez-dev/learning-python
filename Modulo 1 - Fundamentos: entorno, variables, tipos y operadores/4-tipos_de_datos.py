# Punto 4 - Tipos (int, float, str, bool y None)

# int
edad = 26
deuda =-250
grande = 2 ** 100
millón= 1_000_000

# float
precio = 19.99
pi = 3.14159
cientifico = 1.5e3

# bool: verdadero o falso
es_mayor = True
tiene_deuda = False
print(5 > 3)

print(True + True) # 2
print(isinstance(True, int)) # True

# str: texto
nombre = "Martin"
saludo = 'hola'
vacio = ""
largo = """Texto
de varias líneas"""

print("Hola" + "!")
print("ja" * 3)
print(len("Hola"))

# None: la ausencia de valor
resultado = None
print(resultado)
print(type(resultado))