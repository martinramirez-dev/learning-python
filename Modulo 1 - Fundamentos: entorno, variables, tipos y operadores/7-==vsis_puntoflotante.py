### Punto 7 - Precisión y precisión de punto flotante ###

# 1 - == vs is
    # • == compara valores: ¿valen lo mismo?
    # • is compara identidad: ¿son exactamente el mismo objeto en la memoria?
print("##### is VS == #####")
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)
print(a is b)
print(a is c)

valor = None
print(valor is None)
print(valor is not None)

# 2 - precision del punto flotante
print("\n##### Punto Flotante #####")
print(0.1 + 0.2)          # 0.30000000000000004
print(0.1 + 0.2 == 0.3)   # False
print(1.1 + 2.2)          # 3.3000000000000003

# math.isclose(): compara con una tolerancia pequeña. Es la forma correcta de comparar floats.
import math
print(math.isclose(0.1 + 0.2, 0.3))

# round(): redondeás a los decimales que te importan antes de comparar.
print(round(0.1 + 0.2, 2) == 0.3)

# Decimal(): aritmética decimal exacta, la que se usa para dinero.
from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))