### MODULO 1 - EJERCICIO 2 ###
### segundos a horas, minutos y segundos ###
total_segundos = 3675

# convierte a hh:mm:ss
horas = total_segundos // 3600
resto = total_segundos % 3600
minutos = resto // 60
segundos = resto % 60

# mostrar el resultado final
print("===== Ejercicio 2 =====\n")
print(f"Resultado 1: {horas:02d}:{minutos:02d}:{segundos:02d}")
print(f"Resultado 2: {horas} h {minutos} m {segundos} s")