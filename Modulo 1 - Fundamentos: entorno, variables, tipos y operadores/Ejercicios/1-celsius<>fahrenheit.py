### MODULO 1 - EJERCICIO 1 ###
### Pasar Celsius a Fahrenheit y viceversa ###

celsius = 25
fahrenheit = 98.6

pasar_a_fh = celsius * 9/5 + 32
pasar_a_cs = (fahrenheit - 32) * 5/9

print("===== Ejercicio 1 =====\n")
print(f"{celsius:.1f}°C = {pasar_a_fh:.1f}°F")
print(f"{fahrenheit:.1f}°F = {pasar_a_cs:.1f}°C")