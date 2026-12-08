# Punto 5 - Operadores (aritméticos, comparación, lógicos)

# precedencia
print(2 + 3 * 4) # 14
print((2 + 3) * 4) # 20
print(-2 ** 2) # -4 primero ** luego el signo
print((-2) ** 2) # 4

# asignación compuesta
x = 10
x += 5 # 15
x -= 3 # 12
x *= 2 # 24
# Existen también /=, //=, %= y **=.

### 2 - OPERADORES DE COMPARACION ###
print(5 == 5.0) # True
print(5 == "5") # False
print("a" < "b", "Z" < "a") # True True
# print(5 < "5") => TypeError

# comparaciones encadenadas
y = 7
print(1 < y < 10)

### 3 - OPERADORES LOGICOS (and, or, not) ###
edad = 20
print(edad >= 18 and edad < 65) # True
print(edad < 18 or edad > 65) # False
print(not edad >= 18) # False