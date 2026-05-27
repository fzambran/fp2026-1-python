# Semana 10 - Básico – Simulador de notas
#Objetivo: Integrar entrada, condicionales y promedio.
#Enunciado: 3 controles (20%), 2 labs (30%), certamen (50%).
controles = [float(input(f"C{i+1}: ")) for i in range(3)]
labs = [float(input(f"L{i+1}: ")) for i in range(2)]
cert = float(input("Certamen: "))
final = sum(controles)/3*0.2 + sum(labs)/2*0.3 + cert*0.5
print(f"Nota final: {final:.1f}")

# Semana 10 - Intermedio – Presupuesto Fiestas Patrias en sede
#Objetivo: Integrar selección con tope de presupuesto.
#Enunciado: Lista de ítems (nombre, costo, esencial). Selecciona primero esenciales y luego opcionales sin superar presupuesto.
propuestos = [("Empanadas",30000,True),("Bebidas",12000,True),
              ("Decoración",8000,False),("Música",5000,False)]
presupuesto = int(input("Presupuesto: "))
carro, total = [], 0
for n,c,e in propuestos:
    if e and total + c <= presupuesto:
        carro.append(n); total += c
for n,c,e in propuestos:
    if not e and total + c <= presupuesto:
        carro.append(n); total += c
print("Selección:", carro, "| Total:", total)

# Semana 10 - Avanzado – Reporte E/S y bucles (RED mensual)
#Objetivo: Integrar E/S, bucles y decisiones.
#Enunciado: Lee viajes por semana (4 valores), tarifa y TNE. Calcula gasto total y promedio; si TNE, aplica tarifa estudiante.
viajes = [int(input(f"Viajes semana {i+1}: ")) for i in range(4)]
tne = input("¿TNE activa? (s/n): ").strip().lower() == "s"
tarifa = 270 if tne else 800
gastos = [v*tarifa for v in viajes]
print("Gasto total:", sum(gastos), " | Promedio/sem:", sum(gastos)/4)
