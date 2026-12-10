### EJERCICIO TECNICO 2 ###
# Sin ejecutar, predecí la salida de print(7 // -2, 7 % -2, -7 // 2, round(2.5), round(3.5)) y justificá cada resultado. #

# 1) -4 | el // redondea para abajo (-3.5 queda en -4)
# 2) -1 | el resto de la división (negativa por el signo de la derecha, regla simple)
# 3) -4 | lo mismo que en el punto 1 (//)
# 4) 2 | cuando hay un .5, round redondea al par más cercano, aún si es para abajo
# 5) 4 | round redondea al par más cercano cuando hay un .5, en este caso hacia arriba

### ACA EL CODIGO ###
print("### Ejercicio Técnico 2 ###")
print("1)", 7 // -2)
print("2)",7 % -2)
print("3)",-7 // 2)
print("4)",round(3.5))
print("5)",round(2.5))

# Pregunta extra: ¿int(7 / -2) da lo mismo que 7 // -2? Calculá 7 / -2 y fijate qué hace int() con los decimales

# int deja el numero entero sin decimales, sin redondear, este caso serían -3.5 enteros: -3
print("\n== Pregunta Extra ==")
print(int(7 // -2))