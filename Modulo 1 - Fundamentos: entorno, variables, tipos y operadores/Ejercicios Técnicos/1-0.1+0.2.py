import math
### EJERCICIO TECNICO 1 ###
# 0.1 + 0.2 != 0.3 #
print("##### Ejercicio Técnico 1 #####")
ejemplo = 0.1 + 0.2 != 0.3
print(f"Resultado del ejemplo: {ejemplo}\n")

muestra_1 = 0.1
muestra_2 = 0.1 * 3
print("Algunos resultados de muestra:")
print(f"Valor exacto de 0.1: {muestra_1:.20f}")
print(f"0.1 * 3: {muestra_2}")
print(f"0.1 sumado diez veces == 1.0?: {0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 == 1.0}")
# Esto pasa porque decimales como 0.1 no tienen representación finita en binario.
# Es una limitación del estándar IEEE 754 que usa el hardware.

print("\nCon método isclose() | 0.1 + 0.2 == 0.3:")
print(math.isclose(0.1 + 0.2, 0.3))

print("\nMi propia versión de isclose():")
a = 0.1 + 0.2
b = 0.3
rel_tol = 1e-9
abs_tol = 0.0

tolerancia = max(rel_tol * max(abs(a), abs(b)), abs_tol)
print(abs(a - b) <= tolerancia)

# algunos casos de prueba:
# a            b            abs_tol
# 0.1 + 0.2    0.3          0.0
# 1_000_000.1  1_000_000.1  0.0
# 1.0          2.0          0.0

print("\nSolucion para math.isclose(1e-10, 0.0) añadir tolerancia absoluta de 1e-9:")
print(math.isclose(1e-10, 0.0, abs_tol=1e-9))

# Y para dinero usaría Decimal, que es la forma correcta 
# Guardar el dinero como texto ("19.99") o int para centavos.