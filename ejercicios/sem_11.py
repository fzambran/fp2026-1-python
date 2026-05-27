# Semana 11 - Básico – Acumulador de ahorro
#Objetivo: while + acumulador.
#Enunciado: Simula ahorro de $20.000/mes con interés 0,2% hasta meta.
meta, saldo, mes = 500000, 0, 0
while saldo < meta:
    mes += 1
    saldo += 20000
    saldo *= 1.002
print(f"Meses: {mes}, Saldo: ${saldo:,.0f}")

# Semana 11 - Intermedio – Conteo de palabra en comunicado
#Objetivo: Recorrer texto con for.
#Enunciado: Cuenta “sustentabilidad” (insensible a mayúsculas).
texto = input("Texto: ").lower()
conteo = 0
for palabra in texto.split():
    if "sustentabilidad" in palabra:
        conteo += 1
print("Apariciones:", conteo)

# Semana 11 - Avanzado – Suma de serie con rango
#Objetivo: Rango y acumulación.
#Enunciado: Calcula ∑_{i=1..n} i*(i+1).
n = int(input("n: "))
s = 0
for i in range(1, n+1):
    s += i*(i+1)
print("Suma:", s)