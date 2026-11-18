# Planteo del problema: Representar una solicitud y sus reglas
# Este módulo del gestor debe definir los datos de cada solicitud, permitir
# consultar su resumen, aprobarla solo si está pendiente y validar importes
# positivos tanto al crearla como al modificarla.

"""Modelo de solicitud: estado y reglas de cada instancia."""


# Define la clase que reúne los datos y operaciones de una solicitud.
class Solicitud:
    # Inicializa cada instancia con los argumentos recibidos; self identifica esa instancia.
    def __init__(self, codigo, titular, importe):
        # Guarda el código recibido como atributo de la instancia.
        self.id = codigo
        # Guarda el titular asociado a esta solicitud.
        self.titular = titular
        # Reutiliza la validación para impedir un importe inicial no positivo.
        self.cambiar_importe(importe)
        # Establece el estado inicial de cada solicitud.
        self.estado = "pendiente"

    # Define una consulta que devuelve información sin modificar el objeto.
    def resumen(self):
        # Construye y devuelve una cadena con los atributos de la instancia.
        return f"{self.id}: {self.titular} - {self.estado} - ${self.importe}"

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

    # Define una actualización que recibe un importe numérico y lo valida antes de guardarlo.
    def cambiar_importe(self, nuevo):
        # Detecta importes que incumplen la regla de ser positivos.
        if nuevo <= 0:
            # Interrumpe la operación y comunica el dato inválido al código que llamó al método.
            raise ValueError("El importe debe ser positivo")
        # Asigna el nuevo importe solo después de superar la validación.
        self.importe = nuevo
