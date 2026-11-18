# Planteo del problema: Gestionar solicitudes mediante módulos
# Una oficina necesita buscar y aprobar una solicitud, rechazar importes inválidos
# y obtener el total de las pendientes. El programa debe separar las reglas de
# cada solicitud, las consultas sobre colecciones y la coordinación de las tareas.

"""Programa principal del gestor de solicitudes."""

# Importa la clase para usarla directamente por su nombre.
from solicitud import Solicitud
# Importa el módulo para acceder a sus funciones mediante reportes.nombre.
import reportes


# Agrupa las tareas que coordina el programa principal.
def main():
    # Crea una lista de instancias independientes de Solicitud.
    solicitudes = [
        Solicitud(101, "Ana Ríos", 350000),
        Solicitud(102, "Luis Díaz", 210000),
        Solicitud(103, "Lucía Moreno", 80000),
    ]

    # Obtiene el objeto con código 102, o None si no existe.
    encontrada = reportes.buscar_por_id(solicitudes, 102)
    # Comprueba que existe un objeto antes de invocar sus métodos.
    if encontrada is not None:
        # Invoca aprobar y muestra el booleano que indica si cambió el estado.
        print("Primera aprobación:", encontrada.aprobar())
        # Invoca aprobar y muestra el booleano que indica si cambió el estado.
        print("Segunda aprobación:", encontrada.aprobar())
        # Delimita las instrucciones cuyos errores previstos se capturarán con except.
        try:
            # Intenta una actualización inválida que debe conservar el importe anterior.
            encontrada.cambiar_importe(-10)
        # Captura ValueError y conserva la excepción en error para informar su mensaje.
        except ValueError as error:
            print("Cambio rechazado:", error)
        print("Importe después del rechazo:", encontrada.importe)

    # Obtiene las solicitudes que siguen pendientes después de las operaciones.
    pendientes = reportes.filtrar_pendientes(solicitudes)
    # Recorre las pendientes para presentar sus resúmenes.
    for solicitud in pendientes:
        print(solicitud.resumen())
    print("Total pendiente:", reportes.calcular_total(pendientes))

    # Busca un código que no está en los registros.
    ausente = reportes.buscar_por_id(solicitudes, 999)
    # Detecta la ausencia del código para informar que no hay una solicitud asociada.
    if ausente is None:
        print("No existe la solicitud 999")


# Ejecuta este bloque solo al iniciar el archivo como programa, no al importarlo.
if __name__ == "__main__":
    # Llama a la función que coordina la aplicación.
    main()
