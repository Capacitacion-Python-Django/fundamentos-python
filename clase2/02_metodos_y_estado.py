# Planteo del problema: Aprobar una solicitud una sola vez
# Una solicitud pendiente puede aprobarse. El sistema debe informar si realizó
# la operación y rechazar una segunda aprobación sin cambiar el estado.
# También debe permitir consultar un resumen de la solicitud.

# Define la clase que reúne los datos y operaciones de una solicitud.
class Solicitud:
    # Inicializa cada instancia con los argumentos recibidos; self identifica esa instancia.
    def __init__(self, codigo, titular, importe):
        self.id = codigo
        self.titular = titular
        self.importe = importe
        self.estado = "pendiente"

    # Define una consulta que devuelve información sin modificar el objeto.
    def resumen(self):
        # Construye y devuelve una cadena con los atributos de la instancia.
        return f"{self.id}: {self.titular} - {self.estado}"

    # Define la operación de aprobación sobre la instancia que recibe la llamada.
    def aprobar(self):
        # Permite la aprobación únicamente cuando el estado actual es pendiente.
        if self.estado == "pendiente":
            # Actualiza el estado de la misma instancia.
            self.estado = "aprobada"
            # Finaliza el método e indica que la aprobación se realizó.
            return True
        # Indica que la solicitud no estaba pendiente y no se modificó.
        return False


# Crea una solicitud con los datos iniciales indicados.
solicitud = Solicitud(101, "Ana Ríos", 350000)
# Invoca el método y guarda el texto devuelto para mostrarlo después.
texto = solicitud.resumen()
print("Antes:", texto)
# Invoca aprobar y muestra el booleano que indica si cambió el estado.
print("Primera aprobación:", solicitud.aprobar())
print("Después:", solicitud.resumen())
# Invoca aprobar y muestra el booleano que indica si cambió el estado.
print("Segunda aprobación:", solicitud.aprobar())
print("Estado final:", solicitud.estado)

