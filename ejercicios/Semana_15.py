# Semana 15 - Básico – Costo de energía con parámetros
#Objetivo: Practicar paso de parámetros y retorno.
#Enunciado: Implementa una función que reciba kWh, tarifa base y cargo fijo, y devuelva el costo total.
def costo_energia(kwh, tarifa_base, cargo_fijo):
    return kwh * tarifa_base + cargo_fijo

print(costo_energia(120, 150, 2500))

# Semana 15 - Intermedio – Local vs global
#Objetivo: Distinguir variables locales y globales.
#Enunciado: Crea una función que calcule un costo usando una variable local con el mismo nombre que una global y compara los resultados.
tarifa_base = 150  # global
def calcula_costo(kwh, cargo_fijo):
    tarifa_base = 160  # local: no afecta la global
    return kwh * tarifa_base + cargo_fijo

print("Global:", tarifa_base, "| Costo:", calcula_costo(100, 2500))

# Semana 15 - Avanzado – Validador de RUT como función reusable
# Objetivo: Usar parámetros, retorno y lógica modular.
# Enunciado: Implementa una función que reciba un RUT con formato y valide el dígito verificador.
def valida_rut(rut: str) -> bool:
    limpio = rut.replace(".", "").replace("-", "").lower()
    cuerpo, dv = limpio[:-1], limpio[-1]
    if not cuerpo.isdigit(): return False
    suma, mult = 0, 2
    for d in reversed(cuerpo):
        suma += int(d) * mult
        mult = 2 if mult == 7 else mult + 1
    resto = 11 - (suma % 11)
    dv_calc = "0" if resto == 11 else "k" if resto == 10 else str(resto)
    return dv_calc == dv

print(valida_rut("12.345.678-5"))

