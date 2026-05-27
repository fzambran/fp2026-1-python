# Semana 13 - Básico – Total de canasta con diccionarios
#Objetivo: Totalizar con claves.
#Enunciado: Con precios y cantidades, calcula total.
precios = {"arroz":1400,"fideos":1200,"aceite":2500,"atún":1300,"leche":900}
cant = {"arroz":2,"fideos":3,"aceite":1,"atún":4,"leche":6}
total = sum(precios[p]*cant[p] for p in cant)
print("Total:", total)

# Semana 13 - Intermedio – Top 3 productos más caros
#Objetivo: Ordenar items por valor.
#Enunciado: Muestra top‑3 por precio y su contribución al total.
top3 = sorted(precios.items(), key=lambda x: x[1], reverse=True)[:3]
contrib = sum(precios[n]*cant.get(n,0) for n,_ in top3)/total*100
print("Top3:", top3, "| % del total:", f"{contrib:.1f}%")

# Semana 13 - Avanzado – Conjuntos de asistencia
#Objetivo: Operaciones de conjuntos.
#Enunciado: Conjuntos A (ayudantía) y B (lab). Entrega A∩B, A−B y B−A.
A = {"Ana","Benja","Cami","Diego"}
B = {"Cami","Ema","Fran","Diego"}
print("Ambos:", A & B)
print("Solo A:", A - B)
print("Solo B:", B - A)
