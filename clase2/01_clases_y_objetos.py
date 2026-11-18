# Planteo del problema: Registrar solicitudes con datos independientes
# Una oficina necesita representar dos solicitudes con código, titular, importe
# y estado inicial pendiente. Debe actualizar el importe de la primera y consultar
# ambas para comprobar que cada solicitud conserva sus propios datos.

# Define la clase que reúne los datos y operaciones de una solicitud.
class Solicitud:
    # Inicializa cada instancia con los argumentos recibidos; self identifica esa instancia.
    def __init__(self, codigo, titular, importe):
        # Guarda el código recibido como atributo de la instancia.
        self.id = codigo
        # Guarda el titular asociado a esta solicitud.
        self.titular = titular
        # Guarda el importe propio de esta solicitud.
        self.importe = importe
        # Establece el estado inicial de cada solicitud.
        self.estado = "pendiente"


# Crea la primera instancia e inicializa sus atributos.
solicitud_a = Solicitud(101, "Ana Ríos", 350000)
# Crea otra instancia con datos independientes de la primera.
solicitud_b = Solicitud(102, "Luis Díaz", 210000)
print("Titular A:", solicitud_a.titular)
print("Titular B:", solicitud_b.titular)

# Modifica el atributo importe únicamente en la primera solicitud.
solicitud_a.importe = 400000
print("Importe A:", solicitud_a.importe)
print("Importe B:", solicitud_b.importe)
print("Estado inicial:", solicitud_a.estado)

