"""Agenda de turnos presenciales y virtuales."""

from turnos import Oficina, Solicitante, TurnoPresencial, TurnoVirtual
from consultas import buscar_por_estado, codigos, contar_turnos, filtrar, registrar


def main():
    # Crear personas que podrán compartir varios turnos.
    ana = Solicitante.objeto_desde_datos({"codigo": 1, "nombre": "Ana Ríos"})
    luis = Solicitante(2, "Luis Díaz")
    print("Código válido:", Solicitante.codigo_valido(ana.codigo))

    # Crear las dos modalidades conservando sus datos específicos.
    oficina = Oficina("  Central  ")
    p = TurnoPresencial(101, ana, "2026-12-01 09:00", oficina.nombre, 3)
    v = TurnoVirtual(102, luis, "2026-12-01 10:00", "Meet", "https://ejemplo.test/102")
    agenda = [p, v]

    # Aplicar la misma operación: cada modalidad decide la duración admitida.
    for turno in agenda:
        try:
            turno.confirmar(40)
        except ValueError as error:
            print(f"Turno {turno.codigo}: {error}")
        print(turno.instrucciones(), "|", turno.estado)

    # Registrar otro presencial para Ana, desempaquetando los datos adicionales.
    datos = {"fecha_hora": "2026-12-01 11:00", "sede": "Norte", "oficina": 5}
    registrar(agenda, 103, ana, **datos)

    # Consultar la misma agenda sin cambiar sus objetos ni sus estados.
    print("Pendientes:", buscar_por_estado(agenda))
    print("Confirmado 101:", filtrar(agenda, estado="confirmado", codigo=101))
    print("Códigos:", codigos(*agenda))
    print("Total:", contar_turnos(agenda))

    # Ordenar por horario descendente sin modificar el orden de la agenda.
    ordenada = sorted(agenda, key=lambda turno: turno.fecha_hora, reverse=True)
    print("Más recientes:", [turno.codigo for turno in ordenada])

    # Combinar avisos posicionales y opciones nombradas en un método decorado.
    p.mostrar("Traer DNI", "Llegar 10 minutos antes", canal="pantalla")


if __name__ == "__main__":
    main()
