### Punto 6 - Conversion de tipos y Truthiness ###

# 1 - Conversion de tipos (casting)
# int() - convierte a entero
print("##### int() #####")
print(int("42"))
print(int(3.9))
print(int(-3.9))
print(int(True))
int(float("3.5")) # sin conversion da error

# float() - convierte a decimal
print("\n##### float() #####")
print(float("3.14"))
print(float(5))
print(float("1e3"))
# float("3,14") da ValueError: el decimal siempre es con punto.

# str() - convierte cualquier cosa a texto
print("\n##### str() #####")
print(str("42"))
print(str("3.14"))
print(str("True"))
print(str("None"))

# round() - redondea
print("\n##### round() #####")
print(round(3.4))
print(round(3.14159, 2))
print(round(2.5))
print(round(3.5))

# 2 - Truthiness (que es verdadero y que es falso)
# Valores falsy: • False • None • 0 y 0.0 • "" (texto vacío) • Colecciones vacías (listas, diccionarios, etc.,)
# Valores truthly: 
    # • or devuelve el primer valor truthy (o el último si no hay ninguno).
    # • and devuelve el primer valor falsy (o el último si todos son truthy).
    # • not sí siempre devuelve True o False.
print("" or "Anónimo")      # Anónimo
print("Martin" or "Anónimo") # Martin
print(0 and 5)              # 0
print(3 and 5)              # 5
print(not 0, not "hola")    # True False

nombre = ""
if nombre:
    print("Hola", nombre)
else:
    print("Falta el nombre")