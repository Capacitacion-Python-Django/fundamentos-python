# Preparar un informe de stock
# Un depósito recibe tres columnas del inventario con el mismo orden.
# Cada posición contiene el nombre, la cantidad disponible y el mínimo requerido
# de un producto. Queremos detectar faltantes y calcular cuánto reponer.
# Primero comprobaremos que las tres columnas tengan la misma cantidad de datos.

# Reunir las columnas
productos = ["Papel A4", "Tóner", "Carpetas"]
stock_actual = [8, 2, 30]
stock_minimo = [10, 5, 20]
if len(productos) == len(stock_actual) == len(stock_minimo):
    inventario = list(zip(productos, stock_actual, stock_minimo))
    for producto, disponible, minimo in inventario:
        print(f"{producto}: disponible {disponible}, mínimo {minimo}")
else:
    inventario = []
    print("Columnas incompletas. Revisar los datos antes de generar el informe.")

# Elegir qué reponer
productos_a_reponer = [
    producto for producto, disponible, minimo in inventario if disponible < minimo
]
for numero, producto in enumerate(productos_a_reponer, 1):
    print(f"{numero}. Reponer {producto}")

# Calcular el pedido
unidades_a_pedir = {
    producto: minimo - disponible
    for producto, disponible, minimo in inventario
    if disponible < minimo
}
print("Pedido:", unidades_a_pedir)
print("Unidades totales:", sum(unidades_a_pedir.values()))
