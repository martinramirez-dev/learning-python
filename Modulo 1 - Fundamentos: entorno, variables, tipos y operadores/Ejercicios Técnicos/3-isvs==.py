### EJERCICIO TECNICO 3 ###
# 1. Explique la diferencia entre == e is con una analogía propia (en comentarios).
# 2. Muestre ==, is e id() para estos casos, y explique qué pasa en cada uno:
   # ◦ Dos listas con el mismo contenido.
   # ◦ Enteros chicos.
   # ◦ Enteros grandes.
   # ◦ Strings.
   # ◦ None.
# 3. Demuestre un caso donde is da un resultado engañoso (que te haga creer que compara valores y no lo hace).
# 4. Explique por qué para None se usa is y no ==.

print("### Ejercicio Técnico 3 ###")
# RESPUESTAS #
# 1) == compara dos valores, pueden ser valores iguales de diferentes listas/variables/diccionarios etc...
# y el resultado va a ser true, en cambio is pregunta si los dos nombres apuntan al mismo objeto, con el ejemplo anterior daría false, porque son dos objetos distintos aunque tengan el mismo valor
# este no se usa para comparar valores, sino para verificar si un resultado es None o no.

print("\n// Punto 1: is VS == //")
# algunos ejemplos
a = [1, 3, 5, 7, 9]
b = [1, 3, 5, 7, 9]
c = a
print(f"a == b? {a == b}")
print(f"a is b? {a is b}")
print(f"c = a, a is c? {a is c}")

# // Punto 2 //
print("\n// Punto 2: varios casos //")
l1, l2 = [1], [1]
p1, p2 = int("256"), int("256")
g1, g2 = int("257"), int("257")
base = "hola"
str1 = base + " mundo"
str2 = "hola mundo"
nada = None

print("lista:",l1 is l2, l1 == l2, id(l1) == id(l2))
print("enteros pequeños:",p1 is p2, p1 == p2)
print("enteros grandes", g1 is g2, g1 == g2)
print("strings:", str1 is str2, str1 == str2)

# // Punto 3 //
print("\n// Punto 3: is() engañoso //")
print(p1 is p2, p1 == p2)
print(g1 is g2, g1 == g2)
# elegí el ejemplo de 256 vs 257, en 256 podemos ver cómo is da true, esto se debe a que CPython guarda ya creados los enteros de -5 a 256 y los reutiliza
# luego en 257 da false, es por eso que is no es para comparar y es engañoso

# // Punto 4 //
print("\n// Punto 4: como usar None correctamente //")
valor = None
print(valor is None, valor == None)
# los dos dan True (is y también ==), esto se debe a que el valor de la variable es None, por eso comparando con == da True
# la manera correcta es con is, este se usa para verificar si al buscar un elemento, este existe o no para continuar con el código sin romper el programa 
# acá un código de muestra:

# material = input("\nIngresa Material: ").strip().lower()
#    if material == "fin":
#        print("Finalizando el Programa...")
#        break

#    precio = materiales.get(material)
#    if precio is None:
#        print("No se encontró el material, intente nuevamente\n")
#        continue

# esto es solo una sección de codigo de un ejercicio que realice anteriormente
# ingresa el material, lo busca con .get y si no existe, devuelve un mensaje y vuelve a preguntar
# este es justamente el proposito de is en None, permite hacer un código limpio y organizado para que este no se rompa en ejecución
# existe un único objeto None en todo el programa, por eso se pregunta por identidad con is None

# cuando usar is VS ==?
# == para comparar valores, por ejemplo para un if es muy útil
# if entrada == "salir" => break
# a == b => True/False

# is para preguntar si son el mismo objeto en memoria, se usa con None o True/False si hace falta
# if valor is None => no se encontró el valor, continue