# Semana 16 - Básico – Totales por material (reciclaje)
#Objetivo: Combinar listas/diccionarios.
#Enunciado: Sumar kg por material desde una lista de registros.
registros = [
    {"fecha":"2026-03-01","material":"papel","kg":5.3},
    {"fecha":"2026-03-01","material":"vidrio","kg":7.1},
    {"fecha":"2026-03-02","material":"papel","kg":2.0},
]
totales = {}
for r in registros:
    totales[r["material"]] = totales.get(r["material"], 0) + r["kg"]
print("Totales:", totales)

# Semana 16 - Intermedio – Filtro por ramo con función
#Objetivo: Usar funciones y listas de diccionarios para consultar y devolver subconjuntos.
#Enunciado: Usa funciones + listas de diccionarios para filtrar tutorías por ramo.
tutorias = [
    {"ramo":"FP", "tutor":"Ana","dia":"Lun","hora":"10:00"},
    {"ramo":"Cálculo", "tutor":"Benja","dia":"Mar","hora":"12:00"},
    {"ramo":"FP", "tutor":"Cami","dia":"Jue","hora":"09:00"},
]
def filtra_por_ramo(lista, ramo):
    return [t for t in lista if t["ramo"] == ramo]
print(filtra_por_ramo(tutorias, "FP"))

# Semana 16 - Avanzado – Mini‑sistema modular (menú simple con variable bandera)
#Objetivo: Integración final de listas, dicts, funciones y flujo.
#Enunciado: Implementa un menú con 3 opciones: (1) agregar registro {fecha, material, kg}, (2) ver totales por material, (3) salir.
registros = []

def agregar(fecha, material, kg):
    registros.append({"fecha": fecha, "material": material, "kg": kg})

def totales_por_material():
    totales = {}
    for r in registros:
        mat = r["material"]
        totales[mat] = totales.get(mat, 0) + r["kg"]
    return totales

# Variable testigo / bandera
salida = False

while not salida:
    print("\n1) Agregar registro")
    print("2) Ver totales por material")
    print("3) Salir")

    opcion = input("> ").strip()

    if opcion == "1":
        fecha = input("Fecha (YYYY-MM-DD): ")
        material = input("Material: ")
        kg = float(input("kg: "))
        agregar(fecha, material, kg)
        print("Registro agregado.")

    elif opcion == "2":
        print("Totales:", totales_por_material())

    elif opcion == "3":
        print("Saliendo del sistema...")
        salida = True   # actualización de la variable bandera

    else:
        print("Opción no válida. Intente nuevamente.")