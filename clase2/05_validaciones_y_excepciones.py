# Planteo del problema: Validar importes sin perder los datos anteriores
# El sistema recibe importes como texto y debe convertirlos a pesos enteros.
# Si el texto no es numérico o el importe no es positivo, debe informar el error
# y conservar el importe anterior. Una nueva solicitud también debe comenzar
# con un importe positivo.

# Define la clase que reúne los datos y operaciones de una solicitud.
class Solicitud:
    # Inicializa cada instancia con los argumentos recibidos; self identifica esa instancia.
    def __init__(self, codigo, titular, importe):
        self.id = codigo
        self.titular = titular
        self.cambiar_importe(importe)
        self.estado = "pendiente"

    # Define una actualización que recibe un importe numérico y lo valida antes de guardarlo.
    def cambiar_importe(self, nuevo):
        # Detecta importes que incumplen la regla de ser positivos.
        if nuevo <= 0:
            # Interrumpe la operación y comunica el dato inválido al código que llamó al método.
            raise ValueError("El importe debe ser positivo")
        # Asigna el nuevo importe solo después de superar la validación.
        self.importe = nuevo


# Crea una solicitud con los datos iniciales indicados.
solicitud = Solicitud(101, "Ana Ríos", 350000)

# Procesa entradas de texto con formato inválido, valores no positivos y un valor válido.
for texto in ["abc", "-10", "0", "400000"]:
    print("\nEntrada:", texto)
    # Delimita las instrucciones cuyos errores previstos se capturarán con except.
    try:
        # Convierte el texto a entero; genera ValueError si no representa un entero.
        nuevo_importe = int(texto)

        # Solicita la actualización; el método rechaza números no positivos.
        solicitud.cambiar_importe(nuevo_importe)

    # Captura ValueError y conserva la excepción en error para informar su mensaje.
    except ValueError as error:
        print("No se pudo cambiar el importe:", error)
    print("Importe conservado o actualizado:", solicitud.importe)

# Delimita las instrucciones cuyos errores previstos se capturarán con except.
try:
    # Intenta crear una solicitud inválida; si falla, no completa la asignación.
    invalida = Solicitud(102, "Luis Díaz", -1)

# Captura ValueError y conserva la excepción en error para informar su mensaje.
except ValueError as error:
    print("\nNo se pudo crear la solicitud:", error)
