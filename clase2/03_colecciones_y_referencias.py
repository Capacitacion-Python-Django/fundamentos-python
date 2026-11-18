# Planteo del problema: Preparar un lote de solicitudes para revisión
# El área revisará las solicitudes pendientes cuyo importe supere los $300000.
# Se necesita un informe con el código, titular e importe de las seleccionadas,
# su cantidad y el importe total del lote. El límite se aplica a cada solicitud,
# no a la suma del lote.

# Define la clase que reúne los datos y operaciones de una solicitud.
class Solicitud:
    # Inicializa cada instancia con los argumentos recibidos; self identifica esa instancia.
    def __init__(self, codigo, titular, importe):
        self.id = codigo
        self.titular = titular
        self.importe = importe
        self.estado = "pendiente"

    # Define la operación de aprobación sobre la instancia que recibe la llamada.
    def aprobar(self):
        # Permite la aprobación únicamente cuando el estado actual es pendiente.
        if self.estado == "pendiente":
            self.estado = "aprobada"
            # Finaliza el método e indica que la aprobación se realizó.
            return True
        # Indica que la solicitud no estaba pendiente y no se modificó.
        return False


# Crea una lista de instancias independientes de Solicitud.
solicitudes = [
    Solicitud(101, "Ana Ríos", 350000),
    Solicitud(102, "Luis Díaz", 210000),
    Solicitud(103, "Lucía Moreno", 80000),
    Solicitud(104, "Marta López", 300000),
    Solicitud(105, "Pablo Vera", 150000),
]
# Aprueba la solicitud de índice 1 (código 102) antes de seleccionar el lote.
solicitudes[1].aprobar()

# Establece el importe máximo admitido para cada solicitud del lote.
limite_revision = 300000
# Construye una sola lista con las solicitudes pendientes que no superan el límite.
lote_revision = [
    solicitud for solicitud in solicitudes
    if solicitud.estado == "pendiente" and solicitud.importe >= limite_revision
]

# Cuenta los objetos seleccionados para revisión.
cantidad = len(lote_revision)

# Extrae y suma los importes de las solicitudes seleccionadas.
total = sum([solicitud.importe for solicitud in lote_revision])

# Presenta el encabezado y el límite aplicado al lote.
print("SOLICITUDES PARA REVISIÓN")
print(f"Límite por solicitud: ${limite_revision}")

# Recorre el lote para mostrar un renglón por solicitud en el informe.
for solicitud in lote_revision:
    print(f"{solicitud.id} - {solicitud.titular} - ${solicitud.importe}")

# Detecta que no hay solicitudes seleccionadas para informar esa situación.
if cantidad == 0:
    print("No hay solicitudes que cumplan los criterios de revisión.")

# Completa el informe con la cantidad y la suma calculadas anteriormente.
print(f"Cantidad de solicitudes: {cantidad}")
print(f"Importe total del lote: ${total}")
