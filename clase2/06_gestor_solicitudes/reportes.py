# Planteo del problema: Consultar una colección de solicitudes
# Este módulo del gestor debe buscar una solicitud por código, seleccionar las
# pendientes y calcular importes totales sin modificar los objetos recibidos.

"""Consultas sobre colecciones. No muestran datos ni cambian las instancias."""


# Define una búsqueda que devuelve el primer objeto cuyo código coincide.
def buscar_por_id(solicitudes, codigo):
    # Recorre los objetos de la colección, uno por iteración.
    for solicitud in solicitudes:
        # Compara el atributo id del objeto con el código buscado.
        if solicitud.id == codigo:
            # Devuelve la referencia al objeto encontrado y termina la búsqueda.
            return solicitud
    # Indica que el recorrido terminó sin encontrar el código.
    return None


# Define una consulta que selecciona las solicitudes que siguen pendientes.
def filtrar_pendientes(solicitudes):
    # Crea otra lista con los objetos que cumplen la condición; no copia las instancias.
    return [s for s in solicitudes if s.estado == "pendiente"]


# Define el cálculo del total de importes de una colección.
def calcular_total(solicitudes):
    # Extrae los importes y los suma; para una lista vacía el total es 0.
    return sum([s.importe for s in solicitudes])
