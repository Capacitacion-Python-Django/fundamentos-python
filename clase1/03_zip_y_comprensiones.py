# Planteo del problema: Preparar un informe de stock
# Un depósito recibe listas de productos, existencias y mínimos requeridos.
# Cada posición corresponde al mismo producto. Se debe verificar que las listas
# tengan igual longitud, identificar faltantes y calcular las unidades a reponer.

# Registra los productos en el orden compartido por las tres listas.
productos = ["Papel A4", "Tóner", "Carpetas"]
# Guarda las existencias de cada producto en la misma posición.
stock_actual = [8, 2, 30]
# Guarda el mínimo requerido de cada producto en la misma posición.
stock_minimo = [10, 5, 20]
# Verifica longitudes iguales para que zip no descarte datos de una lista más larga.
if len(productos) == len(stock_actual) == len(stock_minimo):
    # Agrupa los datos de cada posición en tuplas y materializa el resultado en una lista.
    inventario = list(zip(productos, stock_actual, stock_minimo))
    # Recorre las tuplas y desempaqueta sus tres valores en nombres separados.
    for producto, disponible, minimo in inventario:
        print(f"{producto}: disponible {disponible}, mínimo {minimo}")
else:
    # Usa una lista vacía para no procesar registros incompletos.
    inventario = []
    print("Columnas incompletas. Revisar los datos antes de generar el informe.")

# Construye una lista con los nombres cuyo stock está por debajo del mínimo.
productos_a_reponer = [
    producto for producto, disponible, minimo in inventario if disponible < minimo
]
# Recorre los productos y los numera desde 1 para presentar el informe.
for numero, producto in enumerate(productos_a_reponer, 1):
    print(f"{numero}. Reponer {producto}")

# Crea un diccionario que asocia cada producto faltante con la cantidad a reponer.
unidades_a_pedir = {
    producto: minimo - disponible
    for producto, disponible, minimo in inventario
    if disponible < minimo
}
print("Pedido:", unidades_a_pedir)
# Suma los valores del diccionario para obtener las unidades totales.
print("Unidades totales:", sum(unidades_a_pedir.values()))
