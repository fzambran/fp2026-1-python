# Semana 12 - Básico – Métricas de laboratorio
#Objetivo: Recorrer lista y calcular métricas.
#Enunciado: Con temperaturas (lista), imprime min, max y promedio.
temps = [20.1, 21.3, 22.0, 22.5, 21.8, 20.7, 19.9]
print("Min:", min(temps), "Max:", max(temps), "Prom:", sum(temps)/len(temps))

# Semana 12 - Intermedio – Próximo bus (tupla ordenada)
#Objetivo: Indexación y búsqueda.
#Enunciado: Con una tupla de horarios (min desde 00:00), entrega el próximo ≥ consulta.
horarios = (480, 540, 600, 660, 720)  # 8:00..12:00
consulta = int(input("Minutos desde 00:00: "))
prox = next((h for h in horarios if h >= consulta), None)
print("Próximo:", prox if prox else "Mañana")

# Semana 12 - Avanzado – Operaciones de lista (filtrado y mapeo)
#Objetivo: Modificar y derivar listas.
#Enunciado: Dada lista de gastos diarios, filtra > $3.000 y ajusta 5% de inflación.
gastos = [2800, 3100, 2900, 3200, 2500, 4000]
altos = [g for g in gastos if g > 3000]
ajustados = [round(g*1.05) for g in altos]
print("Altos:", altos, "| Ajustados:", ajustados)
