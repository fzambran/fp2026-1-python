# Semana 14 - Básico – Funciones de conversión (UF/US$ a CLP)
#Objetivo: Definir y reutilizar funciones puras.
def uf_a_clp(valor_uf, monto_uf): return valor_uf * monto_uf
def usd_a_clp(valor_usd, monto_usd): return valor_usd * monto_usd

print(uf_a_clp(37000, 1.5))
print(usd_a_clp(900, 200))

# Semana 14 - Intermedio – IMC con separación de responsabilidades
#Objetivo: Módulos pequeños y testeables.
def imc(peso, altura): return peso/(altura**2)
def categoria_imc(v):
    if v < 18.5: return "Bajo peso"
    if v < 25:   return "Normal"
    if v < 30:   return "Sobrepeso"
    return "Obesidad"

valor = imc(68, 1.70)
print(valor, categoria_imc(valor))

# Semana 14 - Avanzado – Canalización de funciones (pipeline)
#Objetivo: Componer funciones reutilizables.
#Enunciado: Dada una lista de gastos, crea funciones filtra_mayores(th), ajusta_inflacion(p), promedio(lista) y compón el pipeline.
def filtra_mayores(valores, th): return [v for v in valores if v > th]
def ajusta_inflacion(valores, p): return [round(v*(1+p)) for v in valores]
def promedio(valores): return sum(valores)/len(valores) if valores else 0

g = [2800, 3100, 2900, 3200, 2500, 4000]
res = promedio(ajusta_inflacion(filtra_mayores(g, 3000), 0.05))
print("Promedio ajustado:", round(res,1))

# Semana 15 - Básico – Costo de energía con parámetros
def costo_energia(kwh, tarifa_base, cargo_fijo):
    return kwh * tarifa_base + cargo_fijo

print(costo_energia(120, 150, 2500))