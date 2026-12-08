### MODULO 1 - EJERCICIO 3 ###
### intercambiar dos variables sin usar una tercera ###
a = 3
b = 7
print("##### Ejercicio 3 #####\n")
print(f"Valores: (A: {a}) - (B: {b})")

# intercambiar valores
a, b = b, a
print(f"Valores Actualizados: (A: {a}) - (B: {b})")

# con texto e intercambio
a, b = "hola", "chau"
a, b = b, a
print(f"Valores con Texto: (A: {a}) - (B: {b})")