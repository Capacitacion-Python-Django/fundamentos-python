# Planteo del problema: Compartir los datos de un titular entre solicitudes
# Una persona tiene dos solicitudes. Sus datos de contacto deben almacenarse
# en un objeto Titular compartido. Al actualizar su correo, ambas solicitudes
# deben consultar el nuevo dato sin mantener copias separadas.

# Define la clase que representa a una persona y sus datos de contacto.
class Titular:
    # Inicializa los datos de la nueva instancia de Titular.
    def __init__(self, nombre, correo):
        # Guarda el nombre de la persona.
        self.nombre = nombre
        # Guarda el correo de contacto.
        self.correo = correo


# Define la clase que reúne los datos y operaciones de una solicitud.
class Solicitud:
    # Inicializa cada instancia con los argumentos recibidos; self identifica esa instancia.
    def __init__(self, codigo, titular, importe):
        self.id = codigo
        self.titular = titular
        self.importe = importe


# Crea un único objeto para los datos de la persona.
titular = Titular("Ana Ríos", "ana@example.com")

# Asocia la primera solicitud con el objeto Titular existente.
primera = Solicitud(101, titular, 350000)

# Asocia otra solicitud con el mismo objeto Titular.
segunda = Solicitud(104, titular, 120000)

# Accede al titular asociado y luego a su atributo nombre.
print("Titular de la primera:", primera.titular.nombre)

# Comprueba con is si ambas solicitudes apuntan al mismo objeto Titular.
print("Titular compartido:", primera.titular is segunda.titular)

# Actualiza el atributo del objeto compartido por ambas solicitudes.
titular.correo = "ana.nuevo@example.com"

# Consulta el correo a través de la referencia al titular compartido.
print("Correo desde la primera:", primera.titular.correo)

# Consulta el correo a través de la referencia al titular compartido.
print("Correo desde la segunda:", segunda.titular.correo)

