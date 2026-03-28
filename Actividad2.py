from functools import reduce
# Datos originales (no se modifican en ningún momento)
temperaturas_celsius = [15, 28, 3, 42, 19, 37, 8]
# --- 1. map: transformar cada valor de Celsius a Fahrenheit ---
# Función pura: mismo input -> mismo output, sin efectos de lado
a_fahrenheit = lambda c: (c * 9/5) + 32
temperaturas_f = list(map(a_fahrenheit, temperaturas_celsius))
# --- 2. filter: conservar solo las temperaturas "altas" (> 80 F) ---
# La condición es una función predicado que retorna True o False
son_altas = lambda f: f > 80
altas = list(filter(son_altas, temperaturas_f))
# --- 3. reduce: acumular la suma de las temperaturas altas ---
# Combina todos los valores en uno solo usando una función binaria
total = reduce(lambda acc, x: acc + x, altas)
print("Celsius originales :", temperaturas_celsius)
print("Fahrenheit (map) :", [round(t, 1) for t in temperaturas_f])
print("Altas > 80 F (filter):", [round(t, 1) for t in altas])
print("Suma total (reduce) :", round(total, 1))
